"""How We Test Thinking. A schematic playroom carries the tasks across the film.

Blue = task apparatus, gold = action or observable measure, teal = skill
or interpretation, violet = context or an alternative explanation.
"""
from bp_parts import *

VIOLET = "#A888E0"
WALL, FLOOR, RUG = "#19212F", "#252936", "#3A465C"
WOOD, EDGE = "#5A4842", "#40323A"
NAVY, INK_BLUE, PALE_BLUE = "#152837", "#255775", "#81BDDA"
SKIN, HAIR = "#DDAA88", "#573D3E"
DESK_Y = -1.93


def p(x, y):
    return np.array([x, y, 0.0])


def panel(w, h, x, y, fill, outline=None, radius=0.17):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        fill_color=fill, fill_opacity=1, stroke_color=outline or fill,
        stroke_width=2.5 if outline else 0,
    ).move_to(p(x, y))


def shape(vertices, fill, outline=None, width=2.5, opacity=1):
    return Polygon(
        *[p(*xy) for xy in vertices], fill_color=fill, fill_opacity=opacity,
        stroke_color=outline or fill, stroke_width=width if outline else 0,
    )


def silhouette(vertices, fill, outline=None, width=2.5):
    points = [p(*xy) for xy in vertices]
    mob = VMobject().set_points_smoothly([*points, points[0]])
    return mob.set_fill(fill, 1).set_stroke(outline or fill, width if outline else 0)


def stroke(vertices, color, width=3):
    return VMobject().set_points_smoothly([p(*xy) for xy in vertices]).set_stroke(color, width)


def ellipse(w, h, x, y, fill):
    return Ellipse(width=w, height=h, fill_color=fill, fill_opacity=1,
                   stroke_width=0).move_to(p(x, y))


def mark(text, x=0, y=3.28, color=TEAL, size=34):
    return T(text, size, color, weight=MEDIUM).move_to(p(x, y))


def door(height=4.85, open_fraction=0):
    """The same door, seen from the table and in both study setups."""
    frame_w = 0.55 * height
    base = -height / 2
    width = (frame_w - 0.27) * (1 - 0.65 * open_fraction)
    leaf_x = -(frame_w - 0.27) / 2
    casing = panel(frame_w, height, 0, 0, "#596582", radius=0.12)
    recess = panel(frame_w - .08, height - .08, 0, 0, "#171D2B", radius=0.10)
    leaf = shape([
        (leaf_x, base + 0.11), (leaf_x + width, base + 0.11 + 0.23 * open_fraction),
        (leaf_x + width, -base - 0.12 - 0.39 * open_fraction),
        (leaf_x, -base - 0.12),
    ], "#333C53", "#67718A", 1.9)
    inset = panel(width * 0.72, height * 0.51, leaf_x + width / 2,
                  height * 0.13, "#3B465F", radius=0.08)
    knob = Dot(p(leaf_x + width * 0.83, -0.18), radius=0.075, color="#C39D71")
    return VGroup(casing, recess, leaf, inset, knob)


def table(top=DESK_Y, left=-6.65, right=3.69):
    return VGroup(
        shape([(left, top), (right - .27, top), (right, top - .45),
               (left + .22, top - .45)], WOOD),
        shape([(left + .22, top - .45), (right, top - .45),
               (right, top - .73), (left + .22, top - .73)], EDGE),
        Line(p(left + .30, top - .47), p(right - .10, top - .47),
             color="#816455", stroke_width=2),
    )


def playroom(view="table", show_door=True):
    """Change the framing around the tabletop, central rug, and right-hand door."""
    wall = Rectangle(width=13.6, height=7.6, fill_color=WALL, fill_opacity=1, stroke_width=0)
    floor = shape([(-6.8, -2.38), (6.8, -2.38), (6.8, -3.8), (-6.8, -3.8)], FLOOR)
    if view == "rug":
        rug = shape([(-4.8, -1.68), (5.28, -1.68), (6.62, -3.63), (-6.62, -3.63)], RUG)
        room_door = door(3.7).move_to(p(5.45, -0.50))
        ledge = table(-0.95, -6.65, -4.0)
    elif view == "door":
        rug = shape([(-3.1, -2.44), (4.04, -2.44), (5.1, -3.63), (-4.3, -3.63)], RUG)
        room_door = door(5.35).move_to(p(2.85, 0.06))
        ledge = table(-1.75, -6.65, -3.15)
    else:
        rug = shape([(-4.0, -2.7), (4.15, -2.7), (5.1, -3.63), (-5.1, -3.63)], RUG)
        room_door = door(4.35).move_to(p(5.0, -.24))
        ledge = table()
    if not show_door:
        room_door.set_opacity(0)
    return VGroup(wall, floor, rug, room_door, ledge).set_z_index(-5)


def person(height, x, foot, age="child", facing=-1, eyes=0):
    """Profile with independent pupils. Garment and hair distinguish returning visitors."""
    infant = age == "infant"
    top = 2.4 if infant else 3.46
    palette = {
        "infant": ("#4C8D9A", HAIR),
        "child": ("#6D688F", HAIR),
        "teen": ("#8076AA", "#4A3541"),
        "adult": ("#887BB2", "#4A3541"),
        "older": ("#887BB2", "#B0A8B7"),
        "other": ("#587B9E", "#ABA5A2"),
    }
    shirt, hair = palette[age]
    head_y = 1.7 if infant else 2.68
    legs = VGroup() if infant else VGroup(
        panel(.34, .92, -.27, .47, "#313A58"),
        panel(.32, .9, .24, .46, "#373F60"),
        ellipse(.52, .17, -.30, .08, NAVY), ellipse(.48, .16, .26, .08, NAVY),
    )
    torso = silhouette([
        (-.78, .20 if infant else .92), (-.69, .72 if infant else 1.65),
        (-.42, head_y - .42), (.22, head_y - .43),
        (.64, head_y - .80), (.74, .2 if infant else .96),
        (.35, .07 if infant else .82), (-.48, .07 if infant else .83),
    ], shirt)
    face = silhouette([
        (-.55, head_y + .12), (-.40, head_y + .55), (.10, head_y + .61),
        (.43, head_y + .37), (.51, head_y + .13), (.65, head_y - .03),
        (.50, head_y - .15), (.42, head_y - .38), (.13, head_y - .48),
        (-.26, head_y - .36), (-.51, head_y - .11),
    ], SKIN)
    fringe = silhouette([
        (-.55, head_y - .09), (-.63, head_y + .26), (-.44, head_y + .58),
        (-.03, head_y + .67), (.30, head_y + .59), (.48, head_y + .36),
        (.34, head_y + .31), (.05, head_y + .40), (-.08, head_y + .21),
        (-.34, head_y + .08), (-.47, head_y - .15),
    ], hair)
    eye = ellipse(.27, .17, .33, head_y + .07, TEXT)
    pupil = Dot(p(.36 + .021 * eyes, head_y + .065), radius=.063, color=NAVY)
    ear = ellipse(.20, .24, -.23, head_y - .09, "#BD866C")
    mob = VGroup(legs, torso, face, fringe, ear, eye, pupil)
    if facing == -1:
        mob.stretch(-1, 0, about_point=ORIGIN)
    mob.scale(height / top, about_point=ORIGIN).shift(p(x, foot))
    mob.pupil = pupil
    return mob


def watcher():
    return person(3.73, 4.85, -2.68, facing=-1).set_z_index(-1)


def hand(x, y, size=1, outline_only=False, facing=-1):
    """Side-view pointing or lifting hand, with the index finger leading."""
    fill = NAVY if outline_only else SKIN
    accent = GOLD if outline_only else "#895D52"
    palm = silhouette([
        (-1.12, -.34), (-1.12, .18), (-.56, .25), (-.18, .37),
        (.04, .30), (.28, .20), (.75, .18), (.95, .12), (.94, -.01),
        (.32, -.06), (.29, -.20), (.12, -.35), (-.27, -.39), (-.63, -.35),
    ], fill, accent, 2.4)
    thumb = stroke([(-.48, .15), (-.22, .03), (.03, .06), (.25, -.04)], accent, 2)
    return VGroup(palm, thumb).stretch(facing, 0, about_point=ORIGIN).scale(
        size, about_point=ORIGIN).shift(p(x, y))


MUG_X, GLASS_X = -2.65, 1.26
MUG_W, GLASS_W = 2.8, 1.38
MUG_H, GLASS_H = 2.3, 4.20
JUICE_AREA = 3.83


def liquid_polygon(corners, area):
    """Clip the cross-section at the horizontal liquid surface, conserving area."""
    def clipped(level):
        result = []
        for a, b in zip(corners, np.roll(corners, -1, axis=0)):
            a_wet, b_wet = a[1] <= level, b[1] <= level
            if a_wet:
                result.append(a)
            if a_wet != b_wet:
                result.append(a + (b - a) * ((level - a[1]) / (b[1] - a[1])))
        return np.array(result)

    low, high = min(corners[:, 1]), max(corners[:, 1])
    if area <= 1e-5:
        return VGroup()
    for _ in range(23):
        midpoint = (low + high) / 2
        polygon = clipped(midpoint)
        x, y = polygon.T
        held_area = abs(x @ np.roll(y, 1) - y @ np.roll(x, 1)) / 2
        if held_area < area:
            low = midpoint
        else:
            high = midpoint
    return shape(clipped(high), GOLD)


def vessel(x, y, width, height, amount, mug=False, angle=0, lip_at=None):
    """The liquid lies flat even as the glass or mug turns around its pouring lip."""
    body = shape([(-.15, 0), (width + .14, 0), (width + .19, height),
                  (-.19, height)], "#1D4259")
    sides = VGroup(
        Line(p(-.19, height), p(-.15, 0), color=BLUE, stroke_width=5),
        Line(p(-.15, 0), p(width + .14, 0), color=BLUE, stroke_width=5),
        Line(p(width + .14, 0), p(width + .19, height), color=BLUE, stroke_width=5),
        Line(p(-.23, height), p(width + .23, height), color=BLUE, stroke_width=3),
    )
    highlight = Line(p(-.06, .19), p(-.09, height - .21), color=PALE_BLUE, stroke_width=2)
    grip = VGroup()
    if mug:
        grip = stroke([(-.16, height * .79), (-.86, height * .78), (-.9, height * .41),
                       (-.18, height * .31)], BLUE, 8)
    k = np.array([width + .19 if angle < 0 else -.19, height])
    c, s = np.cos(angle), np.sin(angle)
    turn = np.array([[c, -s], [s, c]])
    dest = np.array([x - width / 2, y]) + k if lip_at is None else np.array(lip_at)
    parts = VGroup(grip, body, sides, highlight).rotate(angle, about_point=p(*k))
    parts.shift(p(*(dest - k)))
    corners = np.array([[.04, .09], [width - .04, .09], [width - .04, height - .1],
                        [.04, height - .1]])
    parts.add(liquid_polygon((corners - k) @ turn.T + dest, amount))
    return parts


def pouring(progress, reverse=False, tilt=1.0):
    """A shared transfer model for the hook, the concrete task, and conservation."""
    f = np.clip(progress, 0, 1)
    mug_area = JUICE_AREA * (f if reverse else 1 - f)
    glass_area = JUICE_AREA - mug_area
    if tilt == 0:
        return VGroup(
            vessel(MUG_X, DESK_Y, MUG_W, MUG_H, mug_area, mug=True),
            vessel(GLASS_X, DESK_Y, GLASS_W, GLASS_H, glass_area),
        )
    if reverse:
        outlet = interpolate(np.array([GLASS_X - GLASS_W / 2 - .19, DESK_Y + GLASS_H]),
                             np.array([-.68, 1.55]), tilt)
        mug = vessel(MUG_X, DESK_Y, MUG_W, MUG_H, mug_area, mug=True)
        glass = vessel(GLASS_X, DESK_Y, GLASS_W, GLASS_H, glass_area,
                       angle=(.46 + .36 * f) * tilt, lip_at=outlet)
        entry, level = MUG_X + .78, DESK_Y + .09 + mug_area / (MUG_W - .08)
    else:
        outlet = interpolate(np.array([MUG_X + MUG_W / 2 + .19, DESK_Y + MUG_H]),
                             np.array([-.42, 2.40]), tilt)
        mug = vessel(MUG_X, DESK_Y, MUG_W, MUG_H, mug_area, mug=True,
                     angle=-(.17 + .075 * f) * tilt, lip_at=outlet)
        glass = vessel(GLASS_X, DESK_Y, GLASS_W, GLASS_H, glass_area)
        entry, level = GLASS_X - .25, DESK_Y + .09 + glass_area / (GLASS_W - .08)
    parts = VGroup(mug, glass)
    if .0001 < f < .9999 and tilt > .95:
        start_x, start_y = outlet
        stream = stroke([(start_x, start_y), (interpolate(start_x, entry, .55), start_y + .02),
                         (entry, start_y - .45), (entry + .11, level)], GOLD,
                        2.5 + 6 * min(1, (1 - f) * 10))
        parts.add(stream)
    return parts


def transfer(picture, start, end, reverse=False, tilt_start=1, tilt_end=1):
    return UpdateFromAlphaFunc(picture, lambda mob, a: mob.become(
        pouring(interpolate(start, end, a), reverse, interpolate(tilt_start, tilt_end, a))))


def rattle(x=0, y=0, size=1, angle=0):
    grip = panel(.46, 1.7, 0, -.42, INK_BLUE, BLUE, .22)
    ring = Circle(radius=.35, stroke_color=BLUE, stroke_width=5,
                  fill_color=NAVY, fill_opacity=1).move_to(p(0, -1.14))
    bulb = ellipse(1.33, 1.19, 0, .78, INK_BLUE).set_stroke(BLUE, 4)
    seam = stroke([(-.61, .71), (0, .58), (.61, .71)], PALE_BLUE, 3)
    shine = stroke([(-.43, .96), (-.22, 1.17), (.09, 1.19)], BLUE, 5)
    return VGroup(grip, ring, bulb, seam, shine).rotate(angle, about_point=ORIGIN).scale(
        size, about_point=ORIGIN).shift(p(x, y))


def toy_bus(x=0, y=0, size=1, truck=False, riders=False):
    body = shape([(-1.82, -.55), (1.78, -.55), (1.78, .27), (1.38, .93),
                  (-1.57, .93), (-1.82, .64)], INK_BLUE, BLUE, 4)
    bumper = panel(3.60, .20, 0, -.49, PALE_BLUE, radius=.08)
    wheels = VGroup(*[VGroup(
        Dot(p(dx, -.54), radius=.35, color=NAVY).set_stroke(BLUE, 3),
        Dot(p(dx, -.54), radius=.125, color=PALE_BLUE),
    ) for dx in (-1.19, 1.11)])
    windows = VGroup(panel(.58, .51, 1.24, .53, NAVY, radius=.08))
    people = VGroup()
    if truck:
        windows.add(panel(2.23, .89, -.57, .29, "#2C6989", radius=.08))
        windows.add(Line(p(-1.51, .08), p(.39, .08), color=PALE_BLUE, stroke_width=2))
    else:
        for dx in [-1.28, -.60, .08, .72]:
            windows.add(panel(.55, .51, dx, .53, NAVY, radius=.07))
            if riders:
                people.add(ellipse(.28, .20, dx, .42, TEAL),
                           Dot(p(dx, .61), radius=.107, color=SKIN))
    return VGroup(body, bumper, wheels, windows, people).scale(size, about_point=ORIGIN).shift(p(x, y))


def abstract_cards():
    cards = VGroup()
    for x, order in [(-2.45, 1), (1.91, -1)]:
        card = panel(3.79, 3.68, x, -.05, NAVY, BLUE)
        premise = mark("If", x - .92, .98, BLUE, 32)
        outcome = mark("Then", x + .91, .98, BLUE, 32)
        triangle = Triangle(stroke_width=3, color=BLUE, fill_color=BLUE, fill_opacity=.31)
        triangle.scale(.48).move_to(p(x - .93 * order, -.37))
        circle = Circle(radius=.45, stroke_width=3, color=BLUE, fill_color=BLUE,
                        fill_opacity=.31).move_to(p(x + .93 * order, -.37))
        arrow = Arrow(p(x - .39, -.4), p(x + .39, -.4), color=PALE_BLUE, buff=.03,
                      stroke_width=3, max_tip_length_to_length_ratio=.25)
        cards.add(VGroup(card, premise, outcome, triangle, circle, arrow))
    return cards


class S00Hook(SpokenScene):
    def construct(self):
        vessels = pouring(.10)
        self.add(playroom(), vessels)
        self.at("did that glass")
        self.play(transfer(vessels, .10, .26), run_time=3.0, rate_func=linear)

        self.at("juice rises")
        self.play(transfer(vessels, .26, .57), run_time=4.72, rate_func=linear)
        self.at("child watching")
        child = watcher()
        self.play(FadeIn(child, shift=LEFT * .55), transfer(vessels, .57, .73),
                  run_time=1.6, rate_func=linear)

        self.at("height change")
        glance = highlight_span(p(2.40, -.92), p(2.40, .58))
        self.play(Create(glance), run_time=.78)
        self.play(FadeOut(glance), run_time=.55)

        self.at("what else")
        self.play(transfer(vessels, .73, .94), run_time=2.32, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How We Test Thinking"
    LESSON = "Cognitive, Moral and Socioemotional Development"

    def construct(self):
        vessels = pouring(.94)
        self.add(playroom(), vessels, watcher())
        title = T(self.TITLE, 44, TEXT, font=TITLE_FONT).move_to(p(.20, 3.46))
        lesson = T(self.LESSON, 28, TEXT).move_to(p(0, -3.19))
        self.play(FadeIn(title), FadeIn(lesson), transfer(vessels, .94, 1),
                  run_time=.73)
        self.play(transfer(vessels, 1, 1, tilt_end=0), run_time=1.20)
        self.wait(.07)


class S02Stages(SpokenScene):
    def construct(self):
        vessels = pouring(1, tilt=0)
        child = watcher()
        self.add(playroom(), vessels, child)
        self.at("how children reason")
        self.play(transfer(vessels, 0, 0, reverse=True, tilt_start=0), run_time=.71)
        self.play(transfer(vessels, 0, .32, reverse=True), run_time=1.15)
        piaget = mark("Piaget’s proposed stages", x=-.93, y=3.43, color=VIOLET)
        self.at("was one of")
        self.play(FadeIn(piaget), transfer(vessels, .32, 1, reverse=True), run_time=1.74)
        self.play(transfer(vessels, 1, 1, reverse=True, tilt_end=0), run_time=.63)

        self.at("he proposed four")
        toy = rattle(-.83, .51, 1.35)
        self.play(FadeOut(vessels, shift=LEFT * .56), FadeOut(child), run_time=.65)
        small_hand = hand(-2.23, -.26, 1.13, facing=1)
        self.play(FadeIn(toy, shift=LEFT * 1.3), FadeIn(small_hand, shift=LEFT * .8),
                  run_time=1.65)

        self.at("infants link")
        sensorimotor = mark("Sensorimotor")
        held = VGroup(toy, small_hand)
        self.play(Rotate(held, .37, about_point=p(-2.65, -.27)), run_time=.52)
        self.play(Rotate(held, -.66, about_point=p(-2.65, -.27)),
                  swap(piaget, sensorimotor, run_time=1.22), run_time=1.22)
        self.play(Rotate(held, .29, about_point=p(-2.65, -.27)), run_time=.55)
        self.at("children begin")
        bus = toy_bus(-.5, -.52, 1.38)
        pointing = hand(3.28, -.13, 1.18)
        text = mark("Bus", x=2.8, y=1.26, color=GOLD, size=31)
        self.play(FadeOut(held, shift=LEFT * 1.6), FadeOut(sensorimotor),
                  FadeIn(bus, shift=LEFT * 1.4), run_time=.60)
        self.play(FadeIn(pointing, shift=LEFT * .62), FadeIn(text), run_time=.59)
        pre = mark("Preoperational")
        self.play(FadeIn(pre), run_time=.62)

        self.at("apply logic")
        cup = pouring(0, reverse=True, tilt=0)
        older_hand = hand(3.78, .25, 1.22)
        self.play(FadeOut(bus, shift=LEFT * .80), FadeOut(pointing), FadeOut(text),
                  FadeOut(pre), FadeIn(cup), FadeIn(older_hand, shift=LEFT * .43), run_time=.44)
        self.play(transfer(cup, 0, 0, reverse=True, tilt_start=0),
                  older_hand.animate.shift(p(-.6, .86)), run_time=.59)
        concrete = mark("Concrete operational", x=-2.32)
        self.play(transfer(cup, 0, 1, reverse=True), FadeIn(concrete),
                  older_hand.animate.shift(p(-.38, -.43)), run_time=1.28,
                  rate_func=linear)
        self.play(transfer(cup, 1, 1, reverse=True, tilt_end=0),
                  FadeOut(older_hand, shift=RIGHT * .4), run_time=.47)

        self.at("later people can", lead=.41)
        cards = abstract_cards()
        pointing = hand(4.55, -1.10, 1.05)
        formal = mark("Formal operational")
        self.play(FadeOut(concrete), run_time=.20)
        self.play(FadeOut(cup), FadeIn(formal),
                  FadeIn(cards[0], shift=RIGHT * .7), FadeIn(cards[1], shift=LEFT * .7),
                  run_time=.50)
        self.play(FadeIn(pointing, shift=LEFT * .48), run_time=.45)
        self.play(pointing.animate.shift(p(-1.18, .02)), run_time=.75)
        self.at("abstract ideas")
        self.play(FadeOut(pointing, shift=RIGHT * .28), run_time=.54)
        self.play(FadeOut(cards), FadeOut(formal), run_time=.42)
        self.play(FadeIn(toy_bus(2.91, -.81, 1.01), shift=LEFT * .53), run_time=.64)
        self.finish()


def category(x, label):
    box = RoundedRectangle(width=5.2, height=4.39, corner_radius=.26,
                           stroke_color=TEAL, stroke_width=3,
                           fill_color="#162E38", fill_opacity=1).move_to(p(x, -.12))
    box.set_z_index(-1)
    title = mark(label, x, 1.63, TEAL, 31)
    return VGroup(box, title)


def truck_bubble():
    bubble = boxed_label("Truck", GOLD, size=32, pad=.25, fill_opacity=.12)
    bubble.move_to(p(3.01, 1.22))
    tail = shape([(2.69, .81), (2.92, .81), (2.79, .63)], GOLD)
    return VGroup(bubble, tail)


class S03Schemas(SpokenScene):
    def construct(self):
        bus = toy_bus(2.91, -.81, 1.01)
        trucks = category(-3.18, "Trucks")
        truck = toy_bus(-3.18, .46, .72, truck=True)
        self.add(playroom(), bus)

        self.at("called a framework")
        self.play(FadeIn(trucks, shift=RIGHT * .35), run_time=.57)
        self.play(FadeIn(truck, shift=RIGHT * .52), run_time=.49)
        self.at("organizing knowledge")
        schema = mark("Schema")
        self.play(FadeIn(schema), run_time=.8)

        self.at("child might call")
        pointing = hand(5.39, -.60, .90)
        speech = truck_bubble()
        self.play(FadeIn(pointing, shift=LEFT * .32), run_time=.67)
        self.play(FadeIn(speech), run_time=.78)
        self.play(FadeOut(pointing), run_time=.52)

        self.at("fitting the bus")
        self.play(FadeOut(speech), FadeOut(schema), bus.animate.shift(LEFT * 1.8),
                  run_time=1.09)
        self.at("existing category")
        self.play(Transform(bus, toy_bus(-3.18, -1.17, .82)), run_time=1.10)
        assimilation = mark("Assimilation")
        self.at("is assimilation")
        self.play(FadeIn(assimilation), run_time=.64)

        self.at("buses carry")
        detail = toy_bus(.54, -.28, 2.23, riders=True)
        self.play(FadeOut(assimilation), FadeOut(trucks), FadeOut(truck), run_time=.35)
        self.play(Transform(bus, detail), run_time=1.19)

        self.at("a separate category")
        buses = category(3.15, "Buses")
        self.play(FadeIn(trucks), FadeIn(truck), Transform(bus, toy_bus(3.15, -.4, 1.03, riders=True)),
                  run_time=1.18)
        self.play(FadeIn(buses), run_time=.49)
        self.bring_to_front(bus)
        self.at("revising categories")
        accommodation = mark("Accommodation")
        self.play(FadeIn(accommodation), run_time=.72)
        self.play(FadeOut(accommodation), FadeOut(bus), FadeOut(truck), FadeOut(trucks),
                  FadeOut(buses), run_time=.73)
        self.play(FadeIn(rattle(-2.1, -.32, 1.07, 1.32), shift=RIGHT * .48), run_time=.75)
        self.finish()


def rug_infant(close=False):
    return person(4.04 if close else 3.35, -4.31, -2.28, "infant", facing=1)


def hidden_rattle():
    return rattle(.62, -1.48, .99, 1.46)


def blanket(lift=0, translucent=False):
    """The lifted corner is part of the blanket, with the same footprint underneath."""
    cloth = silhouette([
        (-2.63, -2.13), (-2.01, -1.34), (-1.35, -.54), (-.62, -.30),
        (.22, -.50), (.94, -.44), (1.54, -.59), (2.55, -.19 + 1.54 * lift),
        (3.42, -1.28 + 1.42 * lift), (3.07, -2.25 + 1.72 * lift),
        (1.77, -2.37), (.55, -2.37), (-1.25, -2.40),
    ], "#286685", BLUE, 4)
    if translucent:
        cloth.set_fill("#286685", .20)
    pleat = stroke([(-1.78, -1.90), (-1.36, -1.24), (-.91, -.87)], "#5797B2", 4)
    fold = stroke([(1.31, -1.99), (2.35, -1.61 + .88 * lift),
                   (3.08, -1.46 + 1.40 * lift)], "#5797B2", 4)
    return VGroup(cloth, pleat, fold)


class S04SetHiddenToy(NarratedScene):
    def construct(self):
        room = playroom()
        toy = rattle(-2.1, -.32, 1.07, 1.32)
        adult_hand = hand(-4.08, -.47, 1.25, facing=1)
        self.add(room, toy)
        self.play(FadeIn(adult_hand, shift=RIGHT * .6), run_time=.66)
        self.play(toy.animate.shift(p(2.2, -.03)), adult_hand.animate.shift(p(2.2, -.03)), run_time=1.65)
        infant = rug_infant()
        self.play(Transform(room, playroom("rug")), Transform(toy, hidden_rattle()),
                  adult_hand.animate.shift(p(.43, -1.10)), FadeIn(infant, shift=UP * .35),
                  run_time=2.0)
        cloth = blanket()
        cloth.shift(UP * 2.28)
        lowering = hand(3.50, .18, 1.15)
        self.play(FadeOut(adult_hand), FadeIn(cloth), FadeIn(lowering), run_time=.7)
        self.play(cloth.animate.shift(DOWN * 2.28), lowering.animate.shift(DOWN * 1.37),
                  run_time=2.05)
        self.play(FadeOut(lowering, shift=UP * .68), run_time=.70)
        self.wait(.24)


HINGE = p(.29, -1.89)
SCREEN_LENGTH = 3.28
BOX_START = 1.27
BOX_HEIGHT = 1.43
CONTACT = np.arctan2(BOX_HEIGHT, BOX_START)
FRONT = np.pi - .13


def screen_point(angle):
    return HINGE + SCREEN_LENGTH * p(np.cos(angle), np.sin(angle))


def screen(angle, side=1.0, cutaway=False):
    """Side projection of the same hinge. CONTACT lands on the near top corner of the box."""
    back = p(.62 * side, .40 * side)
    tip = screen_point(angle)
    fill = "#2B6D8B"
    points = [HINGE, HINGE + back, tip + back, tip]
    face = shape([q[:2] for q in points], fill, BLUE, 4, .28 if cutaway else 1)
    inner_a = interpolate(HINGE, tip, .19) + back * .22
    inner_b = interpolate(HINGE, tip, .89) + back * .22
    edge = Line(inner_a, inner_b, color=PALE_BLUE, stroke_width=2.5)
    axle = Line(HINGE - back * .28, HINGE + back * 1.25, color=BLUE, stroke_width=8)
    pivot = Dot(HINGE, radius=.112, color=GOLD)
    return VGroup(face, edge, axle, pivot)


def hidden_box():
    x, y = HINGE[:2] + np.array([BOX_START, 0.0])
    dx, dy = .63, .40
    width = 1.89
    face = shape([(x, y), (x + width, y), (x + width, y + BOX_HEIGHT),
                  (x, y + BOX_HEIGHT)], "#255573", BLUE, 3)
    top = shape([(x, y + BOX_HEIGHT), (x + width, y + BOX_HEIGHT),
                 (x + width + dx, y + BOX_HEIGHT + dy), (x + dx, y + BOX_HEIGHT + dy)],
                "#45849F", BLUE, 3)
    side = shape([(x + width, y), (x + width + dx, y + dy),
                  (x + width + dx, y + BOX_HEIGHT + dy), (x + width, y + BOX_HEIGHT)],
                 "#1B3C58", BLUE, 3)
    return VGroup(face, side, top)


def swing(apparatus, start, stop, side_start=1.0, side_end=1.0, cutaway=False):
    return UpdateFromAlphaFunc(apparatus, lambda mob, a: mob.become(screen(
        interpolate(start, stop, a), interpolate(side_start, side_end, a), cutaway)))


def stopwatch(x, y, size=1):
    circle = Circle(radius=.72, stroke_color=GOLD, stroke_width=5, fill_color="#392F29",
                    fill_opacity=1)
    button = panel(.31, .22, 0, .84, GOLD, radius=.06)
    peg = panel(.18, .17, .52, .56, GOLD, radius=.04).rotate(-.58)
    needle = Line(ORIGIN, p(0, .51), color=GOLD, stroke_width=4)
    ticks = VGroup(*[
        Line(.55 * p(np.cos(t), np.sin(t)), .62 * p(np.cos(t), np.sin(t)),
             color="#A38255", stroke_width=2)
        for t in np.linspace(0, TAU, 8, endpoint=False)
    ])
    group = VGroup(circle, button, peg, ticks, needle, Dot(radius=.055, color=GOLD))
    group.scale(size).move_to(p(x, y))
    group.needle = needle
    return group


class S05HiddenObjects(SpokenScene):
    def construct(self):
        infant, cloth, toy = rug_infant(), blanket(), hidden_rattle()
        self.add(playroom("rug"), infant, toy, cloth)
        self.at("how can researchers")
        self.play(infant.animate.rotate(-.29, about_point=p(-4.31, -2.28)),
                  run_time=2.35, rate_func=linear)
        self.at("before they can")
        self.play(infant.animate.rotate(.17, about_point=p(-4.31, -2.28)),
                  run_time=1.52, rate_func=linear)

        self.at("still exists")
        self.play(Transform(cloth, blanket(translucent=True)), run_time=.61)
        permanence = mark("Object permanence", x=.45, y=2.49)
        self.at("object permanence")
        self.play(FadeIn(permanence), run_time=.54)
        self.play(Transform(cloth, blanket()), run_time=.77)

        self.at("searching under")
        reach = hand(4.95, -.92, 1.35, outline_only=True)
        self.play(FadeOut(permanence), FadeIn(reach, shift=LEFT * .55), run_time=1.04)
        self.at("movement and planning")
        self.play(Transform(cloth, blanket(lift=1)), reach.animate.shift(p(-.35, 1.43)),
                  run_time=1.03)
        self.play(Transform(cloth, blanket()), reach.animate.shift(p(.35, -1.43)),
                  run_time=.72)

        self.at("a looking test")
        apparatus = screen(FRONT, side=1.55)
        self.play(FadeOut(cloth, shift=RIGHT * .80), FadeOut(toy, shift=RIGHT * .45),
                  FadeOut(reach, shift=RIGHT * .6), run_time=.56)
        self.play(FadeIn(apparatus), run_time=.46)
        self.at("watch instead")
        self.play(swing(apparatus, FRONT, 2.06, 1.55, 1.55), Transform(infant, rug_infant(close=True)),
                  run_time=1.38)
        self.finish()


class S06SetLookingTest(NarratedScene):
    def construct(self):
        infant = rug_infant(close=True)
        apparatus = screen(2.06, side=1.55)
        self.add(playroom("rug"), infant, apparatus)
        tag = scope_tag("Schematic", size=28, color=TEXT)
        self.play(swing(apparatus, 2.06, .17, 1.55, 1.0), FadeIn(tag), run_time=2.60)
        self.play(swing(apparatus, .17, FRONT), run_time=2.25)
        box = hidden_box().shift(UP * 2.45)
        adult = hand(4.28, 1.48, 1.08)
        self.play(FadeIn(box), FadeIn(adult, shift=DOWN * .36), run_time=.47)
        self.play(box.animate.shift(DOWN * 2.45), adult.animate.shift(DOWN * 2.45), run_time=2.02)
        self.play(FadeOut(adult, shift=RIGHT * .46), run_time=.55)
        self.wait(.11)


class S07LookingTime(SpokenScene):
    def construct(self):
        infant = rug_infant(close=True)
        box, apparatus = hidden_box(), screen(FRONT)
        tag = scope_tag("Schematic", size=28, color=TEXT)
        self.add(playroom("rug"), infant, box, apparatus, tag)
        self.at("in a looking test")
        self.play(swing(apparatus, FRONT, 2.17), run_time=1.37)
        self.at("screen can stop")
        self.play(swing(apparatus, 2.17, CONTACT), run_time=1.31)
        contact = Dot(HINGE + p(BOX_START, BOX_HEIGHT), radius=.088, color=GOLD)
        self.play(FadeIn(contact), run_time=.20)
        self.play(swing(apparatus, CONTACT, FRONT), FadeOut(contact), run_time=.47)

        self.at("impossibly sweep through")
        self.play(swing(apparatus, FRONT, .14, cutaway=True), run_time=1.92)
        self.play(swing(apparatus, .14, 2.50, cutaway=True), run_time=.98)

        self.at("looking times suggested")
        watch = stopwatch(3.51, 2.41, 1.02)
        self.play(FadeIn(watch), run_time=.57)
        self.at("early sensitivity")
        sensitivity = boxed_label("Early sensitivity?", color=TEAL, size=34, fill_opacity=.40)
        sensitivity.move_to(p(.30, 2.78))
        self.play(FadeIn(sensitivity, run_time=.60),
                  Rotate(watch.needle, -2.13, about_point=watch[0].get_center(), run_time=1.72))

        self.at("later tests gave")
        mixed = mark("Mixed results", x=.30, y=2.78, color=VIOLET)
        self.play(swap(sensitivity, mixed, run_time=.92), FadeOut(watch), run_time=.92)
        self.play(swing(apparatus, 2.50, FRONT, cutaway=True), run_time=.80)

        self.at("motions appearance")
        stop_arc = Arc(radius=2.60, start_angle=FRONT, angle=CONTACT - FRONT,
                       arc_center=HINGE, color=VIOLET, stroke_width=7)
        full_arc = Arc(radius=2.92, start_angle=FRONT, angle=.14 - FRONT,
                       arc_center=HINGE, color=VIOLET, stroke_width=7)
        self.play(FadeOut(mixed), run_time=.29)
        self.play(Create(stop_arc),
                  swing(apparatus, FRONT, CONTACT, cutaway=True), run_time=1.10)
        self.play(FadeOut(stop_arc), swing(apparatus, CONTACT, FRONT, cutaway=True), run_time=.46)
        self.play(Create(full_arc),
                  swing(apparatus, FRONT, .14, cutaway=True), run_time=1.18)
        self.play(FadeOut(full_arc), run_time=.32)
        self.finish()


def highlight_span(a, b):
    """A single width or height trace with short perpendicular end marks."""
    direction = normalize(b - a)
    perp = rotate_vector(direction, PI / 2) * .12
    return VGroup(Line(a, b, stroke_width=4, color=GOLD),
                  Line(a - perp, a + perp, stroke_width=4, color=GOLD),
                  Line(b - perp, b + perp, stroke_width=4, color=GOLD))


def conservation():
    return mark("Conservation", x=-3.26, y=1.63)


class S08Conservation(SpokenScene):
    def construct(self):
        room = playroom("rug")
        infant = rug_infant(close=True)
        apparatus = screen(.14, cutaway=True)
        box = hidden_box()
        tag = scope_tag("Schematic", size=28, color=TEXT)
        self.add(room, infant, box, apparatus, tag)
        child = watcher()
        vessels = pouring(0, tilt=0)
        self.at("a task can reveal")
        self.play(FadeOut(infant, shift=DOWN * .36), FadeOut(box), FadeOut(apparatus), FadeOut(tag),
                  Transform(room, playroom()), run_time=1.02)
        self.play(FadeIn(vessels), FadeIn(child), run_time=.55)
        self.at("its demands and cues")
        self.play(transfer(vessels, 0, 0, tilt_start=0), run_time=.56)
        self.play(transfer(vessels, 0, 1), run_time=2.45, rate_func=linear)
        self.play(transfer(vessels, 1, 1, tilt_end=0), run_time=.57)

        self.at("looks higher")
        start = DESK_Y + .09 + JUICE_AREA / (MUG_W - .08)
        end = DESK_Y + .09 + JUICE_AREA / (GLASS_W - .08)
        height = highlight_span(p(2.33, start), p(2.33, end))
        self.play(Create(height), run_time=.73)
        self.at("glass is narrower")
        self.play(FadeOut(height), run_time=.43)
        width = highlight_span(p(GLASS_X - GLASS_W / 2, 2.59),
                               p(GLASS_X + GLASS_W / 2, 2.59))
        self.play(Create(width), run_time=.59)
        self.play(FadeOut(width), run_time=.42)

        self.at("same amount was")
        self.play(transfer(vessels, 0, 0, reverse=True, tilt_start=0), run_time=.63)
        self.play(transfer(vessels, 0, 1, reverse=True), run_time=1.86, rate_func=linear)
        self.play(transfer(vessels, 1, 1, reverse=True, tilt_end=0), run_time=.58)
        self.at("stayed the same")
        self.play(child.pupil.animate.shift(p(-.09, -.045)), run_time=.8)
        self.at("called conservation")
        self.play(FadeIn(conservation()), run_time=.82)
        self.finish()


def folder(open_fraction=1):
    """The brain stays in the same orientation on the folder's right page."""
    base = panel(9.76, 5.16, .08, -.21, "#20445F", BLUE, .18)
    over = shape([(-4.80, 2.21), (-4.65, 2.57), (-2.41, 2.57), (-2.07, 2.21)], INK_BLUE, BLUE, 2)
    paper = panel(9.24, 4.70, .08, -.20, "#24364C", radius=.12)
    hinge = p(-4.61, -.19)
    span = 8.9 * (1 - open_fraction)
    if open_fraction == 1:
        cover = panel(.19, 4.75, hinge[0] + .11, -.20, "#315F7B", BLUE, .08)
    else:
        cover = shape([(hinge[0], -2.62), (hinge[0] + span, -2.48),
                       (hinge[0] + span, 2.16), (hinge[0], 2.25)], "#2C6685", BLUE)
    return VGroup(over, base, paper, cover)


def brain(phase=0, highlight=None):
    """Lateral view facing left. Landmarks are schematic and the views share a scale."""
    cerebellum = silhouette([(1.18, -.46), (2.52, -.44), (3.1, -.66), (2.87, -1.36),
                              (2.20, -1.52), (1.32, -1.22)], "#557595", "#8EA5BE", 2.8)
    stem = silhouette([(1.18, -.71), (1.84, -.89), (1.69, -1.71), (1.43, -1.80),
                       (1.19, -1.44), (1.03, -1.05)], "#507394", "#90AAC6", 2.5)
    cortex = silhouette([(-3.35, .00), (-2.98, .88), (-2.29, 1.47), (-1.45, 1.74),
                         (-.65, 1.82), (.26, 1.72), (1.09, 1.60), (1.95, 1.23),
                         (2.70, .65), (3.13, .03), (3.04, -.52), (2.15, -.80),
                         (1.39, -.91), (.82, -1.21), (-.21, -1.25), (-.91, -.98),
                         (-1.61, -.91), (-2.46, -.76), (-3.10, -.47)], "#6586A5", "#9CB7CE", 3.2)
    patches = VGroup()
    if highlight == "primary":
        motor = silhouette([(-.65, 1.72), (-.32, 1.74), (.02, 1.38), (-.11, .90),
                            (-.42, .47), (-.65, .20), (-.83, .44), (-.67, .96),
                            (-.45, 1.34)], GOLD)
        sensory = silhouette([(-.21, 1.72), (.16, 1.65), (.46, 1.32), (.21, .88),
                              (-.06, .48), (-.36, .17), (-.51, .39), (-.30, .85),
                              (-.06, 1.30)], "#E2BB59")
        visual = silhouette([(2.73, .56), (3.00, .23), (3.12, -.04), (2.93, -.37),
                             (2.68, -.48), (2.50, -.25), (2.62, .07)], GOLD)
        patches.add(motor, sensory, visual)
    elif highlight == "association":
        frontal = silhouette([(-3.21, .02), (-2.87, .74), (-2.39, 1.06), (-1.89, 1.10),
                              (-1.67, .63), (-1.96, .22), (-2.02, -.37),
                              (-2.48, -.59), (-2.99, -.36)], GOLD)
        temporal = silhouette([(-.96, -.51), (-.27, -.45), (.39, -.56), (.97, -.38),
                               (1.6, -.29), (1.37, -.72), (.57, -1.10), (-.12, -1.13),
                               (-.73, -.87)], GOLD)
        patches.add(frontal, temporal)
    elif highlight == "tissue":
        patches.add(silhouette([(-2.85, .87), (-2.29, 1.40), (-1.22, 1.65), (-.40, 1.72),
                                (.68, 1.57), (1.82, 1.23), (2.66, .62), (2.39, .55),
                                (1.67, 1.01), (.57, 1.34), (-.41, 1.47), (-1.16, 1.40),
                                (-2.15, 1.16), (-2.68, .69)], "#92B5C7"))
    folds = VGroup(*[
        stroke(curve, "#365B79", 2.7)
        for curve in [
            [(-2.94, .13), (-2.46, .38 + phase), (-1.89, .21), (-1.53, .56)],
            [(-2.59, .92), (-2.08, 1.10), (-1.48, 1.01), (-1.15, 1.46)],
            [(-2.88, -.35), (-2.34, -.35), (-1.92, -.18), (-1.64, -.32)],
            [(-1.24, 1.18), (-.89, .87), (-1.13, .37), (-1.23, .04)],
            [(-.42, 1.63), (-.16, 1.29), (-.34, .83 + phase), (-.75, .26)],
            [(.10, 1.55), (.39, 1.17), (.14, .65), (-.14, .28)],
            [(.62, 1.47), (.52, 1.07), (.81, .72 + phase), (1.37, .68), (1.77, .99)],
            [(1.52, 1.19), (1.18, .98), (1.25, .52), (1.68, .25), (2.18, .38)],
            [(-1.54, -.50), (-1.08, -.14), (-.53, -.03),
             (.04, -.22), (.74, -.18), (1.36, .01), (2.17, -.08)],
            [(-.95, -.65), (-.62, -.91), (-.03, -.83), (.45, -.91), (1.03, -.52)],
            [(1.86, .78), (2.31, .59), (2.61, .33), (2.53, -.23), (2.22, -.52)],
            [(2.62, -.95), (2.14, -.98), (1.74, -1.13)],
            [(2.56, -1.16), (2.16, -1.31), (1.89, -1.28)],
        ]
    ])
    return VGroup(stem, cerebellum, cortex, patches, folds)


class S09SetAgeComparison(NarratedScene):
    def construct(self):
        room = playroom()
        vessels = pouring(0, tilt=0)
        child = watcher()
        child.pupil.shift(p(-.09, -.045))
        label = conservation()
        self.add(room, vessels, child, label)
        small = person(3.00, 2.81, -2.54, "child")
        adolescent = person(4.16, 2.81, -2.54, "teen")
        adult = person(4.95, 2.81, -2.54, "adult")
        tag = scope_tag("Schematic", size=28, color=TEXT)
        self.play(FadeOut(label), FadeOut(vessels, shift=LEFT * .55),
                  Transform(room, playroom("door")), Transform(child, small), run_time=1.60)
        self.play(FadeIn(tag), FadeTransform(child, adolescent), run_time=1.35)
        self.play(FadeTransform(adolescent, adult), run_time=1.27)
        binder = folder(.02)
        self.play(FadeOut(adult, shift=RIGHT * .24), Transform(room, playroom()),
                  FadeIn(binder, shift=UP * .47), run_time=1.60)
        sketch = brain()
        self.add(sketch)
        cover = binder[-1]
        self.bring_to_front(cover)
        self.play(UpdateFromAlphaFunc(cover, lambda mob, a: mob.become(folder(.02 + .98 * a)[-1])),
                  run_time=1.96)
        self.wait(.22)


class S10Maturation(SpokenScene):
    def construct(self):
        binder, drawing = folder(), brain()
        tag = scope_tag("Schematic", size=28, color=TEXT)
        self.add(playroom(), binder, drawing, tag)

        self.at("thinking also changes")
        self.play(Transform(drawing, brain(.10).scale(.85)), run_time=2.45)
        self.at("repeated brain scans")
        scan = brain(-.12).scale(.95)
        self.play(FadeTransform(drawing, scan), run_time=1.68)
        self.at("from childhood into")
        drawing = brain(.25)
        self.play(FadeTransform(scan, drawing), run_time=1.70)

        self.at("in that study")
        earlier = mark("Earlier: sensing and movement", x=.22, color=GOLD)
        self.play(Transform(drawing, brain(.25, "primary").scale(1.12)), FadeIn(earlier),
                  run_time=.65)
        self.at("areas that link")
        self.play(Transform(drawing, brain(.25).scale(1.12)), FadeOut(earlier),
                  run_time=.38)
        self.at("link information")
        later = mark("Later: linking information", x=.22, color=GOLD)
        self.play(Transform(drawing, brain(.25, "association").scale(1.12)), FadeIn(later),
                  run_time=1.09)

        self.at("scans could track")
        tissue = mark("Tissue changes", color=TEAL)
        self.play(Transform(drawing, brain(.25, "tissue")), swap(later, tissue, run_time=1.28),
                  run_time=1.28)
        self.at("exact changes within")
        unknown = mark("Cell changes unknown", color=VIOLET)
        self.play(Transform(drawing, brain(.25)), swap(tissue, unknown, run_time=1.55),
                  run_time=1.55)
        self.finish()


def puzzle(x=0, y=0, size=1, solved=False):
    board = panel(7.13, 4.32, 0, 0, "#173850", BLUE, .24)
    liner = panel(6.67, 3.86, 0, 0, "#1D455E", radius=.18)
    slots = VGroup()
    for dx, dy in [(-1.87, .85), (0, .85), (-1.87, -.85), (0, -.85)]:
        slots.add(panel(1.48, 1.31, dx, dy, NAVY, radius=.12))
    tiles = VGroup(
        shape([(-2.54, .28), (-2.54, 1.33), (-1.19, 1.33), (-1.19, .28)], "#2C7898"),
        shape([(-.68, .28), (-.68, 1.34), (.68, 1.34), (.68, .28)], "#2C7898"),
        shape([(-2.54, -1.39), (-2.54, -.30), (-1.19, -.30), (-1.19, -1.39)], "#2C7898"),
        shape([(-2.34, .44), (-2.34, 1.18), (-1.39, 1.18)], BLUE),
        shape([(-.46, .45), (.46, .45), (.46, 1.19)], BLUE),
        shape([(-2.34, -.47), (-1.39, -.47), (-2.34, -1.22)], BLUE),
    )
    t_x, t_y = (0, -.85) if solved else (2.06, .08)
    corner_y = t_y - .38 if solved else t_y + .38
    tile = VGroup(panel(1.35, 1.08, t_x, t_y, "#2C7898", BLUE, .08),
                  shape([(t_x - .46, corner_y), (t_x + .46, corner_y),
                         (t_x + .46, 2 * t_y - corner_y)], BLUE))
    group = VGroup(board, liner, slots, tiles, tile)
    group.scale(size, about_point=ORIGIN).shift(p(x, y))
    group.tile = tile
    return group


VOCAB_X, VOCAB_Y = -1.12, .11


def vocabulary(definition=False):
    term = "Able to recover" if definition else "Resilient"
    surface = panel(7.34, 4.61, VOCAB_X, VOCAB_Y, "#1A4057", BLUE, .24)
    rule = Line(p(VOCAB_X - 2.68, 1.56), p(VOCAB_X + 2.68, 1.56),
                color="#4786A5", stroke_width=3)
    return VGroup(VGroup(surface, rule), mark(term, VOCAB_X, VOCAB_Y, TEXT, 48))


def adult_trend(vocab=False):
    """Qualitative trends over the same adult-age interval, with no scores or age ticks."""
    backdrop = panel(3.57, 4.48, 4.69, -.24, NAVY, BLUE)
    axes = Plot(box=(3.25, 6.12, -1.07, .73), xr=(0, 1), yr=(0, 1),
                xlabel="Adult age", label_size=28, color=TEXT)
    tag = mark("Schematic", x=4.69, y=1.10, color=TEXT, size=28)
    if vocab:
        line = axes.curve(lambda age: .53 + .24 * age ** 2, color=GOLD, n=24)
    else:
        line = axes.curve(lambda age: .77 - .44 * age, color=GOLD, n=2)
    return backdrop, VGroup(axes, tag), line


class S11AdultTasks(SpokenScene):
    def construct(self):
        binder, drawing = folder(), brain(.25)
        tag = scope_tag("Schematic", size=28, color=TEXT)
        unknown = mark("Cell changes unknown", color=VIOLET)
        self.add(playroom(), binder, drawing, tag, unknown)
        tray = puzzle(-1.12, .06, 1.03)
        watch = stopwatch(4.67, 2.74, .79)

        self.at("in adulthood")
        self.at("different tasks can")
        self.play(FadeOut(binder, shift=LEFT * 1.85), FadeOut(drawing, shift=LEFT * 1.85),
                  FadeOut(unknown), FadeOut(tag), FadeIn(tray, shift=LEFT * 1.35),
                  run_time=1.60)
        self.play(FadeIn(watch), run_time=.62)

        self.at("fluid reasoning")
        label = mark("Fluid reasoning", x=-1.12)
        reach = hand(3.32, -.55, 1.09)
        self.play(FadeIn(reach, shift=LEFT * .38), FadeIn(label), run_time=1.03)
        self.play(reach.animate.shift(p(-.91, .64)), run_time=.78)
        self.at("unfamiliar puzzle")
        travel = p(-2.06, -.93) * 1.03
        self.play(Transform(tray.tile, puzzle(-1.12, .06, 1.03, solved=True).tile),
                  reach.animate.shift(travel),
                  Rotate(watch.needle, -1.64, about_point=watch[0].get_center()), run_time=1.72)
        self.at("tends to slow")
        graph, axes, falling = adult_trend()
        self.play(FadeOut(reach), FadeIn(graph),
                  Rotate(watch.needle, -.94, about_point=watch[0].get_center()), run_time=.37)
        self.play(FadeIn(axes, run_time=.30),
                  Create(falling, run_time=1.52, rate_func=linear))
        self.play(FadeOut(VGroup(axes, falling)), run_time=.20)
        self.play(FadeOut(tray), FadeOut(watch), FadeOut(label), FadeOut(graph), run_time=.27)

        word = vocabulary()
        learned = mark("Crystallized knowledge", x=VOCAB_X)
        self.at("crystallized knowledge", lead=.53)
        self.play(FadeIn(word, shift=UP * .52), run_time=.65)
        self.play(FadeIn(learned), run_time=.70)
        self.at("learned through education")
        reader = hand(4.96, .21, 1.25)
        self.play(FadeIn(reader, shift=LEFT * .55), run_time=.84)
        self.play(reader.animate.shift(p(-1.24, -.33)), FadeOut(word[1]), run_time=.41)
        surface = word[0]
        self.play(surface.animate.stretch(.09, 0, about_point=p(VOCAB_X, VOCAB_Y)),
                  run_time=.24)
        definition = vocabulary(True)
        self.play(Transform(surface, definition[0]), FadeOut(reader, shift=RIGHT * .65),
                  run_time=.29)
        self.play(FadeIn(definition[1]), run_time=.32)

        self.at("vocabulary often holds")
        graph, axes, rising = adult_trend(vocab=True)
        self.play(FadeIn(graph), run_time=.45)
        self.play(FadeIn(axes), run_time=.33)
        self.at("holds steady")
        self.play(Create(rising), run_time=2.25, rate_func=linear)
        self.finish()


def study_panels(left="Study A", right="Study B"):
    pair = TwoPanel(left, right,
                    colors=(VIOLET, VIOLET), top=3.27, bottom=-2.35,
                    gap=.47, width=12.67, size=32)
    pair.left_frame.set_fill("#212C43", 1)
    pair.right_frame.set_fill("#212C43", 1)
    return pair


LEFT_VISIT, RIGHT_VISIT = -3.28, 3.28
DOOR_BOTTOM = -1.99


def study_door(side, open_fraction):
    return door(3.91, open_fraction=open_fraction).move_to(p(side - .42, DOOR_BOTTOM + 3.91 / 2))


def returning_visitor(later=False):
    return person(3.26, LEFT_VISIT + .85, DOOR_BOTTOM, "older" if later else "adult")


def age_groups():
    return VGroup(
        person(3.22, RIGHT_VISIT - .23, DOOR_BOTTOM, "adult", facing=1),
        person(2.96, RIGHT_VISIT + 1.32, DOOR_BOTTOM, "other"),
    )


def study_question():
    card = question_card("Which tracks individual change?", size=34, y=-3.06)
    backing = panel(card.width + .66, .76, -.50, -3.06, "#181827")
    return VGroup(backing, card)


def study_room(answer=False, headings=True):
    pair = study_panels("Same people, later", "Different age groups") if answer else study_panels()
    scenes = VGroup(
        study_door(LEFT_VISIT, .91), study_door(RIGHT_VISIT, .84),
        returning_visitor(answer), age_groups(),
    )
    scopes = scope_tag("Schematic", size=28, color=TEXT)
    backs = VGroup(pair.left_frame, pair.right_frame)
    headers = VGroup(pair.left_head, pair.right_head) if headings else VGroup()
    return VGroup(backs, scenes, headers, scopes)


class S12SetStudyComparison(NarratedScene):
    def construct(self):
        room = playroom()
        graph, axes, rising = adult_trend(vocab=True)
        previous = VGroup(vocabulary(True), mark("Crystallized knowledge", x=VOCAB_X), axes, rising)
        self.add(room, graph, previous)
        tray = puzzle(-1.12, .06, 1.03)
        self.play(FadeOut(previous), run_time=.37)
        self.play(FadeOut(graph), FadeIn(tray, shift=UP * .35), run_time=.52)
        self.play(Transform(room, playroom("rug", show_door=False)),
                  Transform(tray, puzzle(0, -.23, .55)), run_time=1.62)
        pair = study_panels()
        frames = VGroup(pair.left_frame, pair.right_frame)
        tag = scope_tag("Schematic", size=28, color=TEXT)
        left, right = study_door(LEFT_VISIT, 0), study_door(RIGHT_VISIT, 0)
        self.play(FadeOut(tray), FadeIn(frames), FadeIn(left), FadeIn(right), FadeIn(tag), run_time=.70)
        visitor = returning_visitor()
        self.play(Transform(left, study_door(LEFT_VISIT, .91)), run_time=.73)
        self.play(FadeIn(visitor, shift=RIGHT * .34), run_time=.79)
        group = age_groups()
        self.play(Transform(right, study_door(RIGHT_VISIT, .84)), run_time=.73)
        self.play(FadeIn(group[0], shift=RIGHT * .35),
                  FadeIn(group[1], shift=LEFT * .34), run_time=1.22)
        self.wait(1.32)


class S13Predict(SpokenScene):
    def construct(self):
        backdrop = study_room(headings=False)
        self.add(playroom("rug", show_door=False), backdrop)
        pair = study_panels()
        mini_tray = puzzle(LEFT_VISIT - .91, -1.35, .30)

        self.at("imagine one study")
        self.play(FadeIn(pair.left_head), run_time=.61)
        self.at("adults a puzzle")
        self.play(FadeIn(mini_tray, shift=UP * .40), run_time=.80)

        self.at("another tests")
        self.play(FadeIn(pair.right_head), run_time=.65)
        self.at("same day")
        self.play(Transform(mini_tray, puzzle(0, -1.23, .39)), run_time=1.20)

        self.at("which study lets")
        self.play(FadeOut(mini_tray, shift=DOWN * .25), run_time=1.14)
        self.at("score changed", lead=.07)
        self.play(FadeIn(study_question(), shift=UP * .42), run_time=1.67, rate_func=linear)
        self.finish()


class S14Think(NarratedScene):
    def construct(self):
        self.add(playroom("rug", show_door=False), study_room(), study_question())
        self.wait(4.5)


class S15StudyAnswer(SpokenScene):
    def construct(self):
        room = playroom("rug", show_door=False)
        study, question, pair = study_room(headings=False), study_question(), study_panels()
        self.add(room, study, pair.left_head, pair.right_head, question)
        visitor = study[1][2]
        same_people = study_panels(left="Same people, later").left_head
        tray = puzzle(LEFT_VISIT - 1.02, -1.31, .35)
        self.at("follow the same people")
        self.play(FadeOut(question, shift=DOWN * .16), run_time=.30)
        self.play(Transform(visitor, returning_visitor(True)),
                  swap(pair.left_head, same_people, run_time=.77),
                  run_time=.77)
        self.play(FadeIn(tray, shift=UP * .32), run_time=.72)
        self.at("change over time")
        returning = person(4.28, 4.77, -2.70, "older").set_z_index(-1)
        self.play(Transform(tray, puzzle(-1.12, .06, 1.03)),
                  Transform(room, playroom()), FadeOut(study),
                  FadeOut(same_people), FadeOut(pair.right_head),
                  FadeIn(returning, shift=LEFT * .69), run_time=1.76)

        self.at("their scores can")
        reach = hand(1.92, .25, 1.25)
        self.play(FadeIn(reach, shift=LEFT * .81), run_time=1.16)
        self.at("with practice")
        path = p(-2.06, -.93) * 1.03
        solved = puzzle(-1.12, .06, 1.03, solved=True)
        self.play(Transform(tray.tile, solved.tile), reach.animate.shift(path),
                  run_time=1.62, rate_func=linear)

        self.at("a comparison of")
        study = study_room(answer=True)
        self.play(FadeOut(reach), FadeOut(tray), FadeOut(returning),
                  Transform(room, playroom("rug", show_door=False)), FadeIn(study), run_time=.66)
        seated = VGroup(
            person(2.94, RIGHT_VISIT - .92, -2.02, "adult", facing=1),
            person(2.77, RIGHT_VISIT + 1.08, -2.02, "other"),
        )
        desk = table(-1.00, .73, 5.85)
        self.play(Transform(study[1][3], seated), FadeIn(desk, shift=UP * .39), run_time=1.12)
        self.at("a snapshot")
        right_tray = puzzle(RIGHT_VISIT, -1.15, .29)
        self.play(FadeIn(right_tray, shift=UP * .25), run_time=.77)

        self.at("whether you watch")
        vessels = pouring(0, tilt=0)
        child = watcher()
        self.play(FadeOut(study), FadeOut(desk), FadeOut(right_tray),
                  Transform(room, playroom()), run_time=.84)
        self.play(FadeIn(vessels, shift=RIGHT * .44), FadeIn(child), run_time=.97)
        self.at("ask what else")
        self.play(transfer(vessels, 0, 0, tilt_start=0, tilt_end=1), run_time=.59)
        self.play(transfer(vessels, 0, .43), run_time=1.55, rate_func=linear)
        self.finish()


class S16End(EndCard):
    LINE = "To judge a change in thinking, check what the task measures."
