"""The Listening Walk, illustrated as a cut-paper backyard and sound map."""
from bp_parts import *

# COLOR MAP: GREEN for living sources, BLUE/TEAL for sound and the test,
# GOLD for questions and circles, RED for safety, GREY for road and hardware.
SKY = "#202A38"
LAWN = "#486657"
LAWN_LIGHT = "#66826A"
WOOD = "#906950"
LEAF = "#518552"
PAPER = "#FAE7BD"
INK = "#2B303B"
SKIN = "#DBA678"
SHIRT = "#3C8C98"
CHILD = "#C26947"
MAT = "#B57050"
SOUND = "#9ED7E0"



def point(x, y):
    return np.array([x, y, 0.0])


def slab(w, h, x, y, color, radius=0.12):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            stroke_width=0, fill_color=color, fill_opacity=1).move_to(point(x, y))


def oval(w, h, x, y, color):
    return Ellipse(width=w, height=h, stroke_width=0, fill_color=color,
                   fill_opacity=1).move_to(point(x, y))


def shape(vertices, color):
    return Polygon(*(point(*xy) for xy in vertices), stroke_width=0,
                   fill_color=color, fill_opacity=1)


def line(x1, y1, x2, y2, color, width=4):
    return Line(point(x1, y1), point(x2, y2), color=color, stroke_width=width)


def place(drawing, x, y, width=None):
    if width is not None:
        drawing.set_width(width)
    return drawing.move_to(point(x, y))


def yard():
    sky = slab(13.5, 7.5, 0, 0, SKY, 0.25)
    hills = shape([(-6.72, -0.7), (-6.72, 0.15), (-4.5, 0.38),
                   (-2, 0.18), (1.2, 0.53), (4.1, 0.72), (6.72, 0.51),
                   (6.72, -0.7)], "#394F4D")
    road = shape([(3.3, 0.26), (6.72, 0.55), (6.72, -0.32), (0.2, -0.61)], "#666E78")
    fence = VGroup(slab(7.4, 0.12, 3.0, -0.22, WOOD),
                   slab(7.4, 0.12, 3.0, -0.66, WOOD),
                   *(slab(0.16, 0.86, x, -0.41, "#AA7C5B") for x in np.linspace(-0.6, 6.6, 11)))
    grass = slab(13.5, 3.14, 0, -2.16, LAWN, 0.22)
    foreground = shape([(-6.69, -3.42), (-3.7, -2.91), (-0.8, -3.05), (3.5, -2.6),
                        (6.69, -2.78), (6.69, -3.64), (-6.69, -3.64)], LAWN_LIGHT)
    tree = shape([(-5.15, -2.38), (-4.78, 0.15), (-5.42, 0.96), (-5.23, 1.13),
                  (-4.66, 0.65), (-4.35, 1.86), (-4.03, 1.98), (-4.24, 0.27),
                  (-2.83, 0.83), (-2.65, 0.72), (-4.18, -0.18), (-4.09, -2.38)], WOOD)
    canopy = VGroup(oval(2.5, 1.53, -5.25, 1.82, LEAF),
                    oval(2.4, 1.72, -4.45, 2.51, "#61955F"),
                    oval(2.16, 1.49, -3.62, 1.76, "#48754C"),
                    oval(1.58, 0.81, -4.8, 1.34, "#578757"))
    # The dog belongs between the distant scenery and the fence.
    distance = VGroup(sky, hills, road).set_z_index(-2)
    return VGroup(distance, fence, grass, foreground, tree, canopy)


def bird():
    return VGroup(shape([(-.59, -.12), (-.17, .12), (-.08, -.12)], TEAL),
                  oval(.66, .43, .01, -.06, TEAL), oval(.36, .34, .27, .13, BLUE),
                  shape([(.42, .17), (.64, .08), (.42, .04)], GOLD),
                  Dot(point(.34, .16), radius=.033, color=INK),
                  oval(.35, .16, -.08, -.06, "#377B87").rotate(.3),
                  line(.02, -.24, -.02, -.37, WOOD), line(.15, -.24, .12, -.37, WOOD))


def car():
    return VGroup(slab(1.34, .38, 0, -.04, BLUE), shape([(-.51, .12), (-.25, .42),
                  (.28, .42), (.53, .12)], BLUE),
                  shape([(-.36, .16), (-.2, .34), (.22, .34), (.38, .16)], SKY),
                  oval(.26, .26, -.42, -.23, INK), oval(.26, .26, .43, -.23, INK),
                  slab(.14, .09, .58, -.04, PAPER, .04))


def dog():
    return VGroup(oval(.77, .4, -.13, -.03, "#BD815B"), oval(.43, .42, .32, .18, "#BD815B"),
                  oval(.23, .22, .54, .1, SKIN), oval(.16, .31, .21, .26, WOOD).rotate(-.37),
                  line(-.39, -.06, -.64, .24, WOOD, 6), line(-.32, -.12, -.32, -.34, WOOD, 6),
                  line(.13, -.12, .13, -.34, WOOD, 6), Dot(point(.43, .24), radius=.035, color=INK))


def leaves():
    return VGroup(line(-.62, -.19, .58, .22, WOOD), oval(.56, .28, -.27, .11, LEAF).rotate(.64),
                  oval(.59, .28, .12, -.13, "#78A265").rotate(-.27),
                  oval(.53, .26, .38, .3, LEAF).rotate(.42))


def insect():
    return VGroup(oval(.68, .42, 0, 0, CHILD), oval(.23, .28, .33, 0, INK),
                  line(-.25, 0, .23, 0, INK), *(Dot(point(x, y), radius=.049, color=INK)
                  for x in [-.14, .09] for y in [-.10, .10]))


def arrivals():
    return VGroup(place(bird(), -3.04, 1.14, 1.1),
                  place(car(), 5.29, .50, 1.1), place(dog(), 3.43, .10, 1.05).set_z_index(-1))


def wave():
    return VGroup(*(Arc(radius=r, start_angle=-.73, angle=1.46, color=SOUND, stroke_width=8)
                    for r in [.32, .61, .91, 1.22])).center()


def towel():
    mat = shape([(-2.55, -3.19), (2.85, -3.19), (1.98, -1.51), (-1.77, -1.51)], MAT)
    stripes = VGroup(*(line(-2.42 + d, -3.07 + d * .3, 2.69 - d, -3.07 + d * .3,
                             "#E0A179", 3) for d in [0, .27, .54]))
    return VGroup(mat, stripes)


def clipboard():
    return VGroup(slab(2.1, 2.6, 0, 0, WOOD), slab(1.85, 2.28, 0, -.04, PAPER),
                  slab(.79, .24, 0, 1.14, "#B8B4AA", .08))


def crayons():
    return VGroup(*(VGroup(slab(.91, .14, -.07, 0, color, .04),
                           shape([(.36, .07), (.55, 0), (.36, -.07)], color),
                           slab(.53, .15, -.1, 0, PAPER, .04)).rotate(a).shift(UP * y)
                    for color, a, y in [(TEAL, .22, -.22), (BLUE, -.13, .07), (GOLD, .13, .33)]))


def supplies():
    return VGroup(place(clipboard(), 1.51, -2.40, .87).rotate(-.16),
                  place(crayons(), 2.28, -2.65, .54))


def phone():
    return VGroup(slab(1.32, 2.24, 0, 0, INK), slab(1.12, 1.88, 0, .02, "#345263"),
                  slab(.36, .05, 0, -.99, GREY, .02))


def clock_face():
    return VGroup(Circle(radius=.24, stroke_color=GOLD, stroke_width=4),
                  line(0, 0, 0, .15, GOLD), line(0, 0, .10, -.04, GOLD))


def seat(color, facing=0, cupped=False, one_lap_hand=False):
    """Seated cut-paper person, with a profile nose and hands when viewed from the side."""
    legs = VGroup(oval(1.5, .34, 0, -.76, INK), oval(.86, .44, -.32, -.58, color),
                  oval(.86, .44, .32, -.58, color))
    torso = oval(1.17, 1.16, 0, -.22, color)
    head = oval(.83, .92, 0, .65, SKIN)
    hair = oval(.84 if not facing else .46, .83, -.17 if facing else -.025, .74, INK)
    if not facing:
        hands = VGroup(oval(.22, .24, -.61, -.53, SKIN), oval(.22, .24, .61, -.53, SKIN))
        return VGroup(legs, torso, head, hair, hands)
    nose = shape([(.35, .72), (.52, .57), (.34, .53)], SKIN)
    eye = line(.22, .69, .31, .69, INK, 2.5)
    ear_mark = oval(.18, .27, -.08, .59, "#B57357")
    if cupped:
        hands = VGroup(line(.12, -.32, -.32, .19, color, 15),
                       line(.25, -.28, .02, .22, color, 13),
                       oval(.23, .45, .02, .41, "#C58F68").rotate(.25),
                       oval(.24, .47, -.29, .48, SKIN).rotate(.25))
    else:
        hands = VGroup(line(.12, -.32, .45, -.4, color, 15))
        if not one_lap_hand:
            hands.add(line(.25, -.28, .64, -.46, color, 13))
        hands.add(oval(.23, .27, .45, -.4, SKIN))
        if not one_lap_hand:
            hands.add(oval(.21, .24, .64, -.46, SKIN))
    figure = VGroup(legs, torso, head, hair, nose, eye, ear_mark, hands)
    return figure if facing == 1 else figure.flip(UP)


def backyard_child(listening=False):
    return place(seat(CHILD, facing=int(listening), one_lap_hand=listening), .15, -1.85, 1.33)


def backyard_people(listening=False):
    return VGroup(place(seat(SHIRT), -1.43, -1.60, 1.72), backyard_child(listening))


def hand(fingers=1):
    palm = oval(.77, .86, 0, -.23, SKIN)
    thumb = oval(.23, .44, -.36, -.16, SKIN).rotate(.45)
    digits = VGroup(*(slab(.14, .55 - .047 * i, -.24 + i * .195, .39 - .023 * i, SKIN, .07)
                       for i in range(fingers)))
    return VGroup(palm, thumb, digits)


def listening_arm():
    return VGroup(line(.46, -1.86, .93, -1.48, CHILD, 16),
                  line(.93, -1.48, 1.25, -.86, SKIN, 13))


def raised_hand(fingers):
    return place(hand(fingers), 1.31, -.61, .64)


def fixed_text(words, x, y, size=36, color=TEXT):
    return T(words, size, color, weight=BOLD).move_to(point(x, y))


def prompt(words, y=2.62):
    return question_card(words, y=y, size=47, color=PAPER, max_w=9.0).shift(RIGHT * 1.8)


def timer_arc(tracker):
    x, y, radius = 4.62, 2.15, .90
    center = point(x, y)
    ring = Circle(radius=radius, color=GREY, stroke_width=7).move_to(center)
    progress = always_redraw(lambda: Arc(radius=radius, start_angle=PI / 2,
                                        angle=-TAU * max(.001, tracker.get_value()),
                                        arc_center=center, color=SOUND, stroke_width=22))
    number = fixed_text("2 min", x, y, 36)
    return VGroup(ring, progress, number)


def warning_mark(drawing, center=None):
    disc = Circle(radius=.82, color=RED, stroke_width=7)
    slash = line(-.57, .57, .57, -.57, RED, 8)
    return VGroup(disc, slash).move_to(drawing.get_center() if center is None else center)


def map_board():
    return VGroup(slab(11.88, 6.56, 0, -.05, WOOD, .24),
                  slab(11.50, 6.13, 0, -.16, PAPER, .12),
                  slab(1.77, .29, 0, 3.09, "#C4B496", .09))


MAP_POS = {"bird": (-1.77, .90), "car": (4.20, -.14), "dog": (4.17, 1.48),
           "insect": (-.94, -1.32), "leaves": (-4.07, .64)}


def map_marks(car_large=False, dog_small=False):
    return {
        "bird": place(bird(), *MAP_POS["bird"], 1.40),
        "car": place(car(), *MAP_POS["car"], 2.38 if car_large else 1.32),
        "dog": place(dog(), *MAP_POS["dog"], .75 if dog_small else 1.23),
        "insect": place(insect(), *MAP_POS["insect"], .97),
        "leaves": place(VGroup(shape([(-.19, -.52), (.15, -.52), (.07, .38), (-.10, .38)], WOOD),
                                oval(1.08, .67, -.30, .21, LEAF),
                                oval(1.0, .78, .23, .35, "#78A265"),
                                place(leaves(), .39, .14, .67)), *MAP_POS["leaves"], 1.95),
    }


def map_me():
    return VGroup(Dot(point(0, 0), radius=.12, color=INK),
                  fixed_text("me", 0, -.43, 33, INK))


def pitch_arrows():
    return VGroup(Arrow(point(-.63, .53), point(-.63, 1.32), buff=0, color=INK, stroke_width=5),
                  Arrow(point(4.2, -.95), point(4.2, -1.70), buff=0, color=INK, stroke_width=5))


def map_rings():
    locations = [("bird", .81), ("insect", .61), ("dog", .52)]
    return VGroup(*(Circle(radius=r, stroke_color="#A47610", stroke_width=5).move_to(point(*MAP_POS[key]))
                    for key, r in locations))


def tricky_ring():
    return DashedVMobject(Circle(radius=1.08, stroke_color="#A47610", stroke_width=8),
                         num_dashes=19).move_to(point(*MAP_POS["leaves"]))


def drawing_crayon(tip_x, tip_y):
    crayon = VGroup(slab(1.87, .35, 1.14, 0, "#327785", .06),
                    shape([(0, 0), (.31, -.18), (.31, .18)], "#327785"),
                    slab(1.05, .36, 1.12, 0, "#25485A", .045))
    return crayon.rotate(.24, about_point=ORIGIN).shift(point(tip_x, tip_y))


def map_rule(words):
    return caption(words, size=45, color=INK, y=-2.57).set_x(0)


def fan_table():
    return VGroup(slab(3.35, .22, 3.98, -.61, WOOD), slab(.18, 1.88, 2.62, -1.58, WOOD),
                  slab(.18, 1.88, 5.37, -1.58, WOOD))


def fan():
    center = point(4.14, 1.15)
    blades = VGroup(*(oval(.29, 1.01, 4.06, 1.67, "#88B4C3").rotate(-.32, about_point=center)
                      .rotate(a, about_point=center) for a in np.linspace(0, TAU, 4, endpoint=False)))
    grille = VGroup(*(Circle(radius=r, color="#9DABAF", stroke_width=2.3).move_to(center)
                      for r in [.37, .60, .83, 1.07]),
                    *(Line(center, center + 1.07 * point(np.cos(a), np.sin(a)),
                           color="#9DABAF", stroke_width=2) for a in np.linspace(0, TAU, 16, endpoint=False)))
    return VGroup(slab(.26, .80, 4.14, -.16, GREY), slab(1.89, .19, 4.14, -.42, GREY),
                  oval(2.37, 2.37, *center[:2], INK), blades, grille,
                  oval(.28, .28, *center[:2], BLUE))


def tucked_cord():
    cord = VMobject(color=INK, stroke_width=7)
    cord.set_points_smoothly([point(4.64, -.43), point(5.12, -.72), point(5.29, -1.11),
                              point(5.28, -1.62), point(5.37, -2.46)])
    return VGroup(cord, slab(.16, .07, 5.32, -1.07, GREY, .025),
                  slab(.16, .07, 5.34, -1.58, GREY, .025))


def fan_adult():
    return place(seat(SHIRT, 1), -3.26, -.91, 2.64)


def fan_child(direction=1, cupped=True):
    return place(seat(CHILD, direction, cupped), -.46, -.93, 2.20)


def cat():
    fur = "#CF905F"
    tail = ArcBetweenPoints(point(-.63, -.54), point(-1.65, -.10),
                            angle=-1.9, color=fur, stroke_width=18)
    body = oval(2.04, 1.31, -.21, -.43, fur)
    head = oval(1.35, 1.10, .47, .39, fur)
    ears = VGroup(VGroup(shape([(-.13, .58), (-.08, 1.5), (.47, .82)], fur),
                         shape([(-.055, .79), (-.02, 1.28), (.27, .86)], WOOD)),
                  VGroup(shape([(.48, .87), (1.1, 1.48), (1.06, .58)], fur),
                         shape([(.74, .87), (1.01, 1.26), (1.01, .76)], WOOD)))
    face = VGroup(oval(.14, .13, .42, .5, INK), oval(.14, .13, .84, .5, INK),
                  oval(.15, .09, .66, .32, WOOD), oval(.57, .23, .68, -.9, fur))
    return VGroup(tail, body, ears, head, face)


def horse():
    return VGroup(oval(1.68, .84, -.33, -.18, WOOD), oval(.53, 1.01, .43, .29, WOOD).rotate(-.34),
                  oval(.82, .47, .79, .68, "#BE906F"), oval(.16, .43, .63, 1.01, WOOD).rotate(.22),
                  oval(.16, .39, .90, 1.01, WOOD).rotate(-.22),
                  *(line(x, -.33, x - .11, -.88, WOOD, 7) for x in [-.88, -.59, .14, .34]),
                  line(-.97, -.13, -1.28, -.59, INK, 7),
                  Dot(point(.96, .75), radius=.045, color=INK))


def horse_yard():
    inset = slab(4.25, 3.11, 4.20, .88, "#394F4D", .2)
    rail = VGroup(*(slab(3.85, .12, 4.21, y, "#AC805C", .04) for y in [.29, .01]),
                  *(slab(.13, .64, x, .15, "#AC805C", .04) for x in [2.38, 4.25, 6.09]))
    return VGroup(inset, place(horse(), 5.03, 1.09, 1.93), place(seat(SHIRT, 1), 3.37, .86, .73),
                  rail, place(seat(SHIRT), 3.07, -.25, .70),
                  place(seat(CHILD), 3.71, -.28, .53))


def ear():
    return VGroup(oval(1.03, 1.66, 0, 0, SKIN).rotate(-.22),
                  ArcBetweenPoints(point(-.16, .38), point(.14, -.12), angle=-2.8,
                                   color="#A25D46", stroke_width=8),
                  oval(.23, .33, -.12, -.22, "#A25D46"))


def mower():
    return VGroup(slab(1.47, .3, 0, -.31, CHILD), slab(.60, .4, -.1, -.06, INK),
                  oval(.32, .32, -.46, -.46, INK), oval(.32, .32, .48, -.46, INK),
                  line(.48, -.19, 1.12, .69, INK, 8), line(1.08, .68, 1.38, .68, INK, 8))


def safety_caption(words):
    return fixed_text(words, .55, 2.72, 43, PAPER)


def pebble_and_acorn():
    pebble = shape([(-1.85, -.78), (-1.97, -.31), (-1.52, .35), (-.87, .53), (-.37, .11),
                    (-.28, -.51), (-.72, -.86), (-1.49, -.92)], GREY)
    acorn = VGroup(oval(1.11, 1.50, .76, -.39, "#C28355"),
                   oval(1.31, .63, .76, .15, WOOD), line(.77, .33, .88, .64, WOOD, 8)).rotate(-.28)
    drawing = VGroup(pebble, acorn)
    return VGroup(drawing, warning_mark(drawing).scale(2.35))


def berry_and_mouth():
    face = VGroup(oval(2.49, 2.8, 1.85, .01, SKIN),
                  shape([(.77, .46), (.29, -.01), (.82, -.15)], SKIN),
                  oval(.46, .15, .91, -.47, INK), oval(.19, .13, .99, .36, INK))
    wrist = VGroup(oval(2.55, .73, -1.23, -.70, SKIN).rotate(.19),
                   oval(.69, .48, -.24, -.45, SKIN))
    berry = VGroup(oval(.30, .30, .05, -.31, RED), oval(.29, .29, .21, -.18, RED),
                   oval(.26, .18, .24, .01, LEAF).rotate(.53))
    return VGroup(face, wrist, berry)


def wash_hands():
    basin = VGroup(slab(4.15, .27, 0, -1.49, "#C3D8D8"),
                   slab(.23, 1.24, -1.68, .54, GREY), slab(1.48, .23, -1.02, 1.06, GREY),
                   slab(.23, .38, -.37, .95, GREY))
    palms = VGroup(oval(2.35, .65, -.40, -.81, SKIN).rotate(.20),
                   oval(2.17, .58, .45, -.52, "#E2B58D").rotate(-.25))
    bubbles = VGroup(*(Circle(radius=r, stroke_color=PAPER, stroke_width=3).move_to(point(x, y))
                       for r, x, y in [(.13, -.46, -.48), (.17, -.17, -.64), (.11, .21, -.38), (.14, -.81, -.68)]))
    water = VGroup(*(slab(.07, .21, x, y, BLUE, .035) for x, y in
                     [(-.38, .54), (-.42, .18), (-.34, -.17), (-.53, .38)]))
    return VGroup(basin, palms, bubbles, water)


def tick_check():
    pants = VGroup(slab(1.64, 2.50, 1.16, .13, SHIRT),
                   slab(.12, 2.22, .56, .11, "#326877"), slab(1.58, .18, 1.18, -.96, "#326877"),
                   oval(2.08, .55, .99, -1.21, INK))
    tick = VGroup(oval(.20, .29, .98, -.21, INK),
                  *(line(.98, y, x, y + .13, INK, 2.5) for y in [-.31, -.24, -.17, -.10] for x in [.79, 1.17]))
    finger = VGroup(oval(1.55, .58, -1.06, -.42, SKIN).rotate(.22),
                    oval(.93, .24, -.37, -.20, SKIN).rotate(.11))
    return VGroup(pants, tick, finger)


# The source and listener positions also define the directions on the paper.
YARD_ROUTES = (
    ((-2.65, 1.13), (-.45, -.67)),      # bird
    ((-4.10, 1.45), (-1.45, -.32)),    # leaves
    ((5.04, .52), (1.75, -.69)),      # car
    ((3.76, .15), (1.61, -1.56)),      # dog
)
FAN_ROUTE = ((2.86, 1.02), (.72, .75))
FAN_HUB = point(4.14, 1.15)


def sound_mark(start, end, fraction=0, scale=1):
    origin, target = point(*start), point(*end)
    dx, dy = (target - origin)[:2]
    return wave().scale(scale).rotate(np.arctan2(dy, dx)).move_to(interpolate(origin, target, fraction))


def sound_pass(route, seconds=1.5, scale=1.3, color=SOUND):
    """Each set of wavefronts travels from its own source toward the listener."""
    start, end = map(lambda xy: point(*xy), route)
    mark = sound_mark(*route, scale=scale)
    mark.set_stroke(color=color, width=9 * scale)

    def travel(mob, fraction):
        mob.move_to(interpolate(start, end, fraction))
        mob.set_stroke(opacity=min(1.0, np.sin(PI * fraction) * 1.65))

    return UpdateFromAlphaFunc(mark, travel, run_time=seconds, rate_func=linear, remover=True)


def yard_sounds(*indices):
    return LaggedStart(*(sound_pass(YARD_ROUTES[i], 1.85) for i in indices), lag_ratio=.28)


def guessing_sheet():
    pad = VGroup(slab(2.93, 1.77, 0, 0, PAPER), slab(.77, .13, 0, .80, WOOD, .05))
    heading = fixed_text("Guess", -.70, .36, 30, INK)
    value = fixed_text("4", -.70, -.33, 43, INK)
    return VGroup(pad, heading, value).move_to(point(4.58, -1.90))


def listening_world():
    return VGroup(yard(), arrivals(), towel(), supplies())


def map_world():
    return VGroup(yard(), map_board())


def finished_map():
    marks = map_marks(True, True)
    return VGroup(map_board(), map_me()[0], *marks.values(), pitch_arrows(), map_rings(), tricky_ring())


def turn_fan(source, seconds):
    # A complete rotation keeps the resting blade position consistent across cuts.
    return Rotate(source[3], angle=TAU, about_point=FAN_HUB, run_time=seconds, rate_func=linear)


def fan_front():
    return VGroup(yard(), fan_table(), tucked_cord(), fan(), fan_adult(), fan_child())


def held_fan_sound():
    return VGroup(*(sound_mark(*FAN_ROUTE, fraction=f, scale=1.12) for f in (.10, .68)))


def fan_question():
    return question_card("Louder, fainter, or the same?", y=-3.08, size=44, color=PAPER).set_x(.40)


def ear_inset(facing):
    """Show sound approaching from the right both before and after the turn."""
    panel = slab(4.5, 1.80, -3.56, 2.33, "#283D48", .19)
    profile = VGroup(oval(1.02, 1.30, 0, 0, SKIN),
                     shape([(.42, .18), (.68, -.03), (.41, -.18)], SKIN),
                     oval(.25, .44, -.13, .05, "#AD6C54"),
                     ArcBetweenPoints(point(-.07, .46), point(-.12, -.29), angle=1.45,
                                      color=PAPER, stroke_width=10))
    if facing == -1:
        profile.flip(UP)
    return VGroup(panel, profile.move_to(point(-4.58, 2.33)))


def inset_sound(facing):
    if facing == 1:
        return LaggedStart(*(sound_pass(((-1.65, y), (-4.43, y)), 1.55, scale=.56)
                             for y in (2.67, 2.33, 1.99)), lag_ratio=.19)
    return sound_pass(((-1.65, 2.33), (-4.59, 2.33)), 1.75, scale=.56)


class S01Hook(SpokenScene):
    def construct(self):
        self.add(yard(), arrivals())
        question = prompt("How many sounds?")
        self.at("How many sounds")
        self.play(FadeIn(question, run_time=.55), yard_sounds(0, 1, 2, 3))
        self.at("Most of the time")
        self.play(yard_sounds(2, 0, 3, 1), run_time=3.25)
        self.at("Two still minutes")
        paper = supplies()[0]
        self.play(FadeOut(question), FadeIn(paper, shift=UP * .32), run_time=1.15)
        self.at("sheet of paper")
        self.play(yard_sounds(0, 1, 2), run_time=2.25)
        self.finish()


class S02Title(TitleCard):
    TITLE = "The Listening Walk: Parent Guide"
    LESSON = "The Listening Walk"

    def construct(self):
        self.add(yard(), arrivals())
        title = fit_text(self.LESSON, size=61, min_size=45, max_w=8.4,
                         font=TITLE_FONT, color=PAPER).move_to(point(1.42, 2.58))
        self.add(supplies()[0])
        self.play(FadeIn(title, run_time=.48), yard_sounds(0, 1, 2), run_time=self.narration_s)


class S03Payoff(SpokenScene):
    def construct(self):
        sheet, markers = supplies()
        self.add(yard(), arrivals(), sheet)
        clock = VGroup(clock_face(), T("30 minutes", 36, PAPER)).arrange(RIGHT, buff=.25)
        clock.move_to(point(1.55, 2.58))
        self.at("In about 30 minutes")
        self.play(FadeIn(clock), run_time=.58)
        self.at("your child sits")
        mat = towel()
        sheet.set_z_index(1)
        self.play(FadeIn(mat, shift=UP * .42), run_time=1.45)
        self.at("counts sounds")
        self.play(sound_pass(YARD_ROUTES[0], .85))
        self.at("draws a map")
        self.play(FadeIn(markers, shift=UP * .46), run_time=1.5)
        self.at("test their own ears")
        self.play(FadeOut(clock), run_time=.45)
        pair = backyard_people()
        self.play(FadeIn(pair), run_time=.63)
        child = pair[1]
        cupped = place(seat(CHILD, 1, cupped=True), .15, -1.85, 1.33)
        self.play(Transform(child, cupped), run_time=.85)
        self.at("listening closely")
        label = prompt("Listen closely")
        self.play(FadeIn(label, run_time=.43), sound_pass(YARD_ROUTES[1], 1.2))
        self.at("sorting what")
        sort = prompt("Sort sounds")
        self.play(swap(label, sort), run_time=.70)
        self.at("checking a guess")
        self.play(swap(sort, prompt("Guess, then check")), run_time=.78)
        self.finish()


class S04Gather(SpokenScene):
    def construct(self):
        self.add(yard(), arrivals(), towel())
        board = place(clipboard(), -1.15, -1.85, 1.65).rotate(-.10)
        markers = place(crayons(), .82, -2.53, 1.36)
        paper = board[1]
        backing = VGroup(board[0], board[2])
        timer = place(phone(), 2.42, -1.81, 1.26)
        timer.add(place(clock_face(), 2.42, -1.80, .65))
        timer[1].set_fill("#4C8E9B")
        self.at("Gather paper")
        self.play(FadeIn(paper, shift=UP * .34), run_time=.88)
        self.at("crayons a clipboard")
        self.play(FadeIn(markers, shift=LEFT * .23), run_time=.48)
        self.play(FadeIn(backing, shift=UP * .14), run_time=.43)
        self.bring_to_front(paper, board[2])
        self.at("timer and a mat")
        self.play(FadeIn(timer, shift=UP * .60), run_time=1.15)

        self.at("Pick a spot")
        pin = Circle(radius=.76, stroke_width=3, stroke_color=GOLD,
                     fill_color=PAPER, fill_opacity=1).move_to(point(.09, -.55))
        check = VMobject(color="#365D4B", stroke_width=16)
        check.set_points_as_corners([point(-.29, -.52), point(-.02, -.77), point(.46, -.29)])
        self.play(GrowFromCenter(pin), run_time=.65)
        self.play(Create(check), run_time=.70)
        self.at("away from roads")
        pond = oval(2.12, .74, 4.90, -1.51, "#628E9D")
        road_x = warning_mark(pond, point(5.40, .43)).scale(1.12)
        road_x[0].set_fill(RED, opacity=.38)
        self.play(Create(road_x), run_time=1.0)
        self.at("ponds and streams")
        pond_x = warning_mark(pond).scale(.80)
        self.play(FadeIn(pond), run_time=.45)
        self.play(Create(pond_x), run_time=.70)
        self.at("Stay close enough")
        self.play(FadeOut(timer), FadeOut(pin), FadeOut(check), FadeOut(pond), FadeOut(road_x),
                  FadeOut(pond_x), FadeOut(backing), FadeOut(paper), FadeOut(markers), run_time=.40)
        self.play(FadeIn(supplies()), FadeIn(backyard_people(), shift=UP * .30), run_time=1.05)
        self.finish()


class S05PredictListen(SpokenScene):
    def construct(self):
        people = backyard_people()
        self.add(listening_world(), people)
        question = prompt("How many sounds?")
        self.at("Ask first")
        self.play(Write(question.question), run_time=1.55)
        self.at("write the number")
        card, heading, value = guessing_sheet()
        self.play(FadeOut(question), FadeIn(card, shift=LEFT * .45), run_time=.68)
        self.play(FadeIn(heading), Write(value), run_time=1.05)
        self.at("set the timer")
        progress = ValueTracker(.001)
        ring = timer_arc(progress)
        self.play(FadeIn(ring), run_time=.52)
        self.play(progress.animate.set_value(.26), run_time=1.65, rate_func=linear)
        self.at("closes their eyes")
        self.play(Transform(people[1], backyard_child(listening=True)),
                  progress.animate.set_value(.43), run_time=1.30)
        self.at("holds up one finger", lead=.45)
        fingers = raised_hand(1)
        self.play(sound_pass(YARD_ROUTES[0], .68),
                  Succession(Wait(.36), AnimationGroup(FadeIn(listening_arm()), FadeIn(fingers, shift=UP * .15))),
                  progress.animate.set_value(.57), run_time=.96)
        for i, count, value in [(1, 2, .71), (2, 3, .87)]:
            self.play(sound_pass(YARD_ROUTES[i], .82),
                      Succession(Wait(.45), Transform(fingers, raised_hand(count))),
                      progress.animate.set_value(value), run_time=.86)
        self.finish()


class S06Check(SpokenScene):
    def construct(self):
        progress = ValueTracker(.87)
        ring = timer_arc(progress)
        people = backyard_people(listening=True)
        fingers = VGroup(listening_arm(), raised_hand(3))
        card = guessing_sheet()
        self.add(listening_world(), people, fingers, ring, card)
        self.at("When the timer ends")
        self.play(progress.animate.set_value(1), run_time=1.15, rate_func=linear)
        heard = fixed_text("Heard", 5.28, -1.54, 30, INK)
        tally = VGroup(*(line(x, -2.45, x, -1.98, INK, 5) for x in [5.04, 5.28, 5.52]))
        self.play(FadeOut(fingers), FadeIn(heard), run_time=.72)
        self.at("more or fewer")
        self.play(FadeIn(prompt("More or fewer?").shift(LEFT * .38)), LaggedStart(*(Create(t) for t in tally), lag_ratio=.60),
                  run_time=1.35)
        self.at("Expect anything")
        paused = VGroup(*(sound_mark(*YARD_ROUTES[i], fraction=.58, scale=1.24) for i in range(3)))
        self.play(FadeIn(paused), run_time=.64)
        self.play(LaggedStart(*(Indicate(w, color=PAPER, scale_factor=1.09) for w in paused), lag_ratio=.65),
                  run_time=2.30)
        self.at("depending on the place")
        self.play(FadeOut(ring, run_time=.55), FadeOut(paused, run_time=.7), yard_sounds(2, 0), run_time=2.03)
        self.finish()


class S07Map(SpokenScene):
    def construct(self):
        self.add(yard(), towel())
        self.at("Now the sound map")
        self.play(FadeIn(map_board(), shift=UP * .44), run_time=1.90)
        me = map_me()
        self.at("Put a dot")
        pen = drawing_crayon(0, 0)
        self.play(FadeIn(pen, shift=RIGHT * 1.30), run_time=.72)
        self.play(GrowFromCenter(me[0]), run_time=.50)
        self.at("label it me")
        self.play(Write(me[1]), FadeOut(pen, shift=RIGHT * .77), run_time=.95)
        marks = map_marks()
        self.at("draws each sound")
        self.play(DrawBorderThenFill(marks["bird"]), run_time=1.12)
        self.at("in the direction")
        pen = drawing_crayon(.40, .10)
        self.play(FadeIn(pen, run_time=.40))
        self.play(pen.animate.shift(RIGHT * 2.78 + DOWN * .23), run_time=.84)
        self.play(DrawBorderThenFill(marks["car"]), FadeOut(pen, shift=DOWN * .59), run_time=1.05)
        self.at("Near sounds go")
        near = map_rule("Near: close to dot")
        short = line(-.22, .12, -1.18, .62, "#A47610", 11)
        pen = drawing_crayon(*short.get_start()[:2])
        self.play(FadeIn(pen, shift=UP * .32), run_time=.36)
        self.play(Create(short), pen.animate.shift(short.get_end() - short.get_start()),
                  FadeIn(near), run_time=.65)
        self.play(FadeOut(pen, shift=UP * .32), run_time=.47)
        self.at("far sounds near")
        far = map_rule("Far: near edge")
        long = line(.35, .06, 3.38, -.10, "#A47610", 11)
        pen = drawing_crayon(*long.get_start()[:2])
        pen.stretch(-1, 0, about_point=long.get_start())
        self.play(FadeIn(pen), FadeOut(short), FadeOut(near), run_time=.29)
        self.play(Create(long), pen.animate.shift(long.get_end() - long.get_start()),
                  FadeIn(far), run_time=.83)
        self.play(FadeOut(pen, shift=UP * .38), run_time=.55)
        self.finish()


class S08MapRules(SpokenScene):
    def construct(self):
        marks = map_marks()
        updated = map_marks(True, True)
        self.add(map_world(), map_me(), marks["bird"], marks["car"])
        self.at("Add one rule")
        tip = point(4.06, 1.45)
        pen = drawing_crayon(*tip[:2]).rotate(.65, about_point=tip)
        self.play(FadeIn(pen, shift=LEFT * 1.37), run_time=.67)
        self.play(DrawBorderThenFill(marks["dog"]), FadeOut(pen, shift=UP * .30), run_time=1.00)
        self.at("Loud sounds are drawn")
        loud = map_rule("Loud: big, soft: small")
        self.play(Transform(marks["car"], updated["car"], run_time=1.48),
                  FadeIn(loud, run_time=.65))
        self.at("soft sounds small")
        self.play(Transform(marks["dog"], updated["dog"]), run_time=.79)
        self.at("High and low")
        pitch = map_rule("Pitch")
        # Shift the point of attention from the size of the pictures to arrow direction.
        self.play(swap(loud, pitch), run_time=1.08)
        self.at("called pitch")
        up, down = pitch_arrows()
        pen = drawing_crayon(*up.get_start()[:2])
        self.play(FadeIn(pen, shift=DOWN * .50), run_time=.72)
        self.at("an arrow up")
        self.play(GrowArrow(up), pen.animate.shift(UP * .79), run_time=.83)
        self.play(FadeOut(pen, shift=UP * .55), run_time=.47)
        self.at("down for a low")
        pen = drawing_crayon(*down.get_start()[:2]).rotate(PI, about_point=down.get_start())
        self.play(GrowArrow(down), FadeIn(pen, run_time=.36),
                  swap(pitch, map_rule("High: up, low: down")), run_time=.72)
        self.play(FadeOut(pen, shift=DOWN * .28), run_time=.38)
        self.finish()


class S09Living(SpokenScene):
    def construct(self):
        marks = map_marks(True, True)
        rings = map_rings()
        arrows = pitch_arrows()
        self.add(map_world(), map_me(), arrows, marks["bird"], marks["car"], marks["dog"])
        self.at("circle the sounds")
        bird_ring = rings[0]
        tip = bird_ring.get_right()
        pen = drawing_crayon(*tip[:2]).scale(.75, about_point=tip)
        self.play(FadeIn(pen), run_time=.24)
        self.play(Create(bird_ring, rate_func=linear),
                  Rotate(pen, TAU, about_point=bird_ring.get_center(), rate_func=linear), run_time=2.50)
        self.play(FadeOut(pen), run_time=.24)
        self.at("insects")
        self.play(DrawBorderThenFill(marks["insect"]), run_time=.43)
        self.play(Create(rings[1]), run_time=.32)
        self.at("dogs and people")
        self.play(Create(rings[2]), run_time=1.28)
        self.at("Talk about the tricky")
        self.play(DrawBorderThenFill(marks["leaves"]), run_time=1.30)
        self.at("Rustling leaves come")
        self.play(Create(tricky_ring()), run_time=.95)
        self.play(FadeIn(fixed_text("?", -4.09, 2.48, 43, INK)), run_time=.46)
        self.at("the wind makes")
        self.play(sound_pass(((-5.20, 1.62), (-2.94, 1.62)), 1.85, scale=.66, color="#327785"),
                  Write(map_rule("Tricky: tree or wind?"), run_time=1.25))
        self.finish()


class S10CupSetup(SpokenScene):
    def construct(self):
        self.add(yard(), fan_table())
        source = fan()
        adult = place(seat(SHIRT, 1), 1.45, -.94, 2.64)
        self.at("Choose a quiet")
        self.play(FadeIn(source), FadeIn(adult), run_time=1.2)
        self.at("steady sound")
        self.play(turn_fan(source, 1.40))
        self.at("Use a guarded fan")
        guard = source[4]
        self.play(guard.animate(rate_func=there_and_back).set_stroke(PAPER, width=4.5),
                  turn_fan(source, 1.40), run_time=1.40)
        cord = tucked_cord()
        self.at("its cord tucked")
        self.play(Create(cord[0]), run_time=.90)
        self.play(FadeIn(cord[1:]), run_time=.61)

        self.at("Sit your child")
        child = fan_child(cupped=False)
        self.play(Transform(adult, fan_adult()), run_time=.64)
        self.play(FadeIn(child, shift=RIGHT * .23), run_time=.53)
        self.at("arm's length back")
        span = DoubleArrow(point(.76, -2.62), point(3.75, -2.62), color=PAPER, buff=0, stroke_width=3)
        measure = fixed_text("At least an arm’s length", 2.26, -3.20, 32, PAPER)
        self.play(GrowFromCenter(span), run_time=.53)
        self.play(FadeIn(measure), run_time=.50)
        self.at("face the sound")
        self.play(FadeOut(span), FadeOut(measure), run_time=.45)
        self.play(turn_fan(source, 2.1), sound_pass(FAN_ROUTE, 1.55, scale=1.12))
        self.at("cup their hands")
        self.play(Transform(child, fan_child()), run_time=1.26)
        self.at("fingers together")
        self.play(turn_fan(source, 1.35), sound_pass(FAN_ROUTE, 1.35, scale=1.12))
        self.finish()


class S11PredictQ(SpokenScene):
    def construct(self):
        world = fan_front()
        source, child = world[3], world[5]
        self.add(world)
        self.at("A question for you")
        self.play(turn_fan(source, 2.1), sound_pass(FAN_ROUTE, 1.8, scale=1.12))
        self.at("hands cupped")
        # The actual turn is the next scene's reveal.
        self.play(Indicate(child[-1], color=PAPER, scale_factor=1), run_time=1.25)
        self.at("their back to")
        self.play(turn_fan(source, 1.70), sound_pass(FAN_ROUTE, 1.55, scale=1.12))
        self.at("Will the sound get")
        self.play(FadeIn(fan_question(), run_time=.62), turn_fan(source, 2.78),
                  sound_pass(FAN_ROUTE, 2.46, scale=1.12))
        self.play(FadeIn(held_fan_sound()), run_time=.96)
        self.finish()


class S12Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(fan_front(), held_fan_sound(), fan_question())
        self.wait(float(os.environ["KX_DURATION"]))


class S13Reveal(SpokenScene):
    def construct(self):
        world = fan_front()
        source, child = world[3], world[5]
        before = ear_inset(1)
        self.add(world, before)
        self.at("Most children hear")
        self.play(turn_fan(source, 2.7), inset_sound(1), sound_pass(FAN_ROUTE, 2.6, scale=1.12))
        self.at("turn around with")
        after = ear_inset(-1)
        self.play(Transform(child, fan_child(-1)), Transform(before[1], after[1]), run_time=1.28)
        self.play(turn_fan(source, 2.07), inset_sound(-1), sound_pass(FAN_ROUTE, 1.9, scale=1.12))
        self.at("usually sounds fainter")
        self.play(FadeIn(question_card("Usually fainter", y=-3.08, size=42, color=PAPER).set_x(.40)),
                  run_time=.65)
        self.at("bigger funnels now")
        self.play(Indicate(before[1][-1], scale_factor=1.08, color=GOLD, run_time=1.5),
                  turn_fan(source, 2.65), inset_sound(-1), sound_pass(FAN_ROUTE, 2.35, scale=1.12))
        self.finish()


def cupboard():
    return VGroup(slab(2.23, 2.72, .10, -.24, WOOD),
                  slab(1.92, 2.40, .10, -.24, INK),
                  VGroup(slab(1.88, 2.32, .10, -.24, "#AC805C"),
                         oval(.11, .17, .89, -.24, PAPER)))


class S14Cats(SpokenScene):
    def construct(self):
        pet = place(cat(), -3.10, -.18, 3.96)
        cabinet = cupboard()
        watchers = place(backyard_people(), -4.56, -2.53, 2.55)
        self.add(yard(), pet, cabinet)
        self.at("Cats and horses")
        horse_scene = horse_yard()
        self.play(FadeIn(horse_scene, shift=LEFT * .24), run_time=1.08)
        self.at("turn toward a sound")
        self.play(cabinet[2].animate.stretch(.27, 0, about_point=cabinet[1].get_left()), run_time=.76)
        turns = []
        for cat_ear in pet[2]:
            left, _, right = cat_ear[0].get_vertices()
            turns.append(Rotate(cat_ear, -.31, about_point=(left + right) / 2, run_time=1.1))
        self.play(sound_pass(((-.45, 1.23), (-2.21, 1.28)), 1.65, scale=1.02),
                  LaggedStart(*turns, lag_ratio=.38))
        self.at("what do you think")
        prompt_card = question_card("What do big ears help it do?", y=2.84, size=42,
                                    color=PAPER, max_w=8.6).set_x(1.40)
        self.play(FadeIn(prompt_card), run_time=.73)
        self.at("a pet your child knows")
        self.play(FadeIn(watchers, shift=RIGHT * .46), run_time=1.05)
        self.at("stay beside them")
        self.play(Indicate(watchers, scale_factor=1.045, color=PAPER), run_time=1.05)
        self.finish()


class S15Safety(SpokenScene):
    def construct(self):
        self.add(yard(), arrivals())
        adult = place(seat(SHIRT), -1.69, -.84, 2.72)
        child = place(seat(CHILD, -1), .93, -.84, 2.20)
        pair = VGroup(adult, child)
        self.at("Stay close enough")
        self.play(FadeIn(adult), run_time=.55)
        self.play(FadeIn(child, shift=LEFT * .22), run_time=.66)
        close = safety_caption("Close enough to touch")
        self.play(FadeIn(close), run_time=.78)
        self.at("Cup hands only")
        cupped = place(seat(CHILD, -1, True), .93, -.84, 2.20)
        quiet = safety_caption("Quiet sounds only")
        self.play(Transform(child, cupped), swap(close, quiet), run_time=.84)
        self.at("quiet everyday sounds")
        self.play(sound_pass(((-2.65, 1.13), (.44, .28)), 1.55, scale=1.25))
        self.at("never toward a road")
        road_cross = warning_mark(pair, point(5.18, .36))
        road_label = safety_caption("Never toward a road")
        self.play(Create(road_cross), swap(quiet, road_label), run_time=1.06)
        self.at("something loud starts")
        motor = place(mower(), 4.55, -1.32, 2.65)
        away = safety_caption("Loud? Move away")
        self.play(FadeOut(road_cross), FadeIn(motor, shift=LEFT * .22), swap(road_label, away), run_time=.84)
        self.at("move away")
        arrow = Arrow(point(2.98, -2.89), point(-3.35, -2.89), color=PAPER, stroke_width=6, buff=0)
        self.play(pair.animate.shift(LEFT * 1.35), GrowArrow(arrow), run_time=1.16)
        self.at("Nothing goes into", lead=.65)
        self.play(FadeOut(pair), FadeOut(motor), FadeOut(arrow), FadeOut(away), run_time=.29)
        closeup = place(ear(), -1.19, -.31, 1.93)
        swab = VGroup(line(1.2, -.37, 2.57, .04, PAPER, 8),
                      oval(.64, .23, 1.10, -.39, TEXT).rotate(.29))
        self.play(FadeIn(closeup), FadeIn(swab), run_time=.54)
        self.play(Create(warning_mark(swab, point(1.95, -.19))),
                  FadeIn(safety_caption("Nothing in ears")), run_time=.73)
        self.finish()


class S16Safety2(SpokenScene):
    def construct(self):
        self.add(yard())
        objects, cross = pebble_and_acorn().move_to(point(.50, -.25))
        self.at("Nothing from the ground")
        self.play(FadeIn(objects, shift=UP * .36), run_time=.90)
        self.play(Create(cross), run_time=1.18)
        self.at("pebbles and acorns")
        self.play(Indicate(objects[0], color=PAPER, scale_factor=1.11, run_time=.9),
                  Succession(Wait(.32), Indicate(objects[1], color=PAPER, scale_factor=1.10)),
                  run_time=1.03)
        self.at("can choke children")
        risk = safety_caption("Under 4: choking risk")
        self.play(FadeIn(risk), run_time=.70)
        self.at("Call 911")
        self.play(FadeOut(objects), FadeOut(cross), FadeOut(risk), run_time=.33)
        handset = place(phone(), .45, -.38, 2.02)
        self.play(FadeIn(handset, shift=UP * .26), run_time=.65)
        number = fixed_text("911", .45, -.26, 63)
        emergency = safety_caption("Choking: call 911")
        self.play(Write(number), FadeIn(emergency), run_time=.95)

        self.at("Never taste wild plants")
        self.play(FadeOut(handset), FadeOut(number), FadeOut(emergency), run_time=.28)
        plate = berry_and_mouth()
        plate[1:].shift(LEFT * .23)
        berry_cross = warning_mark(plate, point(-.05, -.22)).scale(1.32).set_z_index(1)
        self.play(FadeIn(plate[0]), Create(berry_cross), run_time=.69)
        self.at("berries or mushrooms")
        hand_and_berries = plate[1:]
        self.play(FadeIn(hand_and_berries, shift=LEFT * .32), run_time=.94)

        self.at("Wash hands after", lead=.45)
        self.remove(plate[0], hand_and_berries, berry_cross)
        basin, palms, bubbles, water = wash_hands()
        self.play(FadeIn(basin), FadeIn(palms), run_time=.55)
        self.play(LaggedStart(*(FadeIn(drop, shift=DOWN * .30) for drop in water), lag_ratio=.18),
                  LaggedStart(*(GrowFromCenter(b) for b in bubbles), lag_ratio=.25),
                  palms[0].animate(rate_func=there_and_back).shift(RIGHT * .31),
                  palms[1].animate(rate_func=there_and_back).shift(LEFT * .21), run_time=1.36)
        self.at("Check for ticks")
        self.play(FadeOut(basin), FadeOut(palms), FadeOut(bubbles), FadeOut(water), run_time=.30)
        pants, tick, finger = tick_check().scale(1.34).shift(DOWN * .15)
        self.play(FadeIn(pants), run_time=.46)
        self.play(FadeIn(finger, shift=RIGHT * .35), run_time=.47)
        self.play(finger.animate.shift(RIGHT * .63), FadeIn(tick), run_time=.82)
        self.finish()


class S17Return(SpokenScene):
    def construct(self):
        self.add(yard(), arrivals(), towel())
        board = finished_map().set_width(3.04).rotate(-.12).move_to(point(.55, -2.15))
        adult = place(seat(SHIRT), -1.85, -1.43, 1.72)
        child = place(seat(CHILD), -.35, -1.54, 1.33)
        self.at("Ask what your child")
        self.play(FadeIn(adult), FadeIn(child), run_time=.70)
        self.at("when they cupped")
        cupped = place(seat(CHILD, 1, cupped=True), -.35, -1.54, 1.33)
        self.play(Transform(child, cupped), run_time=1.30)
        self.at("Look back at the map")
        self.play(FadeOut(adult), FadeOut(child), FadeIn(board, shift=DOWN * .29), run_time=.88)
        self.at("trace where the sounds")
        self.play(yard_sounds(0, 1, 2), run_time=1.88)
        self.finish()


class S18End(EndCard):
    LINE = "Our ears are funnels that catch sound."
