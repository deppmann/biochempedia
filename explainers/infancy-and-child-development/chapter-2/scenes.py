"""Safe Harbor, Wide World.

Color map: ink navy playroom, cream mat, BLUE child, TEAL caregiver,
GOLD rattle, GREY visitor, lavender researcher, and white observer records. House palette and fonts
match the chapter pair. The room, people, and clipboard are drawn schematically.
"""

from bp_parts import *

WALL = '#151E30'
FLOOR = '#27364E'
TRIM = '#405571'
OPENING = '#0B101D'
DOOR = '#344560'
MAT = '#E4D7B9'
MAT_EDGE = '#AA9C82'
PAPER = '#EEF0F6'
INK = '#192438'
SLATE = '#293951'
QUESTION = 'What happens\nat reunion?'
US_INFANTS = 1230
ALL_INFANTS = 1990
US_SAMPLES = 18
ALL_SAMPLES = 32
RESEARCHER = '#A888C5'


def point(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, at, fill, edge=None, radius=0.18):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        fill_color=fill, fill_opacity=1, stroke_color=edge or fill,
        stroke_width=2 if edge else 0,
    ).move_to(at)


def limb(a, b, color, width):
    line = Line(point(*a), point(*b), color=color, stroke_width=width)
    line.set_cap_style(CapStyleType.ROUND)
    return line


def mat_picture():
    rim = Ellipse(width=8.9, height=2.45, color=MAT_EDGE, fill_opacity=1, stroke_width=0)
    surface = Ellipse(width=8.5, height=2.12, color=MAT, fill_opacity=1, stroke_width=0).shift(UP * 0.09)
    seam = Ellipse(width=7.86, height=1.72, stroke_color='#C7B898', stroke_width=1.5).shift(UP * 0.10)
    return VGroup(rim, surface, seam).move_to(point(-0.35, -2.24))


def chair_picture():
    left_leg = limb((-5.38, -1.42), (-5.52, -2.34), TRIM, 10)
    right_leg = limb((-4.18, -1.42), (-4.04, -2.34), TRIM, 10)
    back = panel(0.65, 2.08, point(-5.42, -0.65), SLATE, TRIM)
    seat = panel(1.81, 0.36, point(-4.84, -1.38), SLATE, TRIM, radius=0.13)
    return VGroup(left_leg, right_leg, back, seat)


def door_leaf(opened):
    width = 0.42 if opened else 2.40
    right = 5.62
    center = right - width / 2
    leaf = panel(width, 4.51, point(center, 0.36), DOOR, TRIM, radius=0.08)
    inset = panel(width * 0.65, 3.66, point(center, 0.55), '#2A3A54', radius=0.07)
    knob = Dot(point(right - width * 0.84, 0.19), radius=0.062, color=MAT_EDGE)
    return VGroup(leaf, inset, knob)


def playroom(opened=True):
    wall = panel(13.25, 6.90, point(0, -0.02), WALL, radius=0.25)
    floor = Polygon(
        point(-6.61, -1.62), point(6.61, -1.62), point(6.61, -3.44), point(-6.61, -3.44),
        fill_color=FLOOR, fill_opacity=1, stroke_width=0,
    )
    baseboard = limb((-6.55, -1.63), (6.55, -1.63), TRIM, 3)
    casing = panel(2.87, 4.90, point(4.41, 0.41), TRIM, radius=0.12)
    doorway = panel(2.46, 4.55, point(4.41, 0.36), OPENING, radius=0.07)
    sill = panel(2.85, 0.16, point(4.41, -1.97), SLATE, radius=0.06)
    leaf = door_leaf(opened)
    room = VGroup(wall, floor, baseboard, mat_picture(), chair_picture(), casing, doorway, sill, leaf)
    return room, leaf


def rattle(x=0.48, y=-2.52, angle=-0.32):
    handle = limb((-0.40, 0), (0.20, 0), GOLD, 10)
    ball = Circle(radius=0.23, stroke_color='#F0CB6F', stroke_width=2.5, fill_color=GOLD, fill_opacity=1)
    ball.shift(RIGHT * 0.24)
    seam = Arc(radius=0.13, start_angle=-0.72, angle=1.38, color='#F4D182', stroke_width=2.5)
    seam.shift(RIGHT * 0.24)
    end = Dot(LEFT * 0.37, radius=0.085, color=GOLD)
    return VGroup(handle, ball, seam, end).rotate(angle).move_to(point(x, y))


# Joint locations are relative to the feet; the same coordinates rebuild a pose across cuts.
POSES = {
    'stand': ((0.00, 2.70), (0.00, 1.08), (-0.30, 0.08), (0.32, 0.08), (0.40, 1.31), (-0.39, 1.29)),
    'step': ((0.17, 2.66), (0.05, 1.10), (-0.48, 0.06), (0.55, 0.12), (0.55, 1.39), (-0.48, 1.37)),
    'sit': ((0.05, 2.12), (-0.14, 0.95), (0.55, 0.08), (0.83, 0.08), (0.61, 1.00), (0.30, 1.10)),
    'play': ((0.30, 2.07), (-0.16, 0.78), (0.49, 0.08), (0.80, 0.17), (0.76, 0.91), (0.54, 0.96)),
    'listen': ((0.23, 2.24), (-0.12, 0.82), (0.49, 0.08), (0.80, 0.17), (0.60, 0.87), (0.37, 0.98)),
    'offer': ((0.36, 2.03), (-0.11, 0.91), (0.58, 0.08), (0.86, 0.11), (1.08, 1.22), (0.88, 0.88)),
    'hold': ((0.34, 2.17), (-0.12, 0.89), (0.49, 0.08), (0.84, 0.10), (0.81, 1.30), (0.63, 0.95)),
    'turn_away': ((0.44, 2.11), (-0.06, 0.84), (0.44, 0.08), (0.87, 0.10), (0.75, 0.99), (0.48, 1.03)),
    'reunion_offer': ((0.24, 2.14), (-0.16, 0.91), (0.58, 0.08), (0.86, 0.11), (0.69, 1.29), (0.64, 1.55)),
    'reunion_recoil': ((0.07, 2.17), (-0.16, 0.91), (0.58, 0.08), (0.86, 0.11), (0.42, 1.40), (0.40, 1.63)),
    'cling': ((0.48, 2.54), (-0.04, 1.04), (-0.29, 0.08), (0.32, 0.08), (0.66, 2.08), (1.45, 1.47)),
    'push': ((0.07, 2.49), (-0.04, 1.04), (-0.29, 0.08), (0.32, 0.08), (1.10, 2.22), (1.45, 1.47)),
    'nod': ((0.36, 2.02), (-0.12, 0.82), (0.49, 0.08), (0.80, 0.17), (0.61, 0.90), (0.40, 0.97)),
}

REUNION_ELBOWS = {
    'reunion_offer': ((0.44, 1.13), (0.40, 1.35)),
    'reunion_recoil': ((0.26, 1.08), (0.20, 1.32)),
    'cling': ((0.42, 1.72), (0.93, 1.12)),
    'push': ((0.63, 1.84), (0.93, 1.12)),
}


def person(color, x, y, pose, facing, scale):
    head_at, hip, foot_a, foot_b, hand_a, hand_b = POSES[pose]
    hx, hy = head_at
    shoulder = (hx * 0.72, hy - 0.56)
    shade = interpolate_color(ManimColor(color), ManimColor(INK), 0.37)
    skin = interpolate_color(ManimColor(color), ManimColor(PAPER), 0.60)
    hair = interpolate_color(ManimColor(color), ManimColor(INK), 0.62)
    def joint(coord):
        return point(coord[0] * facing, coord[1])

    def segment(a, b, ink, width):
        return limb(joint(a)[:2], joint(b)[:2], ink, width)

    def arm(start, end, elbow, ink, width):
        if elbow is None:
            return segment(start, end, ink, width)
        line = VMobject(color=ink, stroke_width=width).set_points_as_corners(
            [joint(start), joint(elbow), joint(end)]
        )
        line.set_cap_style(CapStyleType.ROUND)
        return line

    elbow_a, elbow_b = REUNION_ELBOWS.get(pose, (None, None))
    far_leg = segment(hip, foot_b, shade, 15)
    near_leg = segment(hip, foot_a, shade, 18)
    knee = Dot(joint(hip), radius=0.23, color=shade)
    far_arm = arm((shoulder[0] - 0.11, shoulder[1] - 0.06), hand_b, elbow_b, shade, 12)
    torso = segment(hip, shoulder, color, 31)
    collar = Dot(joint(shoulder), radius=0.255, color=color)
    cuff = (hand_a[0] * 0.84 + shoulder[0] * 0.16, hand_a[1] * 0.84 + shoulder[1] * 0.16)
    near_arm = arm((shoulder[0] + 0.03, shoulder[1] - 0.06), cuff, elbow_a, color, 13)
    hand = Dot(joint(hand_a), radius=0.13 if elbow_a else 0.105, color=skin)
    far_hand = Dot(joint(hand_b), radius=0.12, color=skin, fill_opacity=float(elbow_b is not None))
    head = Circle(radius=0.43, color=skin, stroke_width=0, fill_opacity=1).move_to(joint(head_at))
    hairline = Arc(radius=0.425, start_angle=0.76, angle=2.62, color=hair, stroke_width=13)
    hairline.shift(joint((hx - 0.035, hy + 0.027)))
    ear = Dot(joint((hx - 0.35, hy - 0.04)), radius=0.095, color=skin)
    eye_y = hy - (0.055 if pose in ('play', 'nod') else 0.0)
    eye = Dot(joint((hx + 0.22, eye_y)), radius=0.044, color=INK)
    nose = Dot(joint((hx + 0.399, eye_y - 0.115)), radius=0.07, color=skin)
    body = VGroup(far_leg, near_leg, knee, far_arm, torso, collar, near_arm, hand, head, hairline, ear, nose, eye, far_hand)
    return body.scale(scale, about_point=ORIGIN).shift(point(x, y))


def caregiver(x, pose='stand', facing=-1, y=-2.29):
    return person(TEAL, x, y, pose, facing, 1.25)


def child(x, pose='listen', facing=1, y=-2.56):
    return person(BLUE, x, y, pose, facing, 0.91)


def observer(x, pose='offer', y=-2.43):
    return person(RESEARCHER, x, y, pose, -1, 1.18)


def clipboard(at, width=4.75, height=4.67, opened=True, stack=False):
    """Same clipboard geometry at its room and close-up sizes."""
    back = panel(width, height, at, SLATE, '#8396B3')
    paper = panel(width - 0.41, height - 0.51, at + DOWN * 0.025, PAPER, radius=0.11)
    clasp = panel(min(1.45, width * 0.29), 0.29, at + UP * (height / 2 - 0.14), '#A7B7CD', INK, radius=0.085)
    if not opened:
        paper.set_fill(INK)
    if stack:
        return VGroup(back.copy().shift(DOWN * 0.17 + RIGHT * 0.22), back, paper, clasp)
    return VGroup(back, paper, clasp)


ROOM_RECORD = point(-3.47, 0.10)
CLOSE_RECORD = point(0, -0.14)


def room_record(opened=True):
    return clipboard(ROOM_RECORD, opened=opened)


def close_record(stack=True):
    return clipboard(CLOSE_RECORD, width=10.95, height=5.86, stack=stack)


def observation_rows():
    return Ledger(
        [('Play', ' ', INK), ('Separation', ' ', INK), ('Reunion', ' ', INK)],
        top_left=(-5.22, 1.13), row_h=0.93, key_w=2.75, width=3.65, size=32,
    )


def check_mark(row):
    x, y = -2.04, 1.13 - row * 0.93
    # White ink on its own navy record stamp.
    seal = Circle(radius=0.22, color=INK, stroke_width=0, fill_opacity=1).move_to(point(x, y))
    mark = VMobject(color=PAPER, stroke_width=3.5).set_points_as_corners([
        point(x - 0.10, y - 0.01), point(x - 0.025, y - 0.085), point(x + 0.115, y + 0.085),
    ])
    return VGroup(seal, mark)


def question():
    at = point(4.41, 2.69)
    lines = VGroup(*(T(line, 32, PAPER) for line in QUESTION.splitlines()))
    lines.arrange(DOWN, buff=0.12).move_to(at)
    sign = panel(lines.width + 0.48, lines.height + 0.26, at, SLATE, radius=0.12)
    return VGroup(sign, lines)


def unanswered_reunion():
    room, _ = playroom()
    return VGroup(room, rattle(0.48), caregiver(3.61), room_record(False), question())


class S00ReturnQuestion(SpokenScene):
    def construct(self):
        room, door = playroom(False)
        infant = child(0.38, 'play', 1)
        toy = rattle(1.22)
        self.add(room, infant, toy)
        self.at('watch the moment')
        self.play(Transform(door, door_leaf(True)), run_time=0.66)
        adult = caregiver(4.37, 'step', y=-1.89)
        self.play(FadeIn(adult, shift=LEFT * 0.30), Transform(infant, child(0.38, 'listen')), run_time=1.05)
        self.play(Transform(adult, caregiver(3.31, 'step')), run_time=1.19)
        self.at('Researchers use', lead=0)
        record = room_record()
        self.play(FadeIn(record, shift=RIGHT * 0.65), run_time=0.64)
        self.at('what children do')
        seen = check_mark(1)
        seen.move_to(point(-3.50, 0.40))
        self.play(FadeIn(seen[0]), Create(seen[1]), run_time=0.85)
        self.at('Attachment is the', lead=-0.48)
        tab = place_label(T('Attachment', 37, INK, weight=BOLD), seen, dirs=(DOWN,), buff=0.50)
        self.play(FadeIn(tab), run_time=0.58)
        self.at('lasting emotional bond', lead=-0.02)
        self.play(Transform(adult, caregiver(2.17, 'stand')), run_time=1.92)
        self.at('A reunion gives')
        self.play(Transform(adult, caregiver(2.17, 'offer')), Transform(infant, child(0.38, 'listen')), run_time=1.22)
        self.at('chance to observe')
        self.play(FadeOut(tab), FadeOut(seen), run_time=0.24)
        self.play(FadeOut(record, shift=LEFT * 0.54), run_time=0.74)
        self.finish()


class S01Title(TitleCard):
    LESSON = 'Infancy and Childhood Development'
    TITLE = 'Safe Harbor, Wide World'

    def construct(self):
        room, _ = playroom()
        infant = child(0.38, 'listen')
        adult = caregiver(2.17, 'offer')
        toy = rattle(1.22)
        title = T(self.TITLE, 56, PAPER, font=TITLE_FONT).move_to(point(-1.67, 2.54))
        rule = limb((-2.78, 1.91), (-0.55, 1.91), GOLD, 3.5)
        self.add(room, infant, toy, adult)
        self.play(FadeIn(title), GrowFromCenter(rule), run_time=0.20)
        self.play(
            Transform(adult, caregiver(-3.47, 'step')),
            Transform(infant, child(0.38, 'play')),
            Transform(toy, rattle(0.98, -1.73, -0.84)), run_time=1.40,
        )
        self.play(FadeOut(title), FadeOut(rule), run_time=0.33)
        self.wait(1 / 15)


class S02SecureBase(SpokenScene):
    def construct(self):
        room, _ = playroom()
        infant = child(0.38, 'play')
        adult = caregiver(-3.47, 'step')
        toy = rattle(0.98, -1.73, -0.84)
        self.add(room, infant, toy, adult)
        self.at('That bond')
        self.play(Transform(adult, caregiver(-4.62, 'sit', 1)), run_time=1.58)
        self.at('trusted person to explore', lead=0.38)
        self.play(Transform(toy, rattle(1.67)), Transform(infant, child(1.21, 'step')), run_time=1.53)
        self.at('and return to', lead=0.38)
        self.play(Transform(infant, child(-1.38, 'step', -1)), run_time=1.34)
        self.play(Transform(infant, child(-2.67, 'listen', -1)), Transform(adult, caregiver(-4.62, 'offer', 1)), run_time=1.24)
        self.at('a secure base')
        label = boxed_label('Secure base', TEAL, 34, pad=0.24, fill_opacity=0.1).move_to(point(-4.43, 1.67))
        self.play(FadeIn(label, shift=UP * 0.18), run_time=0.67)
        self.at('Responding sensitively')
        self.play(Transform(adult, caregiver(-4.35, 'hold', 1)), Transform(infant, child(-2.98, 'hold', -1)), run_time=1.60)
        self.at('child needs comfort')
        self.play(Transform(adult, caregiver(-4.62, 'hold', 1)), Transform(infant, child(-2.72, 'listen', -1)), run_time=1.55)
        self.at('can support that bond')
        record = room_record()
        self.play(FadeOut(label), run_time=0.34)
        self.play(FadeIn(record, shift=RIGHT * 0.42), run_time=0.90)
        self.finish()


class S03StrangeSituation(SpokenScene):
    def construct(self):
        room, _ = playroom()
        infant = child(-2.72, 'listen', -1)
        adult = caregiver(-4.62, 'hold', 1)
        toy = rattle(1.67)
        record = room_record()
        self.add(room, infant, toy, adult, record)
        self.at('Mary Ainsworth')
        self.play(FadeOut(record, shift=LEFT * 0.42), Transform(adult, caregiver(-4.62, 'sit', 1)), run_time=1.25)
        self.at('trips away and back')
        self.play(Transform(infant, child(-2.53, 'play')), Transform(toy, rattle(-1.89, -1.74, -0.73)), run_time=1.72)
        self.at('called the strange')
        heading = T('Strange Situation', 40, PAPER, weight=BOLD).move_to(point(-2.06, 2.68))
        self.play(FadeIn(heading, shift=UP * 0.10), run_time=0.72)
        self.at('An unfamiliar adult')
        stranger = person(GREY, 4.33, -1.89, 'step', -1, 1.18)
        self.play(FadeOut(heading), FadeIn(stranger, shift=LEFT * 0.30), run_time=0.78)
        self.play(Transform(stranger, person(GREY, 1.65, -2.25, 'stand', -1, 1.18)), run_time=1.13)
        self.at('while the child plays')
        self.play(Rotate(toy, 0.49, about_point=toy.get_center()), Transform(infant, child(-2.52, 'listen')), run_time=1.01)
        self.at('The caregiver briefly')
        self.play(
            Transform(adult, caregiver(4.48, 'step', 1, y=-1.92)),
            FadeOut(stranger, shift=DOWN * 0.18), run_time=1.17,
        )
        self.play(FadeOut(adult, shift=RIGHT * 0.18), run_time=0.30)
        self.at('and returns')
        record = room_record()
        self.play(FadeIn(record, shift=RIGHT * 0.26), run_time=0.54)
        self.remove(infant, toy)
        toy = rattle(0.48)
        self.add(toy)
        adult = caregiver(4.42, 'step', y=-1.96)
        self.play(FadeIn(adult, shift=LEFT * 0.29), run_time=0.85)
        self.at('Observers record')
        rows = observation_rows()
        self.play(LaggedStart(*(rows.reveal(i) for i in range(3)), lag_ratio=0.37), run_time=1.72)
        self.finish()


class S04PredictReunion(SpokenScene):
    def construct(self):
        room, _ = playroom()
        adult = caregiver(2.11, 'stand')
        infant = child(0.28, 'play')
        toy = rattle(0.95, -1.73, -0.45)
        record = room_record()
        rows = observation_rows()
        self.add(room, infant, toy, adult, record, *rows.rows)
        self.at('observer writes down')
        self.play(Transform(infant, child(0.28, 'listen')), Rotate(toy, -0.54, about_point=toy.get_center()), run_time=0.93)
        self.at('the child plays')
        play_mark = check_mark(0)
        self.play(FadeIn(play_mark[0]), Create(play_mark[1]), run_time=0.62)
        self.at('what happens when')
        self.play(Transform(adult, caregiver(4.42, 'step', 1, y=-1.90)), run_time=0.91)
        self.at('caregiver leaves')
        separation_mark = check_mark(1)
        self.play(FadeOut(adult, shift=RIGHT * 0.20), Transform(toy, rattle(0.48)),
                  FadeIn(separation_mark[0]), Create(separation_mark[1]), run_time=0.73)
        self.at('Just as the caregiver')
        self.play(Transform(infant, child(-2.50, 'step', -1)), run_time=0.81)
        self.remove(infant)
        adult = caregiver(4.89, 'step', y=-2.02)
        self.at('comes back')
        self.play(FadeIn(adult, shift=LEFT * 0.36), run_time=0.94)
        self.at('observer closes')
        cover = room_record(False).shift(RIGHT * 0.50).rotate(0.14)
        self.play(FadeOut(VGroup(*rows.rows, play_mark, separation_mark)), run_time=0.38)
        self.play(Transform(record, cover), run_time=0.64)
        self.at('Could those notes', lead=-0.12)
        sign, prompt = question()
        self.play(FadeIn(sign), Transform(record, room_record(False)), run_time=0.30)
        self.play(FadeIn(prompt), run_time=0.32)
        self.at('at the reunion', lead=-0.10)
        self.play(Transform(adult, caregiver(3.61)), run_time=1.62, rate_func=linear)
        self.finish()


class S05Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(unanswered_reunion())
        self.wait(4.5)


class S06ReadTheReunion(SpokenScene):
    def construct(self):
        scene = unanswered_reunion()
        room, toy, adult, record, prompt = scene
        sign, lines = prompt
        self.add(room, toy, adult, record, sign, lines)
        self.at('You need to watch')
        self.play(FadeOut(lines), Transform(record, room_record()), run_time=0.28)
        self.play(FadeOut(sign), run_time=0.24)
        rows = observation_rows()
        checks = VGroup(check_mark(0), check_mark(1))
        infant = child(0.58, 'listen')
        self.at('watch the reunion')
        self.play(FadeIn(infant), FadeIn(VGroup(*rows.rows, checks)),
                  Transform(adult, caregiver(3.45, 'step')), run_time=1.42)
        self.at('One child might', lead=-0.12)
        pivot = child(0.58, 'listen').stretch(0.42, 0, about_point=point(0.58, -2.56))
        self.play(Transform(infant, pivot), Transform(adult, caregiver(3.07, 'offer')), run_time=0.36)
        self.play(Transform(infant, child(0.45, 'turn_away', -1)), run_time=0.56)
        self.at('Another might', lead=0.39)
        self.play(FadeOut(infant), Transform(adult, caregiver(3.07, 'sit')), run_time=0.18)
        infant = child(1.38, 'stand')
        self.play(FadeIn(infant), Transform(adult, caregiver(3.07, 'reunion_offer')), run_time=0.36)
        self.at('might cling', lead=0)
        self.play(Transform(infant, child(1.63, 'cling')), run_time=0.56)
        self.at('pushing away comfort', lead=0.08)
        self.play(Transform(infant, child(1.63, 'push')),
                  Transform(adult, caregiver(3.15, 'reunion_recoil')), run_time=0.56)
        self.at('What an attachment study')
        self.play(Transform(adult, caregiver(2.90, 'sit')), Transform(infant, child(1.21, 'listen')), run_time=1.10)
        self.at('the behavior it records')
        reunion = check_mark(2)
        self.play(FadeIn(reunion[0]), Create(reunion[1]), run_time=1.02)
        self.at('the setting where')
        self.play(
            FadeOut(VGroup(*rows.rows, checks, reunion)),
            run_time=0.38,
        )
        self.play(record.animate.shift(LEFT * 0.50).scale(0.74), run_time=0.83)
        self.finish()


def category_tabs():
    tabs = [boxed_label(name, PAPER, 34, box=(2.86, 0.72), min_size=28, fill_opacity=0.08)
            for name in ('Secure', 'Avoidant', 'Resistant')]
    for tab, x in zip(tabs, (-3.22, 0, 3.22)):
        tab.move_to(point(x, 1.52))
        tab.box.set_fill(SLATE, opacity=1)
    return tabs


US_DOT_COLOR = '#25777C'


def pooled_clipboard(us_highlighted=False):
    def sample_dots(count, left, color):
        return VGroup(*(Dot(point(left + i % 3 * 0.62, 1.12 - i // 3 * 0.36),
                            radius=0.13, color=color) for i in range(count)))

    us_dots = sample_dots(US_SAMPLES, -4.25, US_DOT_COLOR if us_highlighted else SLATE)
    other_dots = sample_dots(ALL_SAMPLES - US_SAMPLES, -1.72, SLATE)
    dots = VGroup(us_dots, other_dots).set_z_index(1)
    brace = BraceBetweenPoints(point(-4.49, -1.08), point(-0.24, -1.08), direction=DOWN, color=INK)
    samples = T(f'{ALL_SAMPLES} samples', 39, INK, weight=BOLD).next_to(brace, DOWN, buff=0.19)
    countries = boxed_label('8 countries', INK, 39, min_size=28, pad=0.32, fill_opacity=0.04)
    countries.move_to(point(2.80, 0.20))
    us_block = panel(2.02, 2.46, us_dots.get_center(), '#C9E8ED', radius=0.14)
    us = boxed_label('U.S.', PAPER, 34, box=(1.48, 0.66), min_size=28)
    us.box.set_fill(US_DOT_COLOR, opacity=1).set_stroke(US_DOT_COLOR)
    us.next_to(us_block, UP, buff=0.12)
    return close_record(), dots, VGroup(brace, samples), countries, us_block, us


class S07PoolingSamples(SpokenScene):
    def construct(self):
        room, _ = playroom()
        adult = caregiver(2.90, 'sit')
        infant = child(1.21, 'listen')
        toy = rattle(0.48)
        board = room_record().shift(LEFT * 0.50).scale(0.74)
        self.add(room, toy, adult, infant, board)
        self.at("Ainsworth's team")
        large = close_record(False)
        marks = VGroup(*(check_mark(i).move_to(point(x, 0.48))
                         for i, x in enumerate((-1.04, 0, 1.04))))
        self.play(ReplacementTransform(board, large), run_time=1.03)
        self.remove(toy, adult, infant)
        self.play(FadeIn(marks), run_time=0.38)
        self.at('three patterns')
        tabs = category_tabs()
        self.play(*(GrowFromEdge(tab.box, DOWN) for tab in tabs), run_time=1.05)
        self.at('them secure')
        self.play(FadeIn(tabs[0].label), run_time=0.43)
        self.at('avoidant')
        self.play(FadeIn(tabs[1].label), run_time=0.43)
        self.at('and resistant')
        self.play(FadeIn(tabs[2].label), run_time=0.43)
        self.at('Her infants were')
        original = boxed_label('Middle-class U.S. infants', INK, 39, min_size=28, pad=0.32, fill_opacity=0.06)
        original.move_to(point(0, -0.58))
        self.play(FadeIn(original, shift=UP * 0.32), run_time=1.10)
        self.at('Would other samples')
        self.play(FadeOut(original, shift=LEFT * 0.35), run_time=0.68)
        self.at('Researchers combined')
        stacked, dots, bracket, countries, us_block, us = pooled_clipboard()
        self.add(stacked[0])
        self.bring_to_back(stacked[0])
        self.bring_to_back(room)
        stacked[0].shift(LEFT * 0.20 + UP * 0.10)
        dividers = VGroup(*(part for tab in tabs for part in tab))
        self.play(stacked[0].animate.shift(RIGHT * 0.20 + DOWN * 0.10),
                  FadeOut(VGroup(dividers, marks), shift=DOWN * 0.33), run_time=0.72)
        self.at('32 samples')
        self.play(LaggedStart(*(FadeIn(dot) for dot in (*dots[0], *dots[1])), lag_ratio=0.04),
                  GrowFromCenter(bracket[0]), FadeIn(bracket[1]), run_time=0.66)
        self.add(dots)
        self.at('from eight countries', lead=0.39)
        self.play(FadeIn(countries), run_time=0.37)
        self.at('the infants were', lead=0.12)
        self.play(FadeIn(us_block), dots[0].animate.set_color(US_DOT_COLOR), FadeIn(us), run_time=0.78)
        self.finish()


def fraction_labels():
    numerator = T('U.S. infants', 47, INK, weight=BOLD).move_to(point(-2.63, 0.83))
    denominator = T('All infants', 47, INK, weight=BOLD).move_to(point(-2.63, -0.98))
    rule = limb((-4.59, -0.08), (-0.66, -0.08), INK, 4)
    multiplier = M('× 100', 49, INK).move_to(point(0.64, -0.08))
    return numerator, denominator, rule, multiplier


def numeric_fraction():
    _, _, rule, multiplier = fraction_labels()
    numerator = M(f'{US_INFANTS:,}', 56, INK).move_to(point(-2.63, 0.83))
    denominator = M(f'{ALL_INFANTS:,}', 56, INK).move_to(point(-2.63, -0.98))
    result = boxed_label(f'≈ {US_INFANTS / ALL_INFANTS:.0%}', PAPER, 55, pad=0.24, min_size=28)
    result.box.set_fill(SLATE, opacity=1)
    result.move_to(point(3.45, -0.08))
    return VGroup(numerator, denominator, rule, multiplier, result)


class S08SampleShare(SpokenScene):
    def construct(self):
        room, _ = playroom()
        record, dots, bracket, countries, us_block, us = pooled_clipboard(us_highlighted=True)
        self.add(room, record, dots, bracket, countries, us_block, us)
        self.at('United States share')
        self.play(FadeOut(VGroup(dots, bracket, countries, us_block)), run_time=0.72)
        numerator, denominator, rule, multiplier = fraction_labels()
        self.at('divide its infant count')
        self.play(FadeOut(us, shift=DOWN * 0.12), FadeIn(numerator, shift=DOWN * 0.13), run_time=0.76)
        self.at('by the total')
        self.play(GrowFromCenter(rule), FadeIn(denominator, shift=UP * 0.16), run_time=0.75)
        self.at('multiply by 100')
        self.play(FadeIn(multiplier, shift=LEFT * 0.16), run_time=0.75)
        new_num, new_den, _, _, result = numeric_fraction()
        self.at('Divide 1 230')
        self.play(swap(numerator, new_num, 1.02))
        self.at('by 1 990')
        self.play(swap(denominator, new_den, 0.96))
        self.at('Multiply by 100 to get')
        highlighted = multiplier.copy().set_color(PAPER)
        backing = panel(2.26, 0.89, multiplier.get_center(), SLATE)
        self.play(swap(multiplier, VGroup(backing, highlighted), 1.09))
        self.at('about 62')
        self.play(FadeIn(result, shift=LEFT * 0.20), swap(VGroup(backing, highlighted), multiplier, 0.84), run_time=1.12)
        self.finish()


def folder(width, x, title):
    body = panel(width, 3.00, point(x, -0.44), SLATE)
    tab = panel(width - 0.35, 1.00, point(x, 1.46), SLATE, radius=0.12)
    label = T(title, 29, PAPER, weight=BOLD, line_spacing=0.49).move_to(tab)
    return VGroup(body, tab, label)


BAR_COLORS = ('#324E72', '#57728F', '#879BB4')


def sample_sheet(x, shape):
    """Unscaled schematic bars. Heights encode only the relative shapes of the examples."""
    sheet = panel(1.64, 1.94, point(x, -0.33), PAPER, radius=0.12)
    bars = VGroup()
    for i, (height, color) in enumerate(zip(shape, BAR_COLORS)):
        bars.add(panel(0.30, height, point(x + (i - 1) * 0.43, -1.06 + height / 2), color, radius=0.055))
    return VGroup(sheet, bars)


class S09WithinCountries(SpokenScene):
    def construct(self):
        room, _ = playroom()
        board = close_record()
        fraction = numeric_fraction()
        self.add(room, board, fraction)
        self.at('the broad patterns')
        self.play(FadeOut(fraction, shift=DOWN * 0.38), run_time=0.47)
        tabs = category_tabs()
        self.play(LaggedStart(*(FadeIn(tab, shift=UP * 0.27) for tab in tabs), lag_ratio=0.22), run_time=1.11)
        self.at('how common each pattern')
        example = VGroup(*(panel(0.64, h, point(x, -1.48 + h / 2), color, radius=0.07)
                           for x, h, color in zip((-3.22, 0, 3.22), (1.74, 0.84, 0.49), BAR_COLORS)))
        schematic = scope_tag(size=29, color=INK).move_to(point(3.49, -2.35))
        self.play(LaggedStart(*(GrowFromEdge(bar, DOWN) for bar in example), lag_ratio=0.24),
                  FadeIn(schematic), run_time=1.30)
        home = folder(4.76, -2.28, 'Same country')
        away = folder(3.36, 2.72, 'Different\ncontinent')
        first = sample_sheet(-3.43, (1.14, 0.55, 0.32))
        second = sample_sheet(-1.14, (0.47, 0.51, 1.18))
        third = sample_sheet(2.72, (1.11, 0.51, 0.39))
        self.at('same country', lead=0.20)
        self.play(FadeOut(VGroup(*tabs, example), shift=UP * 0.11), run_time=0.26)
        self.play(FadeIn(home, shift=UP * 0.27), run_time=0.71)
        self.play(LaggedStart(FadeIn(first, shift=UP * 0.36), FadeIn(second, shift=UP * 0.36), lag_ratio=0.42), run_time=1.49)
        self.at('samples from different')
        self.play(FadeIn(away, shift=LEFT * 0.39), run_time=0.78)
        self.play(FadeIn(third, shift=UP * 0.39), run_time=0.95)
        # The stationary front of the folder hides the bottom of each sheet as it slides in.
        front = panel(4.64, 0.55, point(-2.28, -1.63), SLATE, radius=0.06)
        self.add(front)
        self.at('A country average')
        self.play(first.animate.shift(DOWN * 0.58), second.animate.shift(DOWN * 0.58), run_time=0.90)
        self.at('differences among the groups')
        self.play(first.animate.shift(UP * 0.43), second.animate.shift(UP * 0.43), run_time=1.00)
        self.at('actually observed', lead=-0.10)
        self.play(FadeOut(VGroup(home, away, first, second, third, schematic, front), shift=DOWN * 0.12), run_time=1.37)
        self.finish()


def task_picture(at):
    miniature = mat_picture().scale(0.33).move_to(at + DOWN * 0.16)
    toy = rattle().scale(1.22).move_to(at + UP * 0.08)
    return VGroup(miniature, toy)


def privacy_lock(at):
    shackle = Arc(radius=0.25, start_angle=0, angle=PI, arc_center=at + UP * 0.16,
                  color=PAPER, stroke_width=6)
    body = panel(0.80, 0.58, at + DOWN * 0.14, PAPER, radius=0.11)
    keyhole = Dot(at + DOWN * 0.13, radius=0.065, color=INK)
    return VGroup(shackle, body, keyhole)


class S10ObservingChildren(SpokenScene):
    def construct(self):
        room, _ = playroom()
        parent = caregiver(-4.88, 'sit', 1, y=-2.30)
        parent_label = T('Parent', 34, PAPER, weight=BOLD).move_to(point(-4.85, 1.40))
        infant = child(-2.02, 'listen')
        toy = rattle(-0.62)
        researcher = observer(3.83)
        board = close_record()
        self.add(room, board)
        self.at('When researchers plan')
        sheet_at = point(0.66, -0.25)
        small = clipboard(sheet_at, width=3.33, height=3.55)
        task = task_picture(sheet_at)
        self.play(ReplacementTransform(board, small), FadeIn(parent), FadeIn(infant), FadeIn(toy), run_time=1.14)
        self.play(FadeIn(task), FadeIn(parent_label), FadeIn(researcher, shift=LEFT * 0.48), run_time=0.75)
        self.at('for permission')
        permission = check_mark(0).scale(1.25).move_to(point(-3.67, 1.40))
        self.play(Transform(parent, caregiver(-4.88, 'nod', 1, y=-2.30)),
                  FadeIn(permission[0]), Create(permission[1]), run_time=0.48)
        self.play(Transform(parent, caregiver(-4.88, 'sit', 1, y=-2.30)), run_time=0.36)
        self.at('child for agreement')
        agreement = check_mark(0).scale(1.25).move_to(point(-1.65, 0.47))
        self.play(Transform(infant, child(-2.02, 'nod')),
                  FadeIn(agreement[0]), Create(agreement[1]), run_time=0.48)
        self.play(Transform(infant, child(-2.02, 'listen')), run_time=0.36)
        self.at('explain the task')
        self.play(VGroup(small, task).animate.shift(LEFT * 0.24 + DOWN * 0.26),
                  FadeOut(VGroup(permission, agreement)), run_time=1.20)
        self.at('the child can understand')
        self.play(Transform(infant, child(-2.02, 'hold')), run_time=0.80)
        self.at('let the child stop', lead=0.03)
        stop = T('You can stop', 32, INK, weight=BOLD).move_to(task.get_center() + UP * 0.91)
        self.play(FadeIn(stop), run_time=0.43)
        self.play(VGroup(small, task, stop).animate.shift(RIGHT * 0.61), run_time=0.86)
        self.at("protect the child's", lead=-0.12)
        at = small[0].get_center()
        self.play(small.animate.stretch(0.12, 0, about_point=at), FadeOut(VGroup(task, stop)), run_time=0.25)
        back = clipboard(at, width=3.33, height=3.55, opened=False)
        self.play(Transform(small, back), FadeIn(privacy_lock(at)), run_time=0.48)
        self.finish()


class S11BackToTheDoor(SpokenScene):
    def construct(self):
        room, door = playroom(False)
        infant = child(0.38, 'play')
        toy = rattle(1.22)
        self.add(room, infant, toy)
        self.at('when the door opens')
        self.play(Transform(door, door_leaf(True)), run_time=0.72)
        adult = caregiver(4.37, 'step', y=-1.89)
        self.play(FadeIn(adult, shift=LEFT * 0.32), run_time=0.72)
        self.at('watch what happens')
        self.play(Transform(infant, child(0.38, 'listen')), Transform(adult, caregiver(3.31, 'step')), run_time=1.55)
        self.at('The return gives observers')
        board = clipboard(point(-4.73, -0.21), width=2.55, height=3.01)
        board.rotate(-0.16)
        self.play(FadeIn(board, shift=UP * 0.40), run_time=1.12)
        self.at('how the child responds')
        self.play(Transform(adult, caregiver(2.22, 'offer')), Transform(infant, child(0.81, 'hold')), run_time=1.61)
        self.at('after a brief separation')
        self.play(Transform(infant, child(0.85, 'listen')), run_time=0.80)
        self.at('The observation belongs')
        mark = check_mark(1).move_to(point(-4.62, 0.08))
        self.play(FadeIn(mark[0]), Create(mark[1]), board.animate.rotate(0.16).shift(LEFT * 0.15), run_time=1.13)
        self.at('that pair in that room')
        self.play(Transform(adult, caregiver(2.36, 'hold')), Transform(infant, child(1.27, 'hold')), run_time=1.17)
        self.finish()


class S12End(EndCard):
    LINE = 'Read attachment patterns in the context where they were observed.'
