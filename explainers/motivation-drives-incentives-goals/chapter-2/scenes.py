"""A kitchen-table story about enjoying practice and getting started.

Colour map: BLUE = body signals, VIOLET = alertness, AMBER = outside
cues, TEAL = personal goals. People, the instrument and the table use
neutral illustration colours. Camera cuts show details of the same world.
"""

from bp_parts import *
from bp_style import EndCard

AMBER = GOLD
VIOLET = "#A888E0"
INK = "#18202C"
WALL = "#202B39"
WOOD = "#465060"
PREDICT_WOOD = "#222D3A"
PAGE = "#E1E7E8"
SKIN = "#D9A58D"
FRIEND_SKIN = "#A86F5A"
HAIR = "#362B35"
SWEATER = "#9FAABA"
FRIEND_COAT = "#64778E"
GUITAR_WOOD = "#BA8774"

ENVELOPE_AT = (4.55, -1.58)
NOTEBOOK_AT = (0.38, -2.53)
CLUB_AT = (4.42, -2.48)
REMARK_LEFT = (-3.01, -2.39)
REMARK_RIGHT = (3.01, -2.39)
CHORD_REMARK = "That chord rang clearly"


def pt(x, y):
    return np.array([x, y, 0.0])


def at_point(mob, xy):
    return mob.move_to(pt(*xy))


def polygon(points, fill, edge=None, width=2):
    return Polygon(
        *(pt(*p) for p in points), fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=width if edge else 0,
    )


def silhouette(start, curves, fill, edge=None, width=2):
    shape = VMobject(fill_color=fill, fill_opacity=1, stroke_color=edge or fill,
                     stroke_width=width if edge else 0)
    shape.start_new_path(pt(*start))
    for c1, c2, end in curves:
        shape.add_cubic_bezier_curve_to(pt(*c1), pt(*c2), pt(*end))
    return shape.close_path()


def line(a, b, color, width=3):
    return Line(pt(*a), pt(*b), color=color, stroke_width=width)


def oval(w, h, xy, color, edge=None, width=2):
    return at_point(Ellipse(width=w, height=h, fill_color=color, fill_opacity=1,
                            stroke_color=edge or color, stroke_width=width if edge else 0), xy)


def rounded(w, h, xy, color, edge=None, radius=0.12):
    return at_point(RoundedRectangle(width=w, height=h, corner_radius=radius,
                                     fill_color=color, fill_opacity=1,
                                     stroke_color=edge or color, stroke_width=2 if edge else 0), xy)


def arm(points, color, width):
    path = VMobject(stroke_color=color, stroke_width=width)
    path.set_points_smoothly([pt(*p) for p in points])
    path.set_cap_style(CapStyleType.ROUND)
    return path


def portrait(x, y, skin=SKIN, coat=SWEATER, facing=1, happy=True):
    """Head, shoulders and expression. Eyes can turn independently."""
    torso = silhouette((-1.38, -1.36), [
        ((-1.31, -0.60), (-1.28, -0.09), (-0.73, 0.07)),
        ((-0.35, 0.25), (0.23, 0.20), (0.65, 0.10)),
        ((1.19, -0.03), (1.39, -0.54), (1.43, -1.36)),
        ((0.62, -1.42), (-0.65, -1.46), (-1.38, -1.36)),
    ], coat)
    neck = rounded(0.51, 0.59, (0, 0.18), skin)
    ear = oval(0.28, 0.40, (-0.58, 0.85), skin)
    face = oval(1.31, 1.55, (0, 0.88), skin)
    hair = silhouette((-0.65, 0.87), [
        ((-0.90, 1.43), (-0.47, 1.82), (-0.04, 1.79)),
        ((0.48, 1.86), (0.83, 1.57), (0.65, 1.20)),
        ((0.44, 1.27), (0.26, 1.33), (0.08, 1.50)),
        ((-0.13, 1.24), (-0.40, 1.22), (-0.49, 0.83)),
        ((-0.52, 0.76), (-0.59, 0.78), (-0.65, 0.87)),
    ], HAIR)
    eyes = VGroup(oval(.10, .12, (-.13, .96), INK), oval(.10, .12, (.32, .96), INK))
    nose = arm([(.17, .93), (.24, .76), (.17, .73)], "#9C6259", 2)
    mouth = arm([(.00, .65), (.15, .57 if happy else .63), (.30, .65)], INK, 2.7)
    face_group = VGroup(torso, neck, ear, face, hair, eyes, nose, mouth)
    if facing == -1:
        face_group.flip(UP, about_point=ORIGIN)
    face_group.shift(pt(x, y))
    face_group.eyes = eyes
    face_group.mouth = mouth
    return face_group


def finger_hand(x, y, angle=0, fret=False):
    palm = oval(.32, .48, (0, 0), SKIN)
    digits = VGroup(*[
        rounded(.085, length, (dx, dy), SKIN, radius=.04)
        for dx, dy, length in [
            (-.12, -.20, .23), (-.035, -.24, .29), (.05, -.25, .29), (.13, -.20, .22),
        ]
    ])
    thumb = oval(.12, .26, (-.16, -.07), SKIN).rotate(-.4)
    return VGroup(palm, digits, thumb).rotate(angle + (PI if fret else 0)).move_to(pt(x, y))


def strings(x0, x1, y, rise=0, bend=0):
    rows = VGroup()
    for offset in np.linspace(-.105, .105, 6):
        a, b = pt(x0, y + offset), pt(x1, y + rise + offset)
        strand = VMobject(stroke_color="#D5CBC8", stroke_width=1.05)
        strand.start_new_path(a)
        strand.add_cubic_bezier_curve_to(
            interpolate(a, b, .26) + UP * bend, interpolate(a, b, .68) - UP * bend / 2, b,
        )
        rows.add(strand)
    return rows


def guitar(strum_y=.64, fret_x=2.35, held=True):
    """The instrument and its two hands, in the wide kitchen angle."""
    body = silhouette((-2.77, .07), [
        ((-2.76, .94), (-2.35, 1.37), (-1.73, 1.24)),
        ((-1.23, 1.13), (-1.20, .69), (-.73, .82)),
        ((-.34, .92), (.12, 1.00), (.34, .70)),
        ((.60, .35), (.45, -.12), (.12, -.31)),
        ((-.10, -.51), (-.45, -.48), (-.74, -.35)),
        ((-1.16, -.22), (-1.34, -.65), (-1.89, -.67)),
        ((-2.42, -.69), (-2.72, -.42), (-2.77, .07)),
    ], GUITAR_WOOD, "#DBB3A4", 3.2)
    fretboard = polygon([(-.04, .17), (3.49, .48), (3.51, .78), (-.04, .53)], "#523D44")
    head = polygon([(3.36, .43), (4.04, .43), (4.25, .86), (3.52, .92)], GUITAR_WOOD)
    pegs = VGroup(*[oval(.14, .14, (x, y), GREY)
                    for x, y in [(3.57, .40), (3.77, .39), (3.97, .40),
                                 (3.64, .94), (3.85, .93), (4.06, .91)]])
    frets = VGroup(*[line((x, .18 + (x + .04) * .083), (x, .53 + (x + .04) * .069), GREY, 1.6)
                     for x in (.38, .79, 1.21, 1.64, 2.10, 2.57, 3.04, 3.48)])
    hole = oval(.63, .63, (-.78, .27), HAIR, "#E4BBAC", 4)
    bridge = rounded(.22, .57, (-1.98, .19), HAIR, radius=.045)
    strands = strings(-1.98, 3.61, .24, .43)
    instrument = VGroup(body, fretboard, head, pegs, frets, hole, bridge, strands)
    picking = finger_hand(-.90, strum_y, .45)
    fretting = finger_hand(fret_x, .64, -.12, fret=True)
    if held:
        instrument.add(picking, fretting)
    instrument.strings, instrument.picking, instrument.fretting = strands, picking, fretting
    return instrument


def chair(x=0, y=0):
    return VGroup(
        rounded(2.48, 1.55, (x, y + .29), "#3C4351", radius=.20),
        line((x - 1.05, y - .04), (x - 1.05, y - 1.56), "#596674", 8),
        line((x + 1.05, y - .04), (x + 1.05, y - 1.56), "#596674", 8),
    )


def envelope():
    paper = rounded(1.65, .86, ORIGIN[:2], "#987033", AMBER)
    flap = polygon([(-.79, .36), (.79, .36), (0, -.10)], "#D4AA5B")
    return at_point(VGroup(paper, flap), ENVELOPE_AT)


def closed_notebook():
    cover = polygon([(-1.13, -.44), (1.15, -.44), (.90, .43), (-.89, .43)], "#265762", TEAL)
    edge = line((-.96, -.35), (.98, -.35), PAGE, 2.5)
    spine = line((-.89, .37), (-1.10, -.36), TEAL, 5)
    return at_point(VGroup(cover, edge, spine), NOTEBOOK_AT)


def place_setting():
    glass = VGroup(
        polygon([(-.34, .37), (.34, .37), (.24, -.33), (-.24, -.33)], "#2F6073", BLUE),
        oval(.68, .22, (0, .37), "#2A4A59", BLUE, 2.5),
        oval(.49, .12, (0, -.27), "#438CA4"),
    ).move_to(pt(-4.70, -1.69))
    plate = VGroup(oval(1.56, .61, (0, 0), "#78818E"),
                   oval(1.15, .39, (0, .02), "#4A5866")).move_to(pt(-2.24, -1.63))
    return VGroup(glass, plate)


def kitchen(friend=False, book=True, prize=False, held=True, low_light=False, fret_x=2.35):
    """Single wide composition. Build each cut from these same landmarks."""
    wall = polygon([(-6.76, -1.30), (6.76, -1.30), (6.76, 3.70), (-6.76, 3.70)], WALL)
    daylight = polygon([(3.17, 3.54), (5.72, 3.54), (5.72, .66), (3.17, .66)],
                       "#3B4B60" if low_light else "#536677")
    trim = polygon([(3.10, .61), (5.82, .61), (5.82, .71), (3.10, .71)], "#82909E")
    background = VGroup(wall, daylight, trim)
    seat = chair()
    learner = portrait(-.31, 1.16)
    left_arm = arm([(-1.29, 1.06), (-1.83, .69), (-.90, .60)], SWEATER, 19)
    right_arm = arm([(.72, 1.04), (1.52, .27), (fret_x, .55)], SWEATER, 18)
    player = VGroup(learner, left_arm, right_arm)
    guest = portrait(-4.35, .60, FRIEND_SKIN, FRIEND_COAT, facing=-1)
    guest_arm = arm([(-4.96, .27), (-4.67, -.20), (-3.75, -.46)], FRIEND_COAT, 17)
    guest_hand = oval(.30, .22, (-3.68, -.46), FRIEND_SKIN)
    friend_group = VGroup(guest, guest_arm, guest_hand)
    tabletop = VGroup(
        polygon([(-5.30, -.88), (5.30, -.88), (6.76, -3.22), (-6.76, -3.22)], WOOD),
        line((-5.30, -.88), (5.30, -.88), "#697686", 3.4),
        polygon([(-6.76, -3.22), (6.76, -3.22), (6.51, -3.60), (-6.51, -3.60)], "#303947"),
    )
    instrument = guitar(fret_x=fret_x, held=held)
    notebook, reward, dishes = closed_notebook(), envelope(), place_setting()
    group = VGroup(background, seat, player)
    if not held:
        player.remove(left_arm, right_arm)
    if friend:
        group.add(friend_group)
    if held:
        group.add(instrument)
    group.add(tabletop, dishes)
    if book:
        group.add(notebook)
    if prize:
        group.add(reward)
    group.daylight, group.seat, group.player = daylight, seat, player
    group.learner, group.guitar = learner, instrument
    group.friend, group.guest_hand = friend_group, guest_hand
    group.guest_arm, group.guest = guest_arm, guest
    group.book, group.reward, group.table = notebook, reward, tabletop
    group.left_arm, group.right_arm = left_arm, right_arm
    return group


def strum(instrument, count=1, seconds=1.8):
    """A stroke across the strings, a return of the fingers and a decaying chord."""
    hand = instrument.picking
    strands = instrument.strings
    hand_home = hand.copy()
    straight = strands.copy()

    def move_hand(mob, alpha):
        phase = (alpha * count) % 1
        stroke = np.interp(phase, [0, .28, .55, 1], [0, 1, .88, 0])
        mob.become(hand_home).shift(DOWN * .49 * stroke + LEFT * .12 * stroke)

    def ring(mob, alpha):
        phase = (alpha * count) % 1
        amount = 0 if phase < .23 else .11 * np.exp(-5.8 * (phase - .23)) * np.sin(31 * (phase - .23))
        mob.become(straight)
        for strand in mob:
            strand.insert_n_curves(1)
            strand.points[1::4, 1] += amount
            strand.points[2::4, 1] -= amount

    return (UpdateFromAlphaFunc(hand, move_hand, run_time=seconds, rate_func=linear),
            UpdateFromAlphaFunc(strands, ring, run_time=seconds, rate_func=linear))


def change_chord(world, x, seconds):
    new_hand = finger_hand(x, .64, -.40 if x < 2 else -.12, fret=True)
    new_arm = arm([(.72, 1.04), (1.52, .27), (x, .55)], SWEATER, 18)
    return (Transform(world.guitar.fretting, new_hand, path_arc=.25, run_time=seconds),
            Transform(world.right_arm, new_arm, run_time=seconds))


def club_card(xy=CLUB_AT):
    card = boxed_label("Music club", AMBER, size=32, box=(2.74, .73),
                       fill_opacity=1, pad=.18)
    card.box.set_fill("#4F402D")
    card.label.set_color(TEXT)
    return at_point(card, xy)


def speech(text, xy, width=4.52):
    card = boxed_label(text, AMBER, size=33, box=(width, .93), pad=.26, fill_opacity=1)
    card.box.set_fill("#4F402D")
    card.label.set_color(TEXT)
    return at_point(card, xy)


def predict_picture(dim=False):
    # Clear the table surface for the two equivalent remarks.
    world = kitchen(friend=True, book=False)
    if dim:
        world.table[0].set_fill(PREDICT_WOOD)
    left = speech("Nice work", REMARK_LEFT)
    right = speech(CHORD_REMARK, REMARK_RIGHT)
    question = question_card("Which tells you what worked?", y=-1.50, color=TEXT, size=36)
    question.move_to(pt(0, -1.50))
    question.add(rounded(7.10, .70, (0, -1.50), "#232D3A", radius=.15))
    question.submobjects.reverse()
    return world, left, right, question


def chord_diagram(x, y, fingering, color=TEAL):
    """Four frets and six strings, shown as the diagram drawn in the notebook."""
    grid = VGroup(*[line((x + i*.14, y), (x + i*.14, y - .66), "#637481", 1.5)
                    for i in range(6)])
    grid.add(*[line((x, y - j*.165), (x + .70, y - j*.165), "#637481", 3 if j == 0 else 1.5)
               for j in range(5)])
    marks = VGroup(*[oval(.10, .10, (x + s*.14, y - (f-.5)*.165), color) for s, f in fingering])
    return VGroup(grid, marks)


def open_notebook(chords=True):
    """Detail cut of the tabletop notebook, with the club card side at right."""
    table = polygon([(-6.76, -3.65), (6.76, -3.65), (6.76, 3.65), (-6.76, 3.65)], WOOD)
    cover = rounded(11.80, 5.80, (0, 0), "#295764", TEAL, radius=.25)
    left = rounded(5.56, 5.34, (-2.82, .07), PAGE, radius=.15)
    right = rounded(5.56, 5.34, (2.82, .07), "#F1EEEE", radius=.15)
    seam = line((0, -2.49), (0, 2.62), "#77939B", 3)
    sheets = VGroup(left, right, seam)
    book = VGroup(cover, sheets)
    diagrams = VGroup(
        chord_diagram(-4.25, 1.72, [(1, 2), (2, 2)], "#286C72"),
        chord_diagram(-2.22, 1.72, [(2, 2), (3, 2), (4, 1)], "#286C72"),
    )
    circle = at_point(Ellipse(width=3.86, height=1.40, stroke_color="#2B727A", stroke_width=4.0), (-2.90, 1.37))
    if chords:
        book.add(diagrams)
    return table, book, sheets, diagrams, circle


def page_turn(sheet, color=PAGE, left_to_right=False):
    """A single page passing edge-on across the notebook seam."""
    near = UP * 2.58 + (LEFT if left_to_right else RIGHT) * 5.58
    far = DOWN * 2.54 + (LEFT if left_to_right else RIGHT) * 5.58
    page = Polygon(pt(0, 2.62), near, far, pt(0, -2.57),
                   fill_opacity=1, fill_color=color, stroke_width=0)

    def turn(mob, alpha):
        reach = np.cos(PI * alpha)
        lift = .46 * np.sin(PI * alpha)
        vertices = np.array([pt(0, 2.62), pt(near[0]*reach, near[1]+lift),
                             pt(far[0]*reach, far[1]+lift), pt(0, -2.57)])
        mob.set_points_as_corners(np.vstack([vertices, vertices[0]]))
        mob.set_fill(interpolate_color(ManimColor(color), ManimColor("#9DAEB5"), .55 * np.sin(PI * alpha)))

    sheet.add(page)
    return UpdateFromAlphaFunc(page, turn, remover=True)


def paper_text(words, xy, size=37, color=INK, weight=MEDIUM):
    return at_point(T(words, size=size, color=color, weight=weight), xy)


def notebook_plan():
    upper = paper_text("If seated after school", (2.83, .90), size=34)
    lower = paper_text("Then practice\nchord change", (2.83, -1.19), size=34, weight=BOLD)
    return VGroup(upper, lower)


def close_strum(fret_x=2.35):
    """Closer angle on the same sound hole, strings and picking fingers."""
    return guitar(fret_x=fret_x).rotate(.18).scale(1.62).move_to(pt(0, .62))


def close_reward():
    return envelope().scale(2.80).move_to(pt(0, .22))


def fretting_detail():
    """Close view of the same neck as the fingertips settle on a new chord."""
    neck = polygon([(-5.9, -1.58), (5.9, -.92), (5.9, 1.57), (-5.9, .97)], "#523D44", "#BA9696")
    frets = VGroup(*[line((x, -1.58 + (x + 5.9) * .056), (x, .97 + (x + 5.9) * .051),
                          "#B2A1A7", 4) for x in (-4.04, -1.78, .71, 2.97, 5.13)])
    strands = VGroup(*[line((-5.82, y), (5.82, y + .60), "#E4D8D4", 2.2)
                       for y in np.linspace(-1.32, .71, 6)])
    hand = finger_hand(1.32, -.83, -.26, fret=True).scale(3.0)
    sleeve = silhouette((.62, -3.53), [
        ((.81, -2.72), (1.12, -1.98), (1.07, -1.47)),
        ((1.24, -1.34), (1.43, -1.34), (1.61, -1.43)),
        ((1.71, -2.13), (1.65, -2.88), (1.49, -3.57)),
        ((1.18, -3.63), (.86, -3.61), (.62, -3.53)),
    ], SWEATER)
    return VGroup(neck, frets, strands, sleeve, hand), sleeve, hand


class S00Hook(SpokenScene):
    def construct(self):
        detail = close_strum()
        self.add(detail)
        self.play(*strum(detail, count=2, seconds=2.65))
        self.at("Why might prizes")
        reward = envelope()
        reward.scale(1.28).move_to(pt(4.76, -1.70))
        self.play(FadeIn(reward, shift=RIGHT * .82), run_time=1.1)
        self.at("Picture a guitar")
        self.play(*strum(detail, count=2, seconds=2.25))
        self.clear()
        world = kitchen(prize=True)
        self.add(world)
        self.at("Now there's a")
        self.play(world.reward.animate.shift(LEFT * .76 + DOWN * .17),
                  world.learner.eyes.animate.shift(RIGHT * .09 + DOWN * .04), run_time=1.35)
        self.at("The prize gives")
        self.clear()
        self.add(detail, reward)
        self.play(*strum(detail, count=2, seconds=2.95))
        self.finish()


class S01Title(TitleCard):
    TITLE = "Interest, Rewards and Follow-Through"
    LESSON = "Motivation: Drives, Incentives and Goals"

    def construct(self):
        world = kitchen(prize=True)
        world.reward.shift(LEFT * .76 + DOWN * .17)
        self.add(world)
        banner = rounded(10.80, .78, (0, -3.28), BG, radius=.15)
        title = fit_text(self.TITLE, max_w=10.15, size=48, min_size=40, font=TITLE_FONT)
        title.move_to(banner)
        self.play(FadeIn(banner, run_time=.33), FadeIn(title, run_time=.42),
                  *strum(world.guitar, seconds=1.33))
        self.wait(.42)
        self.play(FadeOut(banner), FadeOut(title), run_time=.24)
        self.finish()


class S02ReasonsToPlay(SpokenScene):
    def construct(self):
        world = kitchen(prize=True)
        world.reward.shift(LEFT * .76 + DOWN * .17)
        self.add(world)
        enjoyment = at_point(boxed_label("For enjoyment", TEXT, size=32), (-4.44, 1.90))
        outside = speech("For a reward", (4.20, -2.61), width=3.63)
        self.play(*strum(world.guitar, count=3, seconds=3.44))
        self.at("intrinsic motivation")
        detail = close_strum()
        detail_enjoyment = at_point(boxed_label("For enjoyment", TEXT, size=36), (-3.12, 2.92))
        self.clear()
        self.add(detail, detail_enjoyment)
        self.play(*strum(detail, count=2, seconds=2.20))
        self.at("Extrinsic motivation")
        self.clear()
        prize = close_reward()
        self.add(prize)
        flap = prize[1]
        self.play(Transform(flap, flap.copy().stretch(-1, 1, about_point=flap.get_top())),
                  run_time=2.12)
        self.at("an outside reward")
        self.clear()
        self.add(world, enjoyment, outside)
        self.play(world.learner.eyes.animate.shift(RIGHT * .10 + DOWN * .05), run_time=.58)
        self.at("to avoid a penalty")
        self.play(world.learner.eyes.animate.shift(LEFT * .10 + UP * .05), run_time=.56)
        self.at("You can enjoy")
        self.clear()
        detail_envelope = envelope().move_to(pt(4.20, -1.55))
        self.add(detail, detail_enjoyment, detail_envelope, outside)
        self.play(*strum(detail, count=2, seconds=2.72))
        self.at("The same practice")
        self.clear()
        self.add(world, enjoyment, outside)
        self.play(*change_chord(world, 1.79, .89))
        self.play(*strum(world.guitar, count=2, seconds=2.15))
        self.finish()


class S03ExpectedPrize(SpokenScene):
    def construct(self):
        world = kitchen(prize=True, fret_x=1.79)
        world.reward.shift(LEFT * .76 + DOWN * .17)
        self.add(world)
        prize = speech("Prize for finishing", (4.69, -2.63), width=3.78)
        self.play(world.reward.animate.shift(LEFT * 1.89 + DOWN * .57),
                  *change_chord(world, 2.08, 1.80), run_time=1.80)
        self.at("can make practice")
        self.play(FadeIn(prize), run_time=.48)
        self.at("feel like something")
        self.play(world.learner.eyes.animate.shift(RIGHT * .09 + DOWN * .10), run_time=1.20)
        self.play(world.guitar.picking.animate.shift(UP * .16 + LEFT * .20), run_time=.96)
        self.at("Once the prize")
        self.play(FadeOut(prize), run_time=.27)
        self.play(world.daylight.animate.set_fill("#3B4B60"), FadeOut(world.reward, shift=RIGHT * 1.30),
                  run_time=1.29)
        self.at("may play less")
        stand = VGroup(arm([(4.67, -2.16), (5.07, -2.15), (5.61, -2.30)], GREY, 6),
                       line((5.10, -2.19), (5.10, -.85), GREY, 7),
                       line((5.08, -2.15), (4.75, -2.51), GREY, 5))
        stand_guitar = guitar(held=False).scale(.62).rotate(1.39).move_to(pt(5.06, -.22))
        bare_guitar = world.guitar
        bare_guitar.remove(bare_guitar.picking, bare_guitar.fretting)
        self.add(stand, bare_guitar)
        self.play(Transform(bare_guitar, stand_guitar, path_arc=.18),
                  world.left_arm.animate.shift(LEFT * .08 + DOWN * .49),
                  world.right_arm.animate.shift(LEFT * 1.11 + DOWN * .46), run_time=2.78)
        self.at("something you already enjoyed")
        self.play(world.learner.eyes.animate.shift(LEFT * .13 + DOWN * .04), run_time=.38)
        self.play(world.player.animate.shift(LEFT * .62 + UP * .30), run_time=.82)
        self.at("overjustification effect")
        effect = at_point(boxed_label("Overjustification effect", TEXT, size=36, fill_opacity=1), (3.12, 2.76))
        effect.box.set_fill(INK)
        self.play(FadeIn(effect), run_time=.66)
        self.finish()


class S04PredictFeedback(SpokenScene):
    def construct(self):
        world, nice, chord, question = predict_picture()
        world.friend.shift(LEFT * .75 + UP * .25)
        self.add(world)
        review = at_point(boxed_label("128 experiments", TEXT, size=34), (-3.68, 2.99))
        self.play(world.friend.animate.shift(RIGHT * .75 + DOWN * .25), run_time=1.04)
        self.at("128 experiments")
        self.play(FadeIn(review), *strum(world.guitar, seconds=2.12), run_time=2.12)
        self.at("positive comments raised")
        finding = speech("Reported interest rose", (3.63, 2.55))
        self.play(FadeIn(finding, shift=DOWN * .17), run_time=.84)
        self.play(world.guest.eyes.animate.shift(RIGHT * .09 + DOWN * .06), run_time=1.05)
        self.at("interest overall")
        self.play(*strum(world.guitar, seconds=1.72))
        self.at("Picture two things")
        self.play(FadeOut(review), FadeOut(finding), run_time=.54)
        self.play(*strum(world.guitar, seconds=1.69))
        self.at("hearing you practice")
        self.play(world.guest.eyes.animate.shift(LEFT * .09 + UP * .06), run_time=.82)
        self.at("Nice work")
        self.play(FadeIn(nice.box, shift=DOWN * .10), run_time=.27)
        self.play(Write(nice.label), run_time=.41)
        self.at("That chord rang")
        self.play(FadeIn(chord.box, shift=DOWN * .10), run_time=.27)
        self.play(Write(chord.label), run_time=.54)
        self.at("Which reply tells")
        self.play(FadeIn(question), run_time=.48)
        self.at("what worked")
        self.play(world.table[0].animate.set_fill(PREDICT_WOOD), rate_func=linear,
                  run_time=self.narration_s + .39 - self.elapsed())
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*predict_picture(dim=True))
        self.wait(4.5)


class S06FeedbackReveal(SpokenScene):
    def construct(self):
        world, nice, chord, question = predict_picture()
        self.add(world, nice, chord, question)
        self.play(FadeOut(nice, scale=.55), FadeOut(question), run_time=.39)
        self.play(chord.animate.move_to(pt(3.67, 1.89)), run_time=1.37)
        self.at("picks out a skill")
        detail = close_strum(1.82)
        annotation = speech(CHORD_REMARK, (1.72, 3.12))
        self.clear()
        self.add(detail, annotation)
        self.play(*strum(detail, seconds=3.10))
        self.at("Knowing what you're")
        neck, sleeve, hand = fretting_detail()
        self.clear()
        self.add(neck, annotation)
        self.play(hand.animate.shift(LEFT * 1.45 + UP * .26).rotate(.30),
                  sleeve.animate.shift(LEFT * 1.15), run_time=2.22)
        self.at("stay interested")
        self.clear()
        self.add(world, chord)
        self.play(*strum(world.guitar, seconds=1.72))
        self.at("Lasting effort depends")
        self.play(FadeOut(chord, scale=.67), run_time=.57)
        world.book.shift(DOWN * .17)
        self.add(world.book)
        reach = silhouette((-1.34, .40), [
            ((-.78, .25), (-.63, -.24), (-.32, -.71)),
            ((-.07, -1.05), (.14, -1.66), (.43, -2.03)),
            ((.36, -2.16), (.24, -2.21), (.10, -2.17)),
            ((-.18, -1.79), (-.35, -1.30), (-.63, -.96)),
            ((-1.04, -.47), (-1.32, -.17), (-1.34, .40)),
        ], SWEATER)
        hand = finger_hand(.32, -2.18, .14)
        self.play(FadeOut(world.guitar.picking), Create(reach), FadeIn(hand), run_time=1.06)
        self.at("take the next step", lead=.58)
        self.play(world.book.animate.shift(UP * .57), hand.animate.shift(UP * .57),
                  reach.animate.shift(UP * .18), run_time=1.32)
        self.clear()
        table, book, _, _, _ = open_notebook()
        self.add(table, book)
        self.finish()


class S07AchievementAndBelonging(SpokenScene):
    def construct(self):
        world = kitchen(friend=True, fret_x=2.23)
        self.add(world)
        self.play(*strum(world.guitar, count=2, seconds=3.15))
        table, book, _, _, circle = open_notebook()
        self.clear()
        self.add(table, book)
        self.at("Wanting to master")
        self.play(Create(circle), run_time=1.72)
        master = paper_text("Master a skill", (-2.82, -.18), weight=BOLD)
        self.play(Write(master), run_time=1.44)
        self.at("achievement motivation")
        achievement = paper_text("Achievement motivation", (-2.84, -1.54), size=29)
        self.play(FadeIn(achievement), run_time=.60)
        self.at("Wanting warm")
        self.clear()
        self.add(world)
        self.play(FadeIn(club_card(), shift=RIGHT * .82),
                  Rotate(world.book, angle=.24),
                  world.guest.eyes.animate.shift(RIGHT * .09 + DOWN * .09),
                  world.learner.eyes.animate.shift(DOWN * .12), run_time=1.13)
        self.at("lasting bonds")
        self.clear()
        self.add(table, book, circle, master, achievement, club_card((2.81, .80)))
        self.at("is affiliation")
        affiliation = paper_text("Affiliation", (2.82, -.62), weight=BOLD)
        self.play(FadeIn(affiliation), run_time=.60)
        self.at("A music club")
        self.play(FadeOut(achievement), run_time=.34)
        self.finish()


class S08Confidence(SpokenScene):
    def construct(self):
        table, book, _, _, circle = open_notebook()
        club = club_card((2.81, .80))
        self.add(table, book, circle, club)
        first = finger_hand(-4.12, .49, .15).scale(1.17)
        self.play(FadeIn(first, shift=DOWN * .55), run_time=.58)
        self.at("with that group", lead=-.70)
        self.play(FadeOut(club), run_time=.32)
        self.at("Believing you can")
        belief = paper_text("I can practice this", (2.83, -.52), size=38, weight=BOLD)
        self.play(FadeIn(belief), run_time=.45)
        self.at("the steps toward")
        self.play(first.animate.shift(RIGHT * 2.31 + UP * .29), run_time=1.40)
        self.play(FadeOut(first, shift=DOWN * .55), run_time=.40)
        self.at("For this song")
        neck, sleeve, hand = fretting_detail()
        self.clear()
        self.add(neck)
        self.play(hand.animate.shift(UP * .32).rotate(-.24), sleeve.animate.shift(UP * .13), run_time=1.47)
        self.at("practice the chord change")
        self.play(hand.animate.shift(LEFT * 2.15 + DOWN * .08).rotate(.49),
                  sleeve.animate.shift(LEFT * 1.80), run_time=2.10)
        self.at("That belief can help")
        self.clear()
        world = kitchen(friend=True, fret_x=1.67)
        self.add(world)
        self.play(*strum(world.guitar, seconds=1.86))
        self.finish()


class S09IfThen(SpokenScene):
    def construct(self):
        world = kitchen(book=True, friend=True)
        self.add(world)
        self.play(*strum(world.guitar, seconds=2.12))
        self.at("decide when")
        self.clear()
        table, book, sheets, _, circle = open_notebook()
        self.add(table, book, circle)
        self.play(page_turn(sheets, "#F1EEEE"), run_time=1.42)
        self.at("if then plan")
        plan_type = at_point(boxed_label("If-then plan", TEAL, size=39, fill_opacity=1), (2.84, 2.03))
        plan_type.box.set_fill("#243A48")
        self.play(FadeIn(plan_type, shift=DOWN * .10), run_time=.64)
        self.at("a situation to")
        divider = line((.80, 1.38), (4.89, 1.38), "#53767C", 2.6)
        self.play(Create(divider), run_time=1.32)
        self.at("If I sit here")
        plan = notebook_plan()
        self.play(Write(plan[0]), run_time=1.38)
        self.at("then I'll practice")
        self.play(Write(plan[1]), run_time=1.42)
        world = kitchen(book=True, held=False)
        world.player.shift(UP * .60 + LEFT * .27)
        world.seat.shift(LEFT * .32)
        self.clear()
        self.add(world)
        self.play(world.seat.animate.shift(RIGHT * .32), world.daylight.animate.set_fill("#3B4B60"),
                  world.table[0].animate.set_fill("#3D4658"), run_time=.66)
        self.at("Sitting down becomes")
        self.play(world.player.animate.shift(DOWN * .60 + RIGHT * .27), run_time=.86)
        self.clear()
        self.add(table, book, circle, plan_type, divider, *plan)
        connector = Arrow(pt(2.83, .62), pt(2.83, -.62), buff=0, color="#2B727A", stroke_width=6,
                          max_tip_length_to_length_ratio=.24)
        self.play(GrowArrow(connector), run_time=.39)
        self.at("signal to start")
        self.play(FadeOut(connector), run_time=.30)
        self.clear()
        resting = guitar(held=False).scale(.62).rotate(1.39).move_to(pt(5.43, -.14))
        self.add(world, resting)
        hand = finger_hand(1.56, -.40, 1.2)
        sleeve = arm([(.92, -.14), (1.23, -.39), (1.49, -.40)], SWEATER, 15)
        self.add(sleeve, hand)
        self.play(Transform(sleeve, arm([(.92, -.14), (1.64, -.55), (2.42, -.51)], SWEATER, 15)),
                  hand.animate.move_to(pt(2.53, -.51)), run_time=.65)
        self.finish()


class S10PlanEvidence(SpokenScene):
    def construct(self):
        table, book, sheets, _, _ = open_notebook(chords=False)
        plan = notebook_plan()
        self.add(table, book, *plan)
        self.play(FadeOut(plan), run_time=.30)
        self.play(page_turn(sheets, "#F1EEEE"), run_time=1.22)
        goal = paper_text("Setting goals", (-2.86, 1.94), weight=BOLD)
        cue = paper_text("If-then plans", (2.86, 1.94), weight=BOLD)
        left_result = paper_text("Small average gain", (-2.86, .53), size=32)
        right_result = paper_text("Small average gain", (2.86, .53), size=32)
        self.at("small average gains", lead=-.65)
        self.play(Write(left_result), run_time=1.08)
        self.at("setting goals")
        self.play(FadeIn(goal), run_time=.54)
        self.at("making if then")
        self.play(FadeIn(cue), run_time=.45)
        self.play(Write(right_result), run_time=1.26)
        self.at("Results for if then")
        self.clear()
        close_cover = rounded(9.36, 6.64, (.30, 0), "#295764", TEAL, radius=.25)
        close_page = rounded(8.47, 6.06, (.47, .07), "#F1EEEE", radius=.18)
        binding = line((-3.72, -2.93), (-3.72, 3.05), "#77939B", 3.2)
        self.add(table, close_cover, close_page, binding)
        cue.move_to(pt(.51, 2.31))
        right_result.move_to(pt(.51, 1.31))
        self.add(cue, right_result)
        sheets = VGroup()
        for y in (-.52, -.76, -1.00):
            leaf = polygon([(-2.22, y - .45), (2.58, y - .45), (2.58, y), (-2.22, y)], "#CDD9DE")
            curl = polygon([(2.14, y), (2.58, y), (2.58, y - .36)], "#8FA9B2")
            page = VGroup(leaf, curl)
            sheets.add(page)
            self.play(GrowFromEdge(page, DOWN), run_time=.28)
        self.at("varied widely")
        varied = paper_text("Results varied", (.51, -1.98), size=35, color="#2B656C")
        self.play(FadeIn(varied), run_time=.57)
        self.at("estimated effect shrank")
        smaller = paper_text("Smaller after adjustment", (.51, 1.31), size=33)
        self.play(swap(right_result, smaller, run_time=1.09))
        self.at("researchers adjusted")
        self.play(FadeOut(sheets, shift=DOWN * .32), FadeOut(varied), run_time=.73)
        publication = paper_text("Strong results can be\npublished more often", (.51, -1.12),
                                 size=33, color="#355467")
        self.at("strong results get")
        self.play(Write(publication), run_time=1.66)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        world = kitchen(friend=True, held=False, low_light=True)
        world.player.shift(UP * .57 + LEFT * .17)
        self.add(world)
        self.at("pursue mastery")
        table, book, _, _, circle = open_notebook()
        self.clear()
        self.add(table, book, circle)
        master = paper_text("Master a skill", (-2.81, -.44), weight=BOLD)
        self.play(Write(master), run_time=.70)
        self.at("find belonging")
        affiliation = paper_text("Affiliation", (2.82, -.62), weight=BOLD)
        self.play(FadeIn(affiliation), run_time=.71)
        self.at("Across cultures")
        autonomy = paper_text("A sense of choice", (-2.82, .11), size=37, weight=BOLD)
        wellbeing = paper_text("Higher self-rated\nwell-being", (2.82, .11), size=36, weight=BOLD)
        blank_table, blank_book, _, _, _ = open_notebook(chords=False)
        self.clear()
        self.add(blank_table, blank_book)
        self.at("feel they have a choice")
        self.play(Write(autonomy), run_time=1.16)
        self.at("rate their well being")
        self.play(FadeIn(wellbeing, shift=DOWN * .17), run_time=.62)
        self.at("Here you enjoy")
        self.clear()
        self.add(world)
        guitar_at_rest = guitar(held=False).scale(.62).rotate(1.39).move_to(pt(5.59, .08))
        enjoyment = at_point(boxed_label("For enjoyment", TEXT, size=32), (3.72, -2.55))
        self.play(FadeIn(guitar_at_rest, run_time=1.13), FadeIn(enjoyment, run_time=.38),
                  world.learner.eyes.animate(run_time=1.13).shift(RIGHT * .08 + DOWN * .11))
        self.at("Sitting down cues", lead=.48)
        self.play(FadeOut(enjoyment, run_time=.27),
                  world.player.animate(run_time=.63).shift(DOWN * .57 + RIGHT * .17))
        plan = notebook_plan()
        self.clear()
        self.add(table, book, circle, *plan)
        self.at("Believing you can practice")
        self.clear()
        self.add(world, guitar_at_rest)
        belief = at_point(boxed_label("I can practice this", TEXT, size=32), (3.72, -2.55))
        self.play(Transform(guitar_at_rest, guitar(held=False), run_time=1.26),
                  FadeIn(belief, run_time=.38))
        self.at("chord change helps")
        self.clear()
        closing = close_strum()
        self.add(closing, closed_notebook().shift(LEFT * 2.04), belief)
        self.play(*strum(closing, count=2, seconds=1.77))
        self.finish()


class S12End(EndCard):
    LINE = "Interest gives you a reason, and doable plans help you act."
