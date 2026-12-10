"""Alive or Not? A parent-led sort on an illustrated kitchen table."""
import os

from bp_parts import *
from bp_style import EndCard

# Color map: green for living, rust for once alive, blue for nonliving,
# cream for the question and the bean, red for the toy car and safety marks.
WOOD = "#43251B"
GRAIN = "#533025"
CREAM = "#FFDF9C"
RUST = "#D99560"
LEAF = "#BA7849"
DEEP = "#25202A"
LIVING = "#265C53"
FORMER = "#794928"
NONLIVING = "#344A65"

CAR_AT = np.array([-3.22, -.36, 0])
BEAN_AT = np.array([3.22, -.36, 0])
LEAF_AT = np.array([0, -.55, 0])
BASKET_AT = np.array([-2.65, -.15, 0])
LIST_AT = np.array([3.22, -.04, 0])

def p(x, y):
    return np.array([x, y, 0.])


def solid(shape, color, edge=None, stroke=3):
    return shape.set_fill(color, 1).set_stroke(edge or color, stroke)


def disc(x, y, r, color):
    return Dot(p(x, y), radius=r, color=color)


def oval(w, h, color, edge=None):
    return solid(Ellipse(width=w, height=h), color, edge)


def block(w, h, color, edge=None, corner=.15):
    return solid(RoundedRectangle(width=w, height=h, corner_radius=corner), color, edge)


def line(a, b, color, width=4):
    return Line(p(*a), p(*b), stroke_color=color, stroke_width=width)


def polygon(points, color, edge=None):
    return solid(Polygon(*(p(*q) for q in points)), color, edge)


def silhouette(start, segments, color, edge=None):
    outline = VMobject().start_new_path(p(*start))
    for handle1, handle2, end in segments:
        outline.add_cubic_bezier_curve_to(p(*handle1), p(*handle2), p(*end))
    return solid(outline, color, edge)


def table():
    top = Rectangle(width=config.frame_width, height=config.frame_height,
                    stroke_width=0, fill_color=WOOD, fill_opacity=1)
    grain = VGroup()
    for x, y, w in [(-5.8, 2.6, 1.2), (0.1, 3.72, 3.9),
                    (-5.75, -3.21, 1.85), (-2, -3.57, 2.4),
                    (3.3, -3.66, 2.2), (5.8, -3.43, 1.3)]:
        grain.add(oval(w, .027, GRAIN).move_to(p(x, y)))
    return VGroup(top, grain).set_z_index(-10)


def mat(label, color, center, width=5.85, height=4.95):
    edge = {LIVING: GREEN, FORMER: RUST, NONLIVING: BLUE}[color]
    rim = oval(width, height, color, edge).move_to(center)
    inset = Ellipse(width=width - .27, height=height - .27, color=edge,
                    stroke_width=1.3, stroke_opacity=.55).move_to(center)
    name = T(label, 35, TEXT, weight=BOLD).move_to(center + UP * (height / 2 - (1.23 if width < 4 else .87)))
    return VGroup(rim, inset, name)


def mats(labels=("Alive", "Not alive")):
    return VGroup(mat(labels[0], LIVING, p(-3.22, -.28)),
                  mat(labels[1], NONLIVING, p(3.22, -.28)))


def three_mats():
    return VGroup(mat("Alive now", LIVING, p(-4.32, -.28), 3.72),
                  mat("Once alive", FORMER, p(0, -.28), 3.72),
                  mat("Nonliving", NONLIVING, p(4.32, -.28), 3.72))


def car():
    wheels = VGroup(disc(-.72, -.32, .28, DEEP), disc(.73, -.32, .28, DEEP),
                    disc(-.72, -.32, .11, GREY), disc(.73, -.32, .11, GREY))
    roof = polygon([(-.93, .09), (-.48, .64), (.42, .64), (.88, .09)], RED, "#FF9D7F")
    glass = polygon([(-.65, .16), (-.33, .52), (.31, .52), (.59, .16)], "#B5D8DE")
    body = block(2.42, .48, "#DD443D", RED).move_to(p(0, -.065))
    lamp = block(.19, .12, CREAM, corner=.035).move_to(p(1.04, -.04))
    return VGroup(roof, glass, line((-.02, .18), (-.02, .53), RED, 5), body, lamp, wheels)


def bean():
    skin = silhouette((-.99, -.07), [
        ((-1.14, .54), (-.38, .76), (.25, .62)),
        ((.96, .49), (1.11, .01), (.91, -.40)),
        ((.64, -.90), (.05, -.78), (-.13, -.41)),
        ((-.34, -.17), (-.83, -.49), (-.99, -.07)),
    ], CREAM, "#C48E56")
    crease = ArcBetweenPoints(p(-.42, -.24), p(.11, -.47), angle=-.8,
                              color="#A36D47", stroke_width=5)
    return VGroup(skin, crease, oval(.59, .10, "#FFF0C5").rotate(-.18).move_to(p(-.35, .36)))


def leaf(blade=LEAF, vein="#F6BF7D", *, petiole=True):
    base = (-1.09, -.57)
    outline = silhouette(base, [
        ((-1.14, .55), (-.02, .87), (1.10, .56)),
        ((.91, -.33), (.02, -.86), (-1.09, -.57)),
    ], blade, vein)
    ribs = VGroup(line((-1.29, -.71) if petiole else base, (.83, .50), vein, 3),
                  line((-.64, -.34), (-.57, .28), vein, 2),
                  line((-.35, -.16), (.16, -.45), vein, 2),
                  line((.06, .07), (.11, .52), vein, 2),
                  line((.31, .22), (.67, .03), vein, 2))
    return VGroup(outline, ribs)


def plant():
    leaves = VGroup(leaf("#76B875", "#A7DB87", petiole=False).scale(.45).rotate(1.07).move_to(p(-.02, 1.28)),
                    leaf("#478662", "#9BCC7B", petiole=False).scale(.46).rotate(2.65).move_to(p(-.75, .44)),
                    leaf("#559957", "#A7DB87", petiole=False).scale(.48).move_to(p(.76, .58)))
    top, left, right = (blade[0].get_start() for blade in leaves)
    stem = Line(p(0, -.52), top, color=GREEN, stroke_width=7)
    stems = VGroup(stem,
                   Line(stem.point_from_proportion(.23), left, color=GREEN, stroke_width=6),
                   Line(stem.point_from_proportion(.42), right, color=GREEN, stroke_width=6))
    pot = polygon([(-.73, -.50), (.73, -.50), (.56, -1.49), (-.56, -1.49)],
                  "#BF6748", "#E79062")
    lip = block(1.62, .26, "#E79062", corner=.08).move_to(p(0, -.49))
    return VGroup(VGroup(stems, leaves), pot, lip)


def rock():
    body = polygon([(-1.05, -.39), (-.91, .17), (-.43, .59), (.31, .72),
                    (.86, .31), (1.02, -.26), (.64, -.56), (-.63, -.65)],
                   "#8795A2", "#C1C8CD")
    face = polygon([(-1.02, -.36), (-.46, -.20), (.09, .15), (.85, .31),
                    (1.0, -.24), (.63, -.53), (-.63, -.62)], "#596878")
    return VGroup(body, face)


def apple():
    body = silhouette((0, .52), [
        ((.65, .91), (.99, .32), (.78, -.26)),
        ((.60, -.90), (.16, -.90), (0, -.66)),
        ((-.39, -.98), (-.75, -.58), (-.83, -.10)),
        ((-.96, .46), (-.43, .84), (0, .52)),
    ], "#BD4843", "#EC7B65")
    return VGroup(line((0, .48), (-.075, .84), RUST, 5), body,
                  leaf("#679B55", GREEN).scale(.28).move_to(p(.31, .79)))


def stick():
    return VGroup(line((-.98, -.59), (1.03, .51), "#C48553", 14),
                  line((-.10, -.11), (-.38, .66), "#C48553", 9),
                  line((.46, .18), (.76, -.34), "#C48553", 7),
                  line((-.85, -.55), (.94, .45), "#E1A96F", 2))


def shell():
    shape = silhouette((0, -.65), [
        ((-.36, -.72), (-1.18, .00), (-.79, .51)),
        ((-.38, 1.00), (.42, 1.00), (.82, .52)),
        ((1.18, -.02), (.45, -.63), (0, -.65)),
    ], "#E1B791", CREAM)
    flutes = VGroup(*(line((0, -.49), (x, y), "#A17561", 3)
                      for x, y in [(-.68, .25), (-.40, .59), (0, .67), (.40, .59), (.68, .25)]))
    return VGroup(shape, flutes)


def spoon():
    handle = block(.22, 1.50, "#A9BEC6", corner=.10).move_to(p(0, -.36))
    bowl = oval(.78, 1.0, "#DBE7E7", "#F3F8F6").move_to(p(0, .60))
    return VGroup(handle, bowl, oval(.49, .70, "#AFCCD2").move_to(p(.04, .65))).rotate(-.64)


def picture(builder, height, where):
    return builder().set_height(height).move_to(where)


def basket():
    outer = oval(6.3, 5.16, "#A76B42", "#E0A16D")
    inner = oval(5.82, 4.70, "#744632", "#EDBB85")
    weave = VGroup()
    for side in (-1, 1):
        for x in (.35, .92, 1.49, 2.06, 2.57):
            y = side * 2.47 * np.sqrt(1 - (x / 3.03) ** 2)
            for dx in (-x, x):
                weave.add(oval(.29, .073, "#F0BC82").move_to(p(dx, y)))
    return VGroup(outer, inner, weave).move_to(BASKET_AT)


SUPPLIES = ((plant, 1.95, (-1.1, .71)), (apple, .83, (.23, .71)),
            (leaf, .78, (1.44, .82)), (stick, .80, (1.91, -.24)),
            (shell, .68, (-2.00, -.30)), (rock, .67, (-1.19, -.88)),
            (spoon, .83, (-.09, -.57)), (car, .64, (.94, -.99)),
            (bean, .46, (.07, -1.68)), (bean, .43, (.80, -1.76)))


def supplies():
    return [picture(draw, height, BASKET_AT + p(*offset)) for draw, height, offset in SUPPLIES]


def pencil():
    tip = polygon([(-.18, -.64), (.18, -.64), (0, -.99)], "#D69B6B")
    point = polygon([(-.067, -.86), (.067, -.86), (0, -.99)], DEEP)
    return VGroup(block(.36, 1.52, YELLOW, corner=.06), tip, point,
                  block(.36, .25, "#E88686", corner=.055).move_to(p(0, .81))).rotate(-.59)


def pad(where, heading=None):
    paper = block(3.42, 2.62, "#322B2B", "#C3986E")
    ruling = VGroup(*(line((-1.38, y), (1.38, y), "#856C5B", 2) for y in (-.12, -.50, -.88)))
    obj = VGroup(paper, ruling).move_to(where)
    if heading:
        obj.add(T(heading, 31, TEXT, weight=BOLD).move_to(where + UP * .55))
    return obj


def mark(positive, color=None):
    if positive:
        return VGroup(line((-.16, .0), (-.03, -.14), color or GREEN, 6),
                      line((-.03, -.14), (.20, .15), color or GREEN, 6))
    return VGroup(line((-.14, -.14), (.14, .14), color or RED, 6),
                  line((-.14, .14), (.14, -.14), color or RED, 6))


def droplet():
    start = (0, .5)
    return silhouette(start, [
        ((.13, .23), (.40, -.03), (.35, -.24)),
        ((.32, -.63), (-.32, -.63), (-.35, -.24)),
        ((-.40, -.03), (-.13, .23), start),
    ], BLUE)


def sun():
    rays = VGroup(*(Line(p(.49, 0), p(.70, 0), color=YELLOW, stroke_width=5)
                    .rotate(k * TAU / 8, about_point=ORIGIN) for k in range(8)))
    return VGroup(disc(0, 0, .34, YELLOW), rays)


def sprout():
    return VGroup(bean().scale(.39).move_to(p(0, -.5)),
                  line((0, -.48), (0, .47), GREEN, 6),
                  leaf("#539556", GREEN).scale(.29).move_to(p(.32, .39)),
                  leaf("#549A60", GREEN).scale(.26).rotate(2.65).move_to(p(-.28, .17)))


def clue_icons():
    reaction = VGroup(line((-.24, -.1), (-.06, .19), YELLOW, 5),
                      line((-.06, .19), (.02, -.15), YELLOW, 5),
                      line((.02, -.15), (.24, .13), YELLOW, 5))
    more = VGroup(disc(-.16, -.08, .13, GREEN), disc(.16, -.08, .13, GREEN),
                  disc(0, .15, .12, GREEN))
    return [sprout().set_height(.52), droplet().set_height(.47), reaction, more]


def jar():
    glass = block(3.38, 4.02, "#35575B", "#9ED6CD", corner=.46)
    lip = block(2.86, .40, "#4D7470", "#A5D6CA").move_to(p(0, 1.78))
    shine = line((-1.31, -.86), (-1.31, 1.26), "#6A9C92", 7)
    floor = oval(2.35, .19, "#497772").move_to(p(0, -1.63))
    lid = block(3.07, .47, "#B9C5CC", "#ECF2E9").move_to(p(0, 2.37))
    ribs = VGroup(*(line((x, 2.25), (x, 2.49), "#8799A4", 2)
                     for x in np.linspace(-1.26, 1.26, 9)))
    return VGroup(glass, lip, shine, floor), VGroup(lid, ribs)


def tree():
    trunk = block(.32, 2.52, "#825538", corner=.13).move_to(p(0, -.83))
    crown = VGroup(disc(-.71, .55, .77, "#377B63"),
                   disc(.66, .63, .80, "#4B8960"), disc(0, 1.37, .91, "#57995E"),
                   disc(-.06, .69, .84, "#4B9369"))
    return VGroup(trunk, crown)


def magnifier():
    ring = Circle(radius=.86, stroke_color=CREAM, stroke_width=10)
    lens = Circle(radius=.76, fill_color=BLUE, fill_opacity=.14, stroke_width=0)
    handle = block(.23, .92, "#B28D63", CREAM, corner=.11).rotate(.62).move_to(p(.90, -1.04))
    return VGroup(handle, lens, ring)


def footpath():
    lawn = Rectangle(width=config.frame_width, height=config.frame_height, stroke_width=0,
                     fill_color="#284B43", fill_opacity=1).set_z_index(-9)
    track = silhouette((-7.3, -2.58), [
        ((-3.9, -3.46), (.12, -2.63), (2.9, -1.29)),
        ((4.92, -.31), (5.2, .45), (7.3, .54)),
        ((7.3, .05), (7.3, -.69), (7.3, -1.18)),
        ((5.66, -1.17), (5.46, -2.27), (3.61, -3.06)),
        ((.60, -4.29), (-4.81, -4.30), (-7.3, -4.28)),
        ((-7.3, -3.81), (-7.3, -3.0), (-7.3, -2.58)),
    ], "#C7A776").set_z_index(-8)
    tufts = VGroup()
    for x, y in [(-6.2, -.30), (-5.6, -2.03), (-2.0, -1.52), (-1.2, 1.37),
                 (1.08, -.02), (6.1, -2.65), (0.0, -1.79)]:
        tufts.add(line((x, y), (x - .13, y + .20), "#5C8763", 3),
                  line((x, y), (x + .14, y + .26), "#5C8763", 3))
    water = oval(4.13, 2.47, "#3A7480", "#80BFBA").move_to(p(4.51, 1.76))
    ripples = VGroup(oval(1.77, .045, "#7BB7B5").move_to(p(4.45, 1.57)),
                     oval(1.12, .042, "#7BB7B5").move_to(p(5.20, 2.08)))
    boundary = VMobject(stroke_color="#E4B586", stroke_width=4).start_new_path(p(2.05, 1.95))
    boundary.add_cubic_bezier_curve_to(p(2.00, .25), p(3.50, .02), p(4.50, .20))
    boundary.add_cubic_bezier_curve_to(p(5.37, .36), p(5.98, .78), p(6.73, .78))
    edge = DashedVMobject(boundary, num_dashes=17)
    return VGroup(lawn, track, tufts), VGroup(water, ripples), edge


def sink():
    basin = block(2.4, .82, "#A7C2CB", "#E0F1E9", corner=.25).move_to(p(0, -.39))
    bowl = oval(1.86, .48, "#3C7177", "#D6E0DB").move_to(p(0, -.36))
    tap = ArcBetweenPoints(p(-.77, -.19), p(.15, .33), angle=-2.83,
                           color="#D1E6E4", stroke_width=13)
    soap = block(.63, .37, "#E29A5E", CREAM, corner=.13).move_to(p(.93, .29))
    bubbles = VGroup(*(Circle(radius=r, color="#C8EFE4", stroke_width=2).move_to(p(x,y))
                        for x, y, r in [(.76, .59, .11), (1.06, .70, .13), (.91, .94, .085)]))
    return VGroup(basin, bowl, tap, soap, bubbles), bubbles


def note_label(text, paper):
    return T(text, 32, TEXT, weight=BOLD).move_to(paper.get_center() + UP * .58)


def hook_world():
    sorting = mats()
    toy = picture(car, 1.68, CAR_AT)
    seed = picture(bean, 1.68, BEAN_AT)
    q = T("?", 69, CREAM, weight=BOLD).move_to(p(0, 2.79))
    guess = boxed_label("First guess", CREAM, size=33, box=(4.64, .77), fill_opacity=1)
    guess.box.set_fill("#283742")
    guess.move_to(p(0, -3.19))
    return sorting, toy, seed, q, guess


class S01Hook(SpokenScene, TitleCard):
    TITLE = "Alive or Not? — Parent Guide"
    LESSON = "Alive or Not?"

    def construct(self):
        sorting, toy, seed, q, guess = hook_world()
        toy.shift(LEFT * 1.58)
        seed.shift(DOWN * 1.82)
        self.add(table(), sorting, toy, seed)
        self.at("toy car moves", lead=.50)
        self.play(toy.animate.move_to(CAR_AT), run_time=1.82)
        self.at("a dry bean")
        self.at("sits still", lead=-.65)
        self.play(MoveAlongPath(seed, ArcBetweenPoints(seed.get_center(), BEAN_AT, angle=.60)),
                  run_time=.90)
        self.at("which one")
        self.play(FadeIn(q),
                  sorting[0][0].animate(rate_func=there_and_back).set_fill("#367567"),
                  sorting[1][0].animate(rate_func=there_and_back).set_fill("#48617D"),
                  run_time=1.42)
        self.at("use this")
        time = boxed_label("25-minute sort", CREAM, size=34, box=(4.64, .77), fill_opacity=1)
        time.box.set_fill("#283742")
        time.move_to(guess)
        self.play(FadeIn(time), run_time=.94)
        self.at("looking closely")
        self.play(Indicate(toy, color=CREAM, scale_factor=1.07),
                  Indicate(seed, color=CREAM, scale_factor=1.07), run_time=1.26)
        self.at("they make a rule")
        self.play(swap(time, guess, run_time=1.10))
        self.at("check it against")
        self.play(Indicate(q, color=YELLOW, scale_factor=1.10), run_time=1.02)
        self.finish()


class S02Title(TitleCard):
    TITLE = S01Hook.TITLE
    LESSON = S01Hook.LESSON

    def construct(self):
        sorting, toy, seed, q, guess = hook_world()
        self.add(table(), sorting, toy, seed, q, guess)
        banner = boxed_label(self.TITLE, CREAM, size=47, pad=.25, fill_opacity=1)
        banner.box.set_fill(DEEP)
        banner.move_to(p(0, 2.90))
        self.play(FadeOut(q), FadeOut(guess), run_time=.25)
        self.play(VGroup(sorting, toy, seed).animate.shift(DOWN * .46),
                  FadeIn(banner, shift=DOWN * .15), run_time=.75)
        self.wait(1.0)


def gathering():
    return (basket(), supplies(), pad(p(3.30, -.62)),
            picture(pencil, 1.74, p(5.62, -.62)))


class S03Gather(SpokenScene):
    def construct(self):
        container, items, paper, pen = gathering()
        self.add(table())
        self.at("fill a basket")
        self.play(FadeIn(container, shift=RIGHT * .66), run_time=1.10)
        self.at("10 to 12")
        amount = caption("10–12 household things", size=34, color=CREAM, y=2.72).set_x(3.02)
        self.play(Write(amount), run_time=1.06)
        self.wait(.46)
        self.play(FadeOut(amount), run_time=.56)
        for item, phrase in zip(items, ("houseplant", "apple", "dry leaf", "stick",
                                          "shell", "rock", "spoon", "toy car")):
            self.at(phrase, lead=.30)
            self.play(FadeIn(item, shift=LEFT * (1.10 if phrase in ("houseplant", "rock") else .50)),
                      run_time=.55)
        self.at("set out paper")
        self.play(FadeIn(paper, shift=LEFT * .38), run_time=.75)
        self.at("a pencil")
        self.play(FadeIn(pen, shift=LEFT * .30), run_time=.74)
        self.at("large dry kitchen beans", lead=.72)
        for index, item in enumerate(items[8:]):
            closeup = picture(bean, .94, p(2.02 + 1.44 * index, 1.32))
            self.play(FadeIn(closeup, shift=LEFT * .23), run_time=.37)
            self.play(Transform(closeup, item), run_time=.72)
        self.at("skip seed packets")
        packet = block(1.60, 1.69, "#31574A", GREEN).move_to(p(3.30, 1.82))
        seed_label = T("Seeds", 29, TEXT).move_to(p(3.30, 2.18))
        crossed = mark(False).scale(1.25).move_to(p(3.30, 1.54))
        self.play(FadeIn(packet), FadeIn(seed_label), run_time=.55)
        self.play(Create(crossed), run_time=.54)
        self.at("with chemicals", lead=-.85)
        self.play(FadeOut(VGroup(packet, seed_label, crossed)), run_time=.49)
        self.finish()


def first_sort():
    sorting = mats().shift(UP * .13)
    targets = [
        picture(plant, 2.18, p(-4.30, -.29)),
        picture(apple, .99, p(-2.62, .04)),
        picture(leaf, .82, p(2.02, .04)),
        picture(stick, .72, p(4.35, -1.20)),
        picture(shell, .72, p(4.95, -.05)),
        picture(rock, .88, p(3.45, -.25)),
        picture(spoon, .91, p(4.85, .88)),
        picture(car, .92, p(-2.64, -1.09)),
        picture(bean, .59, p(2.48, -.91)),
        picture(bean, .54, p(1.62, -.81)),
    ]
    paper = pad(p(0, -2.33)).stretch_to_fit_height(1.91)
    pen = picture(pencil, .90, ORIGIN).rotate(-1.74)
    return sorting, targets, paper, pen, note_label("My rule", paper)


class S04FirstGuess(SpokenScene):
    def construct(self):
        container, items, paper, pen = gathering()
        sorting, targets, note, writing, rule = first_sort()
        self.add(table(), container, *items, paper, pen)
        self.at("ask your child")
        self.play(FadeOut(paper), FadeOut(pen), container.animate.rotate(-.09),
                  run_time=.86)
        self.at("sort everything")
        self.play(FadeOut(container), FadeIn(VGroup(sorting[0][0], sorting[0][1],
                                                    sorting[1][0], sorting[1][1])),
                  run_time=.82)
        self.bring_to_front(*items)
        self.at("alive and not alive", lead=.40)
        # Clear the top of each mat before its label goes on.
        self.play(LaggedStart(*(Transform(item, target) for item, target in zip(items, targets)),
                              lag_ratio=.17), run_time=1.74)
        self.play(FadeIn(sorting[0][2]), FadeIn(sorting[1][2]), run_time=.50)
        self.at("hold back")
        self.play(FadeIn(note, shift=UP * .23), run_time=1.03)
        self.at("how did you decide")
        prompt = caption("How did you decide?", size=40, color=CREAM, y=2.96).set_x(0)
        self.play(FadeIn(prompt), run_time=.69)
        self.at("write down their rule")
        tip = writing[2].get_vertices()[-1]
        start = p(rule.get_left()[0] + .025, rule.get_bottom()[1] - .13)
        writing.shift(start - tip)
        self.play(FadeIn(writing), run_time=.30)
        self.play(Write(rule), writing.animate.shift(RIGHT * rule.width),
                  run_time=1.36, rate_func=linear)
        self.play(writing.animate.rotate(1.04).move_to(p(2.53, -3.10)), run_time=.47)
        self.at("listening first")
        self.play(FadeOut(prompt), run_time=.62)
        self.at("test their own idea")
        self.play(note[0].animate.set_stroke(CREAM, 5), run_time=1.55,
                  rate_func=there_and_back)
        self.finish()


def checklist():
    panel = block(5.78, 5.34, "#31494B", "#8CAEA1", corner=.26).move_to(LIST_AT)
    header = T("Four clues", 39, TEXT, weight=BOLD).move_to(LIST_AT + UP * 1.95)
    keys = ("Grows", "Water, air, food", "Reacts", "Makes more")
    ledger = Ledger([(key, "", TEXT) for key in keys], top_left=(1.70, 1.01),
                    row_h=.95, key_w=3.43, width=4.04, size=32)
    for i, (row, icon) in enumerate(zip(ledger.rows, clue_icons())):
        row.add(icon.move_to(p(1.03, 1.01 - .95 * i)))
    return VGroup(panel, header), ledger


def comparison():
    return (picture(plant, 4.57, p(-4.52, -.03)),
            picture(rock, 1.58, p(-2.03, -1.54)),
            picture(sun, 1.39, p(-1.33, 1.43)))


class S05Checklist(SpokenScene):
    def construct(self):
        sorting, items, paper, pen, rule = first_sort()
        flora, stone, light = comparison()
        panel, rows = checklist()
        self.add(table(), sorting, *items, paper, pen, rule)
        self.at("compare the rock")
        self.play(FadeOut(sorting), FadeOut(paper), FadeOut(pen), FadeOut(rule),
                  *(FadeOut(item) for i, item in enumerate(items) if i not in (0, 5)),
                  run_time=.48)
        self.play(Transform(items[5], stone), run_time=.95)
        self.play(Transform(items[0], flora), run_time=1.14)
        self.remove(items[0], items[5])
        self.add(flora, stone)
        self.at("what does it do")
        self.play(Indicate(flora[0], color=CREAM, scale_factor=1.06),
                  run_time=1.70)
        self.at("write four clues")
        self.play(FadeIn(panel, shift=LEFT * .36), run_time=.99)
        for i, phrase in enumerate(("grows", "needs water", "reacts", "makes more")):
            self.at(phrase, lead=.12)
            self.play(rows.reveal(i), run_time=.42)
        self.at("plants use light")
        self.play(GrowFromCenter(light), run_time=.54)
        flora_target = flora.copy()
        flora_target[0].rotate(-.075, about_point=flora[2].get_center())
        self.play(Transform(flora, flora_target), run_time=1.16)
        self.at("check all four")
        self.play(panel[0].animate.set_stroke(CREAM, 5), run_time=1.17)
        self.finish()


def rock_marks():
    return [mark(False).move_to(p(5.48, 1.01 - .95 * i)) for i in range(4)]


class S06Tricky(SpokenScene):
    def construct(self):
        flora, stone, light = comparison()
        flora[0].rotate(-.075, about_point=flora[2].get_center())
        panel, rows = checklist()
        panel[0].set_stroke(CREAM, 5)
        misses = rock_marks()
        self.add(table(), panel, *rows.rows, flora, stone, light)
        self.at("try the checklist")
        self.play(FadeOut(flora), FadeOut(light),
                  stone.animate.scale(1.35).move_to(p(-3.43, -.10)), run_time=.76)
        self.at("on the rock", lead=.32)
        self.play(LaggedStart(*(Create(m) for m in misses), lag_ratio=.60), run_time=2.10)
        self.at("test each object")
        self.play(panel[0].animate.set_stroke("#8CAEA1", 3), run_time=.90)
        self.at("move it if")
        self.play(stone.animate.move_to(p(-4.86, -1.70)), run_time=1.37)
        self.play(FadeOut(stone), *(FadeOut(m) for m in misses), run_time=.49)
        self.at("with the car", lead=.46)
        toy = picture(car, 1.50, p(-3.02, -.38))
        self.play(FadeIn(toy, shift=RIGHT * 1.40), run_time=1.24)
        self.at("does it grow")
        self.play(Create(misses[0]), run_time=.41)
        self.at("make a baby")
        self.play(Create(misses[3]), run_time=.49)
        self.at("a dry seed", lead=.60)
        self.play(FadeOut(toy), FadeOut(misses[0]), FadeOut(misses[3]), run_time=.35)
        seed = picture(bean, 1.61, p(-4.64, -1.48))
        self.play(FadeIn(seed, shift=UP * .34), run_time=.64)
        thought = oval(5.38, 2.52, "#3B4242", "#B0C6B2").move_to(p(-3.02, 1.22))
        trail = VGroup(disc(-4.54, -.29, .11, "#B0C6B2"), disc(-4.74, -.53, .065, "#B0C6B2"))
        self.at("still alive")
        self.play(FadeIn(thought), FadeIn(trail), run_time=.82)
        water = picture(droplet, .79, p(-4.68, 1.24))
        heat = picture(sun, .97, p(-3.08, 1.24))
        growth = picture(sprout, 1.38, p(-1.68, 1.16))
        self.at("water and warmth", lead=.40)
        self.play(FadeIn(water, shift=DOWN * .12), run_time=.41)
        self.play(GrowFromCenter(heat), run_time=.54)
        self.at("let it sprout", lead=.26)
        self.play(GrowFromEdge(growth, DOWN), run_time=.98)
        self.finish()


def prediction():
    sorting = mats(("Living", "Nonliving"))
    dry = picture(leaf, 2.24, LEAF_AT)
    question = question_card("Living or Nonliving?", y=2.91, size=43, color=CREAM).shift(RIGHT * .5)
    return sorting, dry, question


class S07PredictQ(SpokenScene):
    def construct(self):
        sorting, dry, question = prediction()
        panel, rows = checklist()
        self.add(table(), panel, *rows.rows)
        self.at("picture the dry leaf")
        dry.move_to(p(-3.20, -.55))
        self.play(VGroup(panel, *rows.rows).animate.set_opacity(.52),
                  FadeIn(dry, shift=UP * .55), run_time=1.30)
        self.at("using just two piles")
        self.play(FadeOut(VGroup(panel, *rows.rows)), run_time=.52)
        self.play(*(FadeIn(shape) for mat_group in sorting for shape in mat_group[:2]),
                  dry.animate.move_to(LEAF_AT), run_time=.88)
        self.bring_to_front(dry)
        self.at("living and non", lead=.36)
        self.play(FadeIn(sorting[0][2]), run_time=.43)
        self.play(FadeIn(sorting[1][2]), run_time=.49)
        self.at("pause and decide")
        self.play(Write(question.question), run_time=.97)
        self.at("which pile")
        for mat_group, highlight, length in zip(sorting, ("#48806E", "#557D9B"), (1.53, 2.07)):
            self.play(mat_group[0].animate.set_fill(highlight),
                      rate_func=lambda t: 1 - abs(2 * t - 1), run_time=length)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.add(table(), *prediction())
        self.wait(float(os.environ["KX_DURATION"]))


def branch(petiole_tip):
    upper_tip, lower_tip = (-.83, .43), (-.25, -.29)
    twig = VGroup(line((-1.33, -.02), (0, 0), "#DEAF71", 11),
                  line((-.93, -.014), upper_tip, "#DEAF71", 7),
                  line((-.50, -.008), lower_tip, "#DEAF71", 7))
    foliage = VGroup(
        leaf("#559957", "#A7DB87", petiole=False).set_height(.75).rotate(1.28),
        leaf("#478662", "#9BCC7B", petiole=False).set_height(.57).rotate(2.79),
    )
    for blade, tip in zip(foliage, (upper_tip, lower_tip)):
        blade.shift(p(*tip) - blade[0].get_start())
    VGroup(twig, foliage).shift(petiole_tip)
    return twig, foliage


def final_sort():
    return (
        three_mats(),
        picture(plant, 2.15, p(-4.69, -.40)),
        picture(bean, .73, p(-3.40, -1.46)),
        picture(leaf, 1.30, p(-.22, -.27)),
        picture(stick, .87, p(.31, -1.48)),
        picture(rock, 1.13, p(4.31, -.77)),
    )


class S09PredictReveal(SpokenScene):
    def construct(self):
        sorting, dry, question = prediction()
        revised, flora, seed, former_leaf, twig, stone = final_sort()
        self.add(table(), sorting, dry, question)
        self.at("for this sort")
        rule = caption("Living: alive now or before", size=35, color=CREAM, y=2.91).set_x(0)
        self.play(swap(question, rule), sorting[0][0].animate.set_fill("#48806E"),
                  run_time=.91)
        self.at("alive now or")
        self.play(sorting[0][0].animate.set_fill(LIVING), run_time=1.27)
        self.at("the dry leaf goes")
        self.play(dry.animate.scale(.72).move_to(p(-3.03, -.57)), run_time=1.82)
        self.at("was part of")
        origin, foliage = branch(dry[1][0].get_start())
        self.play(Create(origin), run_time=.68)
        self.play(LaggedStart(*(GrowFromPoint(blade, blade[0].get_start()) for blade in foliage),
                              lag_ratio=.36),
                  run_time=1.36)
        self.at("a rock goes")
        first_stone = stone.copy().shift(LEFT * 1.10)
        self.play(FadeIn(first_stone, shift=LEFT * .46), run_time=1.06)
        self.at("for ages 8 to 10")
        ages = caption("Ages 8–10", size=36, color=CREAM, y=2.91).set_x(0)
        self.play(swap(rule, ages), run_time=.81)
        self.at("split the living pile", lead=.39)
        self.play(FadeOut(sorting[0][2]), FadeOut(sorting[1][2]), FadeOut(origin), FadeOut(foliage),
                  run_time=.26)
        self.play(Transform(VGroup(*sorting[0][:2]), VGroup(*revised[0][:2])),
                  Transform(VGroup(*sorting[1][:2]), VGroup(*revised[2][:2])),
                  FadeIn(VGroup(*revised[1][:2])), Transform(dry, former_leaf),
                  Transform(first_stone, stone), run_time=.95)
        self.bring_to_front(dry, first_stone)
        self.at("into alive now", lead=.20)
        self.play(FadeIn(revised[0][2]), FadeIn(revised[2][2]),
                  FadeIn(flora, shift=RIGHT * .31), FadeIn(seed, shift=UP * .29),
                  run_time=.62)
        self.at("and once alive", lead=.19)
        self.play(FadeIn(revised[1][2]), FadeIn(twig, shift=UP * .25), run_time=.70)
        self.finish()


class S10Safety(SpokenScene):
    def construct(self):
        container = basket()
        seeds = [picture(bean, .90, p(-3.61, -.40)),
                 picture(bean, .90, p(-1.84, -.53))]
        glass, lid = jar()
        glass.shift(RIGHT * 3.25 + DOWN * .25)
        lid.shift(RIGHT * 3.25 + UP * .72)
        self.add(table(), container, *seeds)
        self.at("stay with your child")
        supervision = caption("Stay with your child", 35, CREAM, y=2.92).set_x(0)
        self.play(Write(supervision), run_time=1.25)
        self.at("throughout the activity")
        self.play(container[0].animate.set_stroke(CREAM, 5),
                  run_time=1.18, rate_func=there_and_back)
        self.at("keep all small objects")
        self.play(FadeOut(supervision), run_time=.37)
        self.play(FadeIn(glass, shift=LEFT * .48), FadeIn(lid, shift=LEFT * .48), run_time=1.25)
        self.at("including large beans")
        self.play(*(Indicate(seed, color=CREAM, scale_factor=1.13) for seed in seeds),
                  run_time=1.04)
        under = boxed_label("Under 4: no small items", CREAM, size=34, pad=.24, fill_opacity=1)
        under.box.set_fill(DEEP)
        under.move_to(p(-2.64, 2.98))
        self.at("children under 4", lead=.35)
        self.play(FadeIn(under), run_time=.74)
        self.at("out of mouths", lead=.48)
        no_taste = boxed_label("No tasting", TEXT, size=36, pad=.25, fill_opacity=1)
        no_taste.box.set_fill(DEEP)
        no_taste.move_to(p(-2.63, .92))
        self.play(FadeIn(no_taste), run_time=.66)
        self.at("count the beans")
        self.play(FadeOut(no_taste), run_time=.35)
        self.bring_to_front(*seeds, lid)
        for seed, x in zip(seeds, (2.59, 3.89)):
            path = ArcBetweenPoints(seed.get_center(), p(x, -1.32), angle=-.98)
            self.play(MoveAlongPath(seed, path), run_time=.85)
        self.play(lid.animate.move_to(p(3.25, 1.97)), run_time=.56)
        self.at("a child is choking", lead=.42)
        urgent = boxed_label("Choking? Call 911", TEXT, size=40, pad=.30, fill_opacity=1)
        urgent.box.set_fill("#9C302D").set_stroke(RED, 4)
        urgent.move_to(p(-2.71, -.11))
        self.play(FadeOut(under), FadeOut(container), run_time=.45)
        self.play(FadeIn(urgent), run_time=.86)
        self.at("call 911")
        self.play(urgent.box.animate.set_stroke(CREAM, 5), run_time=1.03)
        self.finish()


class S11Walk(SpokenScene):
    def construct(self):
        meadow, pond, boundary = footpath()
        oak = picture(tree, 3.50, p(-3.96, .28))
        stone = picture(rock, 1.03, p(-.89, -1.49))
        lens = picture(magnifier, 1.94, p(-4.66, .75))
        self.add(table())
        self.at("optional 10")
        self.play(FadeIn(meadow), FadeIn(VGroup(oak, stone)), run_time=1.37)
        self.at("find 3 living")
        self.play(FadeIn(lens, shift=RIGHT * .35), run_time=.86)
        self.at("3 non", lead=.25)
        self.play(lens.animate.move_to(p(-.69, -1.46)), run_time=1.60)
        self.at("permitted path", lead=.38)
        self.play(FadeOut(lens), FadeIn(pond), run_time=1.14)
        self.at("away from roads")
        self.play(Create(boundary), run_time=1.50)
        close = boxed_label("Stay within arm’s reach", CREAM, size=33, pad=.25, fill_opacity=1)
        close.box.set_fill(DEEP)
        close.move_to(p(-1.93, 3.02))
        self.at("stay within arms")
        self.play(FadeIn(close), run_time=.80)
        self.at("near roads or water")
        self.play(boundary.animate.set_stroke(CREAM, width=6), run_time=1.14)
        self.at("never leave")
        together = boxed_label("Stay together near water", CREAM, size=33, pad=.25, fill_opacity=1)
        together.box.set_fill(DEEP)
        together.move_to(close)
        self.play(swap(close, together, run_time=1.14))
        self.at("water of any depth")
        self.play(pond[0].animate.set_stroke(CREAM, 5), run_time=1.55, rate_func=there_and_back)
        self.at("look without picking")
        self.play(FadeOut(together), FadeIn(lens, shift=LEFT * .47), run_time=.73)
        self.play(lens.animate.move_to(p(-3.89, .80)), run_time=1.30)
        self.at("wash hands", lead=.27)
        wash, bubbles = sink()
        wash.remove(bubbles)
        VGroup(wash, bubbles).move_to(p(.66, .40))
        handwash = caption("Wash hands", size=35, color=TEXT, y=2.98).set_x(-1.95)
        self.play(FadeOut(lens), FadeIn(wash, shift=UP * .22), run_time=.65)
        self.play(FadeIn(handwash), GrowFromCenter(bubbles), run_time=.70)
        self.at("check for ticks")
        ticks = caption("Check for ticks", size=35, color=TEXT, y=2.98).set_x(-1.95)
        self.play(swap(handwash, ticks), FadeOut(VGroup(wash, bubbles)), run_time=.91)
        self.finish()


class S12Payoff(SpokenScene):
    def construct(self):
        sorting, flora, seed, dry, twig, stone = final_sort()
        panel, rows = checklist()
        paper = pad(p(-3.19, -2.04))
        pen = picture(pencil, 1.65, p(-5.60, -2.00))
        guess = note_label("My rule", paper)
        checked = note_label("Rule checked", paper)
        self.add(table(), sorting, flora, seed, dry, twig, stone)
        self.at("looking closely")
        self.play(Indicate(seed, color=CREAM, scale_factor=1.16),
                  Indicate(dry, color=CREAM, scale_factor=1.10), run_time=1.43)
        self.at("stating a rule", lead=.35)
        living = mat("Alive now", LIVING, p(-4.70, .66), width=2.98, height=2.44)
        former = mat("Once alive", FORMER, p(-1.52, .66), width=2.98, height=2.44)
        for compact in (living, former):
            compact[2].set_y(2.27)
        self.play(FadeOut(sorting[0][2]), FadeOut(sorting[1][2]), FadeOut(sorting[2]),
                  FadeOut(twig), FadeOut(stone), run_time=.39)
        self.play(Transform(sorting[0][0], living[0]), Transform(sorting[0][1], living[1]),
                  Transform(sorting[1][0], former[0]), Transform(sorting[1][1], former[1]),
                  flora.animate.scale(.69).move_to(p(-5.16, .61)),
                  seed.animate.move_to(p(-4.04, .44)),
                  dry.animate.move_to(p(-1.49, .56)), run_time=.91)
        self.play(FadeIn(living[2]), FadeIn(former[2]), run_time=.25)
        self.play(FadeIn(paper), FadeIn(pen), run_time=.45)
        self.play(Write(guess), run_time=.55)
        self.at("they test that rule")
        self.play(FadeIn(panel, shift=LEFT * .35), run_time=.78)
        focus = RoundedRectangle(width=5.18, height=.73, corner_radius=.12,
                                 stroke_width=0, fill_color="#527B6C", fill_opacity=0)
        focus.move_to(p(3.22, 1.01))
        self.add(focus)
        for i in range(4):
            self.play(rows.reveal(i), run_time=.40)
        self.at("revise it")
        self.play(swap(guess, checked, run_time=1.02),
                  paper[0].animate.set_fill(LIVING), run_time=1.02)
        check = mark(True).scale(1.30).move_to(p(-3.17, -2.35))
        self.play(Create(check), run_time=.80)
        self.at("one clue alone")
        self.play(focus.animate.set_fill(opacity=1), run_time=1.29)
        self.at("checking every sign")
        self.play(FadeOut(focus),
                  *(Indicate(row[2], color=CREAM, scale_factor=1.19) for row in rows.rows),
                  panel[0].animate.set_stroke(CREAM, 5), run_time=1.47)
        self.finish()


class S13End(EndCard):
    LINE = "No single clue decides life; check the whole list together."
