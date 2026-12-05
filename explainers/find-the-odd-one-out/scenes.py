"""Visual search and selective attention, on one carried tabletop search mat."""

from bp_parts import (
    AnimationGroup, Arc, BOLD, BG, BLUE, Circle, Create, DashedLine, Dot, DOWN,
    EndCard, FadeIn, FadeOut, GrowFromCenter, LEFT, Line,
    ORIGIN, PI, Polygon, Rectangle, ReplacementTransform, RIGHT, RoundedRectangle,
    Scene, SpokenScene, Succession, T, TEAL, TEXT, TITLE_FONT, TitleCard, Transform,
    TwoPanel, UP, ValueTracker, VGroup, VMobject, YELLOW, RED, boxed_label,
    config, dial, fit_text, linear, np, place_label, question_card, scope_tag,
    swap,
)


# House colors: teal for attention; yellow for the toy block; red for socks;
# blue for blue stripes and marks; orange for the cone and orange marks.
# Muted greys carry the clutter and sidewalk. Dark edges make color readable on paper.
ORANGE = "#F78B38"
INK = "#253342"
BLUE_EDGE = "#17576B"
ORANGE_EDGE = "#8A431F"
TEAL_EDGE = "#135D63"
MAT = "#F1E7D5"
SIDEWALK = "#C8CACE"
CLUTTER = "#8B93A1"
PAPER = "#FFFCF6"

MAT_CENTER = (0, -0.55, 0)
PAPER_CENTER = (-1.36, -0.55, 0)
TIMER_CENTER = (4.52, 0.47, 0)
PARK = (-5.39, -0.47, 0)
BLOCK = (-3.75, 0.36, 0)
CONE = (1.52, -0.38, 0)
TOY_SCAN = [(0.95, -0.98, 0), (2.2, -0.03, 0), (3.85, -0.75, 0), (3, 0.99, 0)]

# The tokens become socks at the same seven landmarks.
LAUNDRY = [
    ((-3.65, 0.83, 0), RED, False, -0.32),
    ((-1.05, 0.61, 0), BLUE, True, 0.37),
    ((1.54, 0.89, 0), RED, False, -0.38),
    ((4.01, 0.55, 0), BLUE, True, 0.44),
    ((-3.1, -1.49, 0), BLUE, True, -0.40),
    ((-0.37, -1.71, 0), RED, False, 0.31),
    ((2.85, -1.55, 0), RED, True, -0.27),
]
SOCK_TARGET = 6
QUESTION = "Jump out or scan closely?"
ONE_COLOR = "1 clue: color"
TWO_STRIPES = "2 clues: color, stripes"
TWO_SHAPES = "2 clues: color, shape"


def point(x, y):
    return np.array([x, y, 0.0])


def surface(color=MAT):
    return RoundedRectangle(
        width=12.7, height=5.2, corner_radius=0.24,
        stroke_width=0, fill_color=color, fill_opacity=1,
    ).move_to(MAT_CENTER)


def tabletop(color=MAT):
    return VGroup(surface(color), scope_tag(size=28, color=TEXT))


def badge(text):
    label = boxed_label(text, color=TEXT, size=28, pad=0.19, fill_opacity=0.08)
    return label.move_to(point(-6.32, 2.58), aligned_edge=LEFT)


def top_label(text, x=0, y=2.58, size=34):
    return T(text, size, TEXT, weight=BOLD).move_to(point(x, y))


def filled(shape, color, edge=INK, stroke=2.7):
    return shape.set_fill(color, opacity=1).set_stroke(edge, width=stroke)


def spotlight(at, radius=0.69):
    return VGroup(
        Circle(radius=radius, color=TEAL_EDGE, stroke_width=13.5,
               fill_color=TEAL_EDGE, fill_opacity=0.14),
        Circle(radius=radius, color=TEAL, stroke_width=5.7),
    ).move_to(at)


def focus(ring, destination, run_time, radius=None):
    if radius is None:
        return Transform(ring, ring.copy().move_to(destination), run_time=run_time)
    return Transform(ring, spotlight(destination, radius), run_time=run_time)


def scan(ring, positions, run_time):
    return Succession(*[
        focus(ring, destination, run_time / len(positions))
        for destination in positions
    ])


def check_candidates(ring, pieces, order, run_time):
    """Shift attention and quiet each candidate once it has been checked."""
    step = run_time / (len(order) - 1)
    return Succession(*[
        AnimationGroup(focus(ring, pieces[current].get_center(), step),
                       pieces[previous].animate(run_time=step).fade(0.60))
        for previous, current in zip(order, order[1:])
    ])


def toy_field():
    positions = [
        (-5.1, 1.11, 0.35, 0), (-4.88, -1.6, 0.57, 1),
        (-2.59, 1.15, 0.47, 2), (-2.21, -0.62, 0.6, 0),
        (-3.12, -1.94, 0.38, 2), (-0.78, 0.58, 0.55, 1),
        (-0.63, -1.8, 0.46, 2), (0.95, -0.98, 0.49, 1),
        (1.14, 1.18, 0.45, 0), (2.2, -0.03, 0.52, 2),
        (2.68, -1.92, 0.44, 0), (3.0, 0.99, 0.47, 2),
        (3.85, -0.75, 0.52, 1), (4.81, 0.54, 0.5, 0),
        (4.79, -1.95, 0.42, 2),
    ]
    shades = (CLUTTER, "#A8A9A6", "#B1AA9B")
    clutter = VGroup()
    for i, (x, y, size, kind) in enumerate(positions):
        if kind == 0:
            piece = Circle(radius=size / 2)
        elif kind == 1:
            piece = RoundedRectangle(width=size * 1.25, height=size, corner_radius=0.09)
        else:
            piece = Polygon(point(0, size * 0.58), point(-size / 2, -size / 2),
                            point(size / 2, -size / 2))
        filled(piece, shades[i % 3], edge="#737B83", stroke=2)
        clutter.add(piece.rotate((i % 5 - 2) * 0.23).move_to(point(x, y)))
    block = filled(
        RoundedRectangle(width=1.0, height=0.79, corner_radius=0.09),
        YELLOW, edge="#725419", stroke=3.4,
    ).rotate(-0.20).move_to(BLOCK)
    return clutter, block


def playground(in_motion=False):
    start = [
        (-4.5, 0.08), (-3.2, 1.15), (-0.9, 1.38), (1.6, 1.22),
        (4.22, 0.3), (3.06, -1.37), (0.8, -2.04), (-1.85, -1.87), (-3.65, -1.12),
    ]
    finish = [
        (-3.72, 0.72), (-2.34, 1.08), (-0.16, 1.42), (2.40, 0.83), (4.03, -0.53),
        (2.30, -1.74), (0.04, -1.90), (-2.53, -1.55), (-4.38, -0.53),
    ]
    locations = finish if in_motion else start
    crowd = VGroup(*[Dot(point(x, y), radius=0.24, color=CLUTTER) for x, y in locations])
    friend = Dot(MAT_CENTER, radius=0.27, color=TEAL_EDGE)
    return crowd, friend


def cone_icon(at=CONE, scale=1):
    body = filled(
        Polygon(point(-0.73, -0.61), point(-0.18, 0.91),
                point(0.18, 0.91), point(0.73, -0.61)),
        ORANGE, edge=ORANGE_EDGE, stroke=3.3,
    )
    base = filled(
        RoundedRectangle(width=1.88, height=0.27, corner_radius=0.09),
        ORANGE, edge=ORANGE_EDGE, stroke=3.3,
    ).move_to(point(0, -0.73))
    return VGroup(body, base).scale(scale).move_to(at)


def sidewalk():
    return VGroup(*[
        Line(point(x, -3.03), point(x, 1.93), color="#B4B8BD", stroke_width=2.4)
        for x in (-3.75, -0.3, 3.19)
    ])


def token_icon(color, striped):
    body = filled(RoundedRectangle(width=1.18, height=1.08, corner_radius=0.21), color)
    stripes = VGroup(*[
        Line(point(-0.45, y), point(0.45, y), color=INK, stroke_width=4.5)
        for y in (-0.25, 0, 0.25)
    ]) if striped else VGroup()
    return VGroup(body, stripes)


def sock_icon(color, striped):
    body = VMobject().set_points_as_corners([
        point(-0.39, 0.67), point(0.28, 0.67), point(0.26, -0.16),
        point(0.56, -0.24), point(0.75, -0.39), point(0.78, -0.58),
        point(0.64, -0.73), point(0.38, -0.78), point(-0.18, -0.69),
        point(-0.39, -0.51), point(-0.43, -0.22), point(-0.39, 0.67),
    ])
    filled(body, color)
    seam = Line(point(-0.37, 0.49), point(0.27, 0.49), color=INK, stroke_width=2.1)
    stripes = VGroup(*[
        Line(point(-0.40, y), point(0.26, y), color=INK, stroke_width=5.1)
        for y in (-0.10, 0.10, 0.30)
    ]) if striped else VGroup()
    return VGroup(body, seam, stripes)


def laundry(kind="sock"):
    pieces = VGroup()
    for at, color, striped, angle in LAUNDRY:
        piece = sock_icon(color, striped) if kind == "sock" else token_icon(color, striped)
        pieces.add(piece.rotate(angle).move_to(at))
    return pieces


def clue_outlines(pieces, indices, color):
    return VGroup(*[
        Circle(radius=max(pieces[i].width, pieces[i].height) * 0.65,
               color=color, stroke_width=5).move_to(pieces[i])
        for i in indices
    ])


def comparison(kind):
    """Identical preview and closing geometry, with token or sock examples."""
    panels = TwoPanel("1 clue", "2 clues", colors=(INK, INK),
                      top=1.81, bottom=-2.88, width=12.12, size=31)
    l_center, _, _ = panels.area("left")
    r_center, _, _ = panels.area("right")
    pavement = RoundedRectangle(
        width=5.24, height=3.22, corner_radius=0.15,
        stroke_width=0, fill_color=SIDEWALK, fill_opacity=1,
    ).move_to(l_center)
    cone = cone_icon(l_center + RIGHT * 0.42, 0.95)
    pieces = laundry(kind).scale(0.42).move_to(r_center)
    return panels, pavement, cone, pieces


def prediction_card(revealed=False):
    options = ("jump out", "usually scan closely" if revealed else "scan closely")
    card = question_card(QUESTION, options, y=3.38, color=TEXT,
                         size=36, chip_size=28)
    card.question.set_x(0.22)
    for idx, (choice, x) in enumerate(zip(card.chips, (0.15, 3.47))):
        label = choice[1]
        marker = Circle(radius=0.112, color=TEAL if idx == 1 and revealed else TEXT,
                        stroke_width=3.1)
        if idx == 1 and revealed:
            marker.set_fill(TEAL, opacity=1)
        marker.next_to(label, LEFT, buff=0.17)
        choice.remove(choice[0])
        choice.add(marker)
        choice.move_to(point(x, 2.55))
        if idx == 1 and revealed:
            background = RoundedRectangle(
                width=choice.width + 0.48, height=0.69, corner_radius=0.12,
                stroke_width=0, fill_color=TEAL_EDGE, fill_opacity=1,
            ).move_to(choice)
            card.chips.remove(choice)
            card.chips.add(VGroup(background, choice))
    return card


def prediction_world():
    return tabletop(), laundry(), spotlight(PARK, 0.53), badge(TWO_STRIPES)


class S00Hook(SpokenScene):
    def construct(self):
        mat = tabletop()
        clutter, block = toy_field()
        ring = spotlight(point(-5.37, -0.73))
        prompt = top_label("Why does one jump out?", y=2.77, size=43)
        self.add(mat, clutter, block, prompt)
        self.at("crowded toy bin")
        self.play(Create(ring), run_time=0.82)
        self.at("jumps right into view")
        self.play(focus(ring, BLOCK, 0.36), clutter.animate.set_opacity(0.52), run_time=0.50)
        self.at("another hides")
        self.play(scan(ring, TOY_SCAN[:2], 2.30),
                  clutter.animate(run_time=1.10).set_opacity(1))
        self.at("spot one item")
        self.play(focus(ring, BLOCK, 0.32))
        self.at("yet hunt for another")
        self.play(scan(ring, TOY_SCAN[2:], 3.62))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Find the Odd One Out"
    TITLE = "One Clue or Two: How Attention Searches"

    def construct(self):
        clutter, block = toy_field()
        ring = spotlight(TOY_SCAN[-1])
        title = fit_text(self.TITLE, max_w=10.95, size=47, min_size=36,
                         font=TITLE_FONT).move_to(point(0, -0.25))
        backing = RoundedRectangle(width=title.width + 0.82, height=title.height + 0.62,
                                   corner_radius=0.16, stroke_width=0,
                                   fill_color=BG, fill_opacity=1).move_to(title)
        plaque = VGroup(backing, title).set_z_index(2)
        self.add(tabletop(), clutter, block, ring, plaque)
        self.play(scan(ring, [TOY_SCAN[2], point(1.25, -1.8)], self.narration_s))


class S02TwoTerms(SpokenScene):
    def construct(self):
        mat = tabletop()
        clutter, block = toy_field()
        ring = spotlight(point(1.25, -1.8))
        self.add(mat, clutter, block, ring)
        self.at("hunt across a group")
        self.play(scan(ring, [point(-0.8, -1.35), BLOCK], 2.58))
        self.at("visual search")
        term = badge("visual search")
        self.play(FadeIn(term), run_time=0.45)
        self.at("picture looking")
        self.play(scan(ring, [point(-0.79, 0.56), point(-2.22, -0.62), BLOCK], 2.52))
        self.at("focusing on what matters")
        self.play(clutter.animate.set_opacity(0.28), run_time=2.05)
        self.at("selective attention")
        selected = badge("selective attention")
        self.play(swap(term, selected), run_time=0.78)
        self.at("picture watching")
        crowd, friend = playground()
        self.play(FadeOut(clutter), FadeOut(block), FadeIn(crowd), FadeIn(friend),
                  focus(ring, friend.get_center(), 0.64, 0.58), run_time=0.64)
        # Nearby players cross the scene while the focus stays with the friend.
        finish, _ = playground(in_motion=True)
        self.play(Transform(crowd, finish), run_time=1.78)
        self.finish()


class S03OneClue(SpokenScene):
    def construct(self):
        mat = tabletop()
        crowd, friend = playground(in_motion=True)
        old_ring = spotlight(MAT_CENTER, 0.58)
        old_badge = badge("selective attention")
        pavement, cone = sidewalk(), cone_icon()
        start = point(-4.85, -0.42)
        ring = spotlight(start, 1.22)
        self.add(mat, crowd, friend, old_ring, old_badge)
        self.at("now watch how clues")
        self.play(FadeOut(crowd), FadeOut(friend), FadeOut(old_ring), FadeOut(old_badge),
                  mat[0].animate.set_fill(SIDEWALK), Create(pavement), run_time=1.20)
        self.at("clues guide")
        self.play(FadeIn(cone, shift=UP * 0.30), run_time=0.90)
        self.at("on a grey sidewalk")
        self.play(Create(ring), run_time=1.15)
        self.at("color alone")
        label = badge(ONE_COLOR)
        self.play(FadeIn(label), run_time=0.60)
        self.at("apart from everything")
        self.play(pavement.animate.set_stroke(opacity=0.64),
                  mat[0].animate.set_fill("#B6B9BF"), run_time=1.03)
        self.at("nothing else shares")
        self.play(pavement.animate.set_stroke(opacity=0.40),
                  mat[0].animate.set_fill("#AEB3BA"), run_time=2.24)
        self.at("tunes out the rest")
        self.play(pavement.animate.set_stroke(opacity=0.13),
                  mat[0].animate.set_fill("#A6ACB4"), run_time=1.42)
        self.at("locks on fast")
        self.play(focus(ring, CONE, 0.36))
        self.finish()


class S04SharedCluesIdea(SpokenScene):
    def construct(self):
        mat = tabletop("#A6ACB4")
        pavement = sidewalk().set_stroke(opacity=0.13)
        cone = cone_icon()
        ring = spotlight(CONE, 1.22)
        color_badge, two_badge = badge(ONE_COLOR), badge("2 clues")
        tokens = laundry("token")
        self.add(mat, pavement, cone, ring, color_badge)
        self.at("no single clue", lead=1.10)
        self.play(FadeOut(ring), FadeOut(pavement), mat[0].animate.set_fill(MAT),
                  ReplacementTransform(cone, tokens[SOCK_TARGET]), run_time=1.16)
        self.play(FadeIn(VGroup(*tokens[:SOCK_TARGET])), run_time=0.78)
        self.play(swap(color_badge, two_badge), run_time=0.70)

        reds = clue_outlines(tokens, (0, 2, 5, SOCK_TARGET), RED)
        stripes = clue_outlines(tokens, (1, 3, 4, SOCK_TARGET), BLUE_EDGE)
        color_label = top_label("shares color")
        stripe_label = top_label("shares stripes")
        self.at("other items share")
        self.play(Create(reds), FadeIn(color_label), run_time=0.68)
        self.at("still others share")
        self.play(FadeOut(reds), Create(stripes), swap(color_label, stripe_label, 0.78),
                  run_time=0.78)
        self.at("neither clue works")
        ring = spotlight(tokens[0].get_center(), 0.84)
        self.play(FadeOut(stripes), FadeOut(stripe_label), Create(ring), run_time=0.66)
        self.at("eyes often shift")
        self.play(scan(ring, [tokens[i].get_center() for i in (1, 2, 5, SOCK_TARGET)], 2.89))

        panels, pavement, small_cone, small_tokens = comparison("token")
        left_ring = spotlight(pavement.get_left() + RIGHT * 1.05, 0.82)
        right_ring = spotlight(small_tokens[0].get_center(), 0.47)
        self.at("one unique clue", lead=0.55)
        self.play(FadeOut(two_badge), FadeOut(tokens), FadeOut(ring), run_time=0.29)
        self.play(FadeIn(panels), FadeIn(pavement), FadeIn(small_cone), FadeIn(small_tokens),
                  Create(left_ring), run_time=0.67)
        self.at("pulls attention fast")
        self.play(focus(left_ring, small_cone.get_center(), 0.28, 1.12))
        self.at("while shared clues")
        self.play(Create(right_ring), run_time=0.49)
        self.play(check_candidates(right_ring, small_tokens, (0, 1, 2, 5, SOCK_TARGET), 2.08))
        self.finish()


class S05PredictSocks(SpokenScene):
    def construct(self):
        mat, socks, ring, label = prediction_world()
        panels, sidewalk_field, cone, small_tokens = comparison("token")
        left_ring = spotlight(cone.get_center(), 1.12)
        right_ring = spotlight(small_tokens[SOCK_TARGET].get_center(), 0.47)
        for i in (0, 1, 2, 5):
            small_tokens[i].fade(0.60)
        self.add(mat, panels, sidewalk_field, cone, small_tokens, left_ring, right_ring)

        self.at("try that rule")
        tokens = laundry("token")
        self.play(FadeOut(panels), FadeOut(sidewalk_field), FadeOut(cone), FadeOut(left_ring),
                  FadeOut(right_ring), ReplacementTransform(small_tokens, tokens), run_time=1.05)
        self.at("laundry pile", lead=0.06)
        self.play(FadeOut(tokens), FadeIn(socks), run_time=1.70)
        self.at("suppose you need")
        self.play(FadeIn(label), run_time=0.50)
        self.at("plain red socks")
        swatch = sock_icon(RED, False).scale(0.30).move_to(point(-1.58, 2.57))
        self.play(GrowFromCenter(swatch), run_time=0.52)
        self.at("blue striped socks")
        striped = sock_icon(BLUE, True).scale(0.30).move_to(point(-0.99, 2.57))
        self.play(GrowFromCenter(striped), run_time=0.52)
        self.play(Create(ring), run_time=0.60)

        self.at("will it jump out")
        card = prediction_card()
        self.play(FadeOut(swatch), FadeOut(striped), FadeIn(card.question), run_time=0.51)
        self.play(FadeIn(card.chips[0]), run_time=0.56)
        self.at("like the bright orange cone")
        contrast = cone_icon(point(5.08, -1.65), 0.92)
        self.play(FadeIn(contrast, shift=UP * 0.24), run_time=0.56)
        self.at("will it take closer scanning")
        self.play(FadeIn(card.chips[1]), run_time=0.59)
        self.at("closer scanning", lead=-0.23)
        self.play(FadeOut(contrast, shift=RIGHT * 0.32, rate_func=linear), run_time=1.52)
        self.finish()


class S06PredictPause(Scene):
    def __init__(self, *args, **kwargs):
        config.background_color = BG
        super().__init__(*args, **kwargs)

    def construct(self):
        from layout_check import Checker

        self.add(*prediction_world(), prediction_card())
        checker = Checker(self)
        checker.sample()
        self.wait(4.5)
        checker.flush()


class S07RevealSocks(SpokenScene):
    def construct(self):
        mat, socks, ring, label = prediction_world()
        question = prediction_card()
        answer = prediction_card(revealed=True).chips[1]
        self.add(mat, socks, ring, label, question)
        self.at("usually closer")
        self.play(swap(question.chips[1], answer, 0.37))
        self.at("plain red socks")
        reds = clue_outlines(socks, (0, 2, 5), RED)
        color_label = top_label("shares color", x=0.3)
        self.play(FadeOut(question.question), FadeOut(question.chips[0]), FadeOut(answer),
                  Create(reds), run_time=0.52)
        self.play(FadeIn(color_label), run_time=0.43)
        self.at("blue striped socks")
        stripes = clue_outlines(socks, (1, 3, 4), BLUE_EDGE)
        stripe_label = top_label("shares stripes", x=0.3)
        self.play(FadeOut(reds), FadeOut(color_label), run_time=0.28)
        self.play(Create(stripes), FadeIn(stripe_label), run_time=0.54)
        self.at("neither clue names")
        self.play(FadeOut(stripes), FadeOut(stripe_label), run_time=0.70)
        self.at("attention often shifts")
        self.play(focus(ring, socks[0].get_center(), 0.75, 1.03))
        self.play(scan(ring, [socks[i].get_center() for i in (1, 2, 5, SOCK_TARGET)], 3.68))
        self.at("lucky first glance")
        path = alternate_glance()
        lucky = top_label("lucky first glance", x=2.6)
        self.play(Create(path), run_time=0.96)
        self.play(FadeIn(lucky), run_time=0.52)
        self.finish()


def alternate_glance():
    return DashedLine(point(5.72, -1.46), point(3.92, -1.55), dash_length=0.135,
                      dashed_ratio=0.58, color=TEAL_EDGE, stroke_width=5).set_opacity(0.71)


def paper():
    return RoundedRectangle(
        width=8.44, height=4.52, corner_radius=0.10,
        fill_color=PAPER, fill_opacity=1, stroke_color="#C0B4A3", stroke_width=2.6,
    ).move_to(PAPER_CENTER)


def timer(value=0.08, unknown=False):
    """An unnumbered version of the house dial. The question mark hides the result."""
    tracker = ValueTracker(value)
    timer_dial = dial(tracker, TIMER_CENTER, radius=0.94, color=TEAL_EDGE,
                      fmt="{:.0f}", scale=1)
    track, progress, needle, number = timer_dial
    timer_dial.remove(progress, number)
    track.set_stroke(INK, width=6)
    # The paper-and-pencil scenes use a dark needle on the pale tabletop.
    needle.set_stroke(TEAL_EDGE, width=6)
    needle.add_updater(lambda part: part.set_stroke(TEAL_EDGE, width=6))
    standby = VGroup(timer_dial, Dot(TIMER_CENTER, radius=0.077, color=INK),
                     Line(point(3.58, 0.36), point(5.46, 0.36), color=INK, stroke_width=2.3))
    if unknown:
        standby.add(T("?", 43, INK, weight=BOLD).move_to(point(4.52, -0.04)))
    return standby, tracker


def marker_icon(color):
    barrel = filled(RoundedRectangle(width=1.79, height=0.40, corner_radius=0.12), color)
    tip = filled(Polygon(point(0.88, 0.20), point(1.13, 0.07),
                         point(1.13, -0.07), point(0.88, -0.20)), color)
    seam = Line(point(-0.52, -0.19), point(-0.52, 0.19), color=INK, stroke_width=2.4)
    return VGroup(barrel, tip, seam)


def cap_icon():
    cap = filled(RoundedRectangle(width=0.79, height=0.43, corner_radius=0.10), ORANGE)
    return VGroup(cap, Line(point(0.21, -0.16), point(0.21, 0.16), color=INK, stroke_width=3))


def hand_icon(pen_color=ORANGE):
    """A schematic hand with a broad-tip marker, anchored at its writing point."""
    palm = VMobject().set_points_as_corners([
        point(0.12, 0.23), point(0.26, 0.45), point(0.62, 0.70),
        point(1.11, 0.61), point(1.28, 0.34), point(1.12, 0.05),
        point(0.76, -0.01), point(0.51, 0.14), point(0.12, 0.23),
    ])
    filled(palm, "#D9AA87", edge="#735746", stroke=2.3)
    marker = marker_icon(pen_color).scale(0.58).rotate(PI + 0.48)
    marker.shift(-marker[1].get_vertices()[1])
    finger = filled(RoundedRectangle(width=0.54, height=0.22, corner_radius=0.09),
                    "#EDBC96", edge="#735746", stroke=1.7)
    finger.rotate(0.40).move_to(point(0.50, 0.29))
    return VGroup(palm, marker, finger)


def mark_icon(at, kind, color):
    """Matched footprints for a hand-drawn O and X, as actual shapes."""
    radius = 0.229
    edge = BLUE_EDGE if color == BLUE else ORANGE_EDGE
    if kind == "O":
        mark = Arc(radius=radius, start_angle=PI / 2, angle=2 * PI,
                   stroke_color=edge, stroke_width=10.2)
        return VGroup(mark, mark.copy().set_stroke(color, width=5.6)).move_to(at)
    a = radius / 1.02
    strokes = VGroup(Line(point(-a, -a), point(a, a)), Line(point(-a, a), point(a, -a)))
    return VGroup(strokes.set_stroke(edge, width=10.2),
                  strokes.copy().set_stroke(color, width=5.6)).move_to(at)


# Explicit positions keep the one blue O off-center, at a different landmark
# on every sheet. The same two mark sizes are used on all five sheets.
SHEETS = (
    (5, 2, 3, ()),
    (6, 5, 18, ()),
    (5, 2, 0, (1, 3, 6, 8)),
    (6, 5, 27, (0, 2, 5, 7, 8, 11, 13, 14, 16, 19, 21, 23, 26, 28)),
    (5, 5, 9, (0, 2, 4, 5, 7, 11, 14, 16, 18, 20, 23, 24)),
)


def sheet_marks(index):
    columns, rows, target, crosses = SHEETS[index]
    x = np.linspace(-4.64, 1.92, columns)
    y = np.linspace(1.09, -1.93, rows) if rows == 5 else (0.67, -1.28)
    return VGroup(*[
        mark_icon(point(x[col], y[row]), "X" if i in crosses else "O",
                  BLUE if i == target or i in crosses else ORANGE)
        for row in range(rows) for col in range(columns)
        for i in (row * columns + col,)
    ])


def writing_hand(color, at):
    return hand_icon(color).scale(0.72, about_point=ORIGIN).shift(at)


def width_bracket(mark):
    y = mark.get_bottom()[1] - 0.21
    left, right = mark.get_left()[0], mark.get_right()[0]
    bracket = VGroup(Line(point(left, y), point(right, y)),
                     Line(point(left, y + 0.075), point(left, y - 0.075)),
                     Line(point(right, y + 0.075), point(right, y - 0.075)))
    bracket.set_stroke(INK, width=2.6)
    label = place_label(T("~2 cm wide", 28, INK), bracket, dirs=(DOWN,), buff=0.14)
    return VGroup(bracket, label)


class S08ActivitySetup(SpokenScene):
    def construct(self):
        mat, socks, ring, label = prediction_world()
        ring.become(spotlight(socks[SOCK_TARGET].get_center(), 1.03))
        lucky = top_label("lucky first glance", x=2.6)
        alt = alternate_glance()
        sheet = paper()
        stopwatch, time = timer()
        self.add(mat, socks, ring, label, lucky, alt)
        self.at("set out plain paper", lead=1.0)
        self.play(FadeOut(socks), FadeOut(ring), FadeOut(label), FadeOut(lucky),
                  FadeOut(alt), FadeIn(sheet), run_time=1.02)
        self.at("washable", lead=0.30)
        markers = VGroup(marker_icon(ORANGE).rotate(-0.12), marker_icon(BLUE).rotate(-0.12))
        markers.arrange(DOWN, buff=0.20).move_to(point(4.52, -1.15))
        self.play(FadeIn(markers, shift=UP * 0.17), run_time=0.55)
        safe_ink = top_label("Washable, non-toxic")
        self.play(FadeIn(safe_ink), run_time=0.60)
        self.at("and a timer")
        self.play(FadeIn(stopwatch), run_time=0.55)
        self.play(time.animate.set_value(0.32), run_time=0.80, rate_func=linear)
        self.at("keep loose marker")
        safety = top_label("caps away: under 4")
        loose = cap_icon().move_to(point(4.52, -2.25))
        self.play(swap(safe_ink, safety, 0.65), FadeIn(loose), run_time=0.65)
        self.play(loose.animate.move_to(point(5.58, -2.60)), run_time=1.12)
        self.at("out of sight")
        self.play(FadeOut(markers), FadeOut(loose), FadeOut(safety), run_time=0.53)

        marks = sheet_marks(0)
        sample = [0, 1, 2, 4, 8, 9, 7, 6, 5]
        first = marks[sample[0]]
        hand = writing_hand(ORANGE, first.get_top())
        self.play(FadeIn(hand), run_time=0.26)
        self.at("draw evenly spaced")
        self.play(Create(first), run_time=0.30)
        for i in sample[1:5]:
            mark = marks[i]
            delta = mark.get_top() - first.get_top()
            self.play(hand.animate.shift(delta), Create(mark), run_time=0.29)
            first = mark
        self.at("about two centimeters")
        bracket = width_bracket(marks[8])
        self.play(FadeIn(bracket), run_time=0.43)
        for i in sample[5:]:
            mark = marks[i]
            self.play(hand.animate.shift(mark.get_top() - first.get_top()),
                      Create(mark), run_time=0.29)
            first = mark
        self.at("give the blue")
        target = marks[SHEETS[0][2]]
        blue_hand = writing_hand(BLUE, target.get_top())
        self.play(FadeOut(bracket), FadeOut(hand), run_time=0.26)
        self.play(FadeIn(blue_hand), run_time=0.38)
        self.play(Create(target), blue_hand.animate.shift(DOWN * 0.28 + RIGHT * 0.14),
                  run_time=0.75)
        self.play(FadeOut(blue_hand), run_time=0.44)
        self.finish()


def backs():
    stack = VGroup()
    for i in range(4):
        back = filled(RoundedRectangle(width=2.25, height=2.85, corner_radius=0.13),
                      "#DAD8D2", edge="#77797F", stroke=2.7)
        stack.add(back.rotate((i - 1.5) * 0.085).move_to(point(-3.32 + i * 1.13, -0.54)))
    return stack


def page_back():
    return paper().set_fill("#E0DFDB")


def layout_labels(index):
    count = "10 marks" if index in (0, 2) else "30 marks"
    clue = ONE_COLOR if index in (0, 1) else TWO_SHAPES
    return badge(clue), top_label(count, x=0.70)


def page_icon():
    sheet = filled(RoundedRectangle(width=0.53, height=0.70, corner_radius=0.075),
                   "#DAD8D2", edge=INK, stroke=2.6)
    fold = Line(point(0.05, 0.34), point(0.25, 0.14), color=INK, stroke_width=2.6)
    return VGroup(sheet, fold)


def flip_icon():
    return VGroup(page_icon(), Arc(radius=0.37, start_angle=0.35, angle=2.65,
                                  color=TEAL_EDGE, stroke_width=4).shift(UP * 0.20))


def tap_icon():
    contact = Circle(radius=0.25, color=TEAL_EDGE, stroke_width=3.6)
    finger = filled(RoundedRectangle(width=0.27, height=0.59, corner_radius=0.11),
                    "#EDBC96", edge=INK, stroke=2.4).move_to(point(0.18, -0.31)).rotate(-0.43)
    return VGroup(contact, finger)


def timing_icons():
    return (flip_icon().move_to(point(3.86, -1.43)),
            tap_icon().move_to(point(5.07, -1.43)))


class S09FourSheetsOpen(SpokenScene):
    def next_sheet(self, sheet, marks, index, changes):
        """Turn a blank back before a new layout appears. The target stays unmarked."""
        back = page_back()
        self.play(FadeOut(marks), FadeIn(back),
                  *[swap(old, new, 0.31) for old, new in changes], run_time=0.32)
        self.play(back.animate.stretch(0.025, 0), run_time=0.20)
        self.remove(back)
        self.bring_to_front(sheet)
        next_marks = sheet_marks(index)
        self.play(FadeIn(next_marks), run_time=0.24)
        return next_marks

    def construct(self):
        mat, sheet = tabletop(), paper()
        previous = sheet_marks(0)
        stopwatch, time = timer(0.32, unknown=True)
        self.add(mat, sheet, previous, stopwatch)
        self.at("set four sheets")
        stack = backs()
        self.play(FadeOut(previous), FadeOut(sheet),
                  AnimationGroup(*[FadeIn(card, shift=UP * 0.22) for card in stack],
                                 lag_ratio=0.28), run_time=1.45)
        self.at("10 marks with")
        small = sheet_marks(0)
        self.play(FadeOut(stack), FadeIn(sheet), FadeIn(small), run_time=0.58)
        self.at("with 30")
        big = sheet_marks(1)
        self.play(swap(small, big, 0.61))

        equation = [
            T(symbol, 40, TEXT, weight=BOLD).move_to(point(x, 2.66))
            for symbol, x in zip(("30", "÷", "10", "=", "3"), (-2.08, -1.06, -0.05, 0.96, 1.83))
        ]
        for cue, term in zip(("30 divided", "divided by", "10 equals", "equals 3", "3 tripling"), equation):
            self.at(cue, lead=0.045)
            self.play(FadeIn(term), run_time=0.19)
        self.at("tripling the crowd")
        triple = top_label("3× crowd", x=3.96)
        self.play(FadeIn(triple), run_time=0.52)

        self.at("first use orange", lead=0.45)
        labels = layout_labels(0)
        marks = sheet_marks(0)
        self.play(FadeOut(big), FadeOut(triple), FadeOut(VGroup(*equation)), run_time=0.20)
        self.play(FadeIn(marks), FadeIn(VGroup(*labels)), run_time=0.30)
        self.at("for color alone")
        next_labels = layout_labels(1)
        marks = self.next_sheet(sheet, marks, 1, [(labels[1], next_labels[1])])
        labels = labels[0], next_labels[1]

        self.at("then add blue", lead=0.30)
        next_labels = layout_labels(2)
        marks = self.next_sheet(sheet, marks, 2, zip(labels, next_labels))
        labels = next_labels

        self.at("color and shape", lead=0.10)
        next_labels = layout_labels(3)
        self.next_sheet(sheet, marks, 3, [(labels[1], next_labels[1])])

        self.at("predict before flips")
        prompt = top_label("predict first", x=3.84)
        turns = VGroup(*[page_icon() for _ in range(3)]).arrange(RIGHT, buff=0.26)
        turns.move_to(point(4.52, -1.46))
        self.play(FadeIn(prompt),
                  AnimationGroup(*[GrowFromCenter(icon) for icon in turns], lag_ratio=0.57),
                  run_time=1.68)
        self.at("time from")
        self.play(FadeOut(prompt), FadeOut(turns), run_time=0.28)
        flip, tap = timing_icons()
        self.at("flip to tap", lead=0.10)
        self.play(FadeIn(flip), time.animate(rate_func=linear).set_value(0.79), run_time=0.44)
        self.at("tap", lead=-0.02)
        self.play(FadeIn(tap), run_time=0.28)
        self.finish()


class S10SwapRoles(SpokenScene):
    def construct(self):
        mat, sheet = tabletop(), paper()
        old_marks = sheet_marks(3)
        old_timer, _ = timer(0.79, unknown=True)
        old_badge, old_count = layout_labels(3)
        flip, tap = timing_icons()
        self.add(mat, sheet, old_marks, old_timer, old_badge, old_count, flip, tap)

        self.at("swap roles", lead=0.54)
        role = badge("swap roles")
        self.play(FadeOut(old_marks), FadeOut(old_timer), FadeOut(old_count),
                  FadeOut(flip), FadeOut(tap), swap(old_badge, role, 0.66),
                  sheet.animate.rotate(0.065), run_time=0.71)
        self.play(sheet.animate.rotate(-0.065), run_time=0.58)
        self.at("your child draws", lead=0.42)
        marks = sheet_marks(4)
        target_index = SHEETS[4][2]
        crosses = SHEETS[4][3]
        orange_marks = [mark for i, mark in enumerate(marks) if i not in crosses and i != target_index]
        orange_hand = writing_hand(ORANGE, orange_marks[0].get_top() + DOWN * 0.16)
        self.play(FadeIn(orange_hand), run_time=0.36)
        self.at("20 to 30 marks")
        count = top_label("20–30 mixed marks", x=1.22)
        self.play(FadeIn(count), AnimationGroup(*[Create(mark) for mark in orange_marks],
                  lag_ratio=0.13), orange_hand.animate.shift(point(3.8, -2.5)),
                  run_time=1.09)
        blue_marks = [marks[i] for i in crosses]
        blue_start = blue_marks[0].get_top() + DOWN * 0.16
        blue_hand = writing_hand(BLUE, blue_start)
        stroke_travel = point(4.4, -2.25)
        self.play(FadeOut(orange_hand), FadeIn(blue_hand), run_time=0.31)
        self.play(AnimationGroup(*[Create(mark) for mark in blue_marks], lag_ratio=0.10),
                  blue_hand.animate.shift(stroke_travel), run_time=0.84)
        self.at("with one blue o")
        target = marks[target_index]
        self.play(blue_hand.animate.shift(target.get_top() - blue_start - stroke_travel),
                  run_time=0.31)
        self.play(Create(target), blue_hand.animate.shift(DOWN * 0.27), run_time=0.63)
        self.play(FadeOut(blue_hand), run_time=0.34)

        self.at("then times your turn")
        stopwatch, time = timer(0.08, unknown=True)
        ring = spotlight(marks[20].get_center(), 0.52)
        self.play(FadeIn(stopwatch), Create(ring), run_time=0.56)
        self.play(check_candidates(ring, marks, (20, 21, 17, 16, 12), 2.12),
                  time.animate(run_time=2.12, rate_func=linear).set_value(0.51))
        self.at("often scan mixed crowds", lead=0.67)
        self.play(check_candidates(ring, marks, (12, 8, 13, 14, target_index), 2.05),
                  time.animate(run_time=2.05, rate_func=linear).set_value(0.90))
        self.finish()


def observation_board():
    board = filled(RoundedRectangle(width=5.83, height=4.34, corner_radius=0.14),
                   PAPER, edge="#A59C8C", stroke=2.5).move_to(point(2.88, -0.50))
    label = T("observations", 35, INK, weight=BOLD).move_to(point(2.88, 1.05))
    grid = VGroup(*[
        Line(point(0.50, y), point(5.24, y), color="#847D73", stroke_width=2.4)
        for y in (0.53, -0.03, -0.57, -1.11, -1.65, -2.19)
    ], Line(point(2.21, 0.53), point(2.21, -2.19), color="#847D73", stroke_width=2.4))
    return board, grid, label


def five_sheets():
    return VGroup(*[
        filled(RoundedRectangle(width=1.76, height=2.58, corner_radius=0.11),
               PAPER, edge="#77797F", stroke=2.7).rotate((i - 2) * 0.12)
        .move_to(point(-4.94 + i * 0.75, -0.55 + (2 - abs(i - 2)) * 0.14))
        for i in range(5)
    ])


class S11Return(SpokenScene):
    def construct(self):
        mat, sheet = tabletop(), paper()
        marks = sheet_marks(4)
        stopwatch, _ = timer(0.90, unknown=True)
        old_label = badge("swap roles")
        old_count = top_label("20–30 mixed marks", x=1.22)
        ring = spotlight(marks[SHEETS[4][2]].get_center(), 0.52)
        for i in (20, 21, 17, 16, 12, 8, 13, 14):
            marks[i].fade(0.60)
        self.add(mat, sheet, marks, stopwatch, old_label, old_count, ring)
        self.at("compare the times")
        board, grid, label = observation_board()
        self.play(FadeOut(VGroup(marks, stopwatch, old_label, old_count, ring, sheet)), run_time=0.37)
        self.play(FadeIn(board), Create(grid), run_time=0.61)
        self.at("all five sheets")
        sheets = five_sheets()
        self.play(AnimationGroup(*[FadeIn(item, shift=UP * 0.25) for item in sheets],
                                 lag_ratio=0.27), run_time=1.21)
        self.at("informal observations")
        self.play(FadeIn(label), run_time=0.53)

        panels, pavement, cone, socks = comparison("sock")
        left_ring = spotlight(pavement.get_left() + RIGHT * 1.05, 0.82)
        right_ring = spotlight(socks[0].get_center(), 0.48)
        self.at("paying attention")
        self.play(FadeOut(board), FadeOut(grid), FadeOut(label), FadeOut(sheets),
                  FadeIn(panels), FadeIn(pavement), run_time=0.80)
        self.play(FadeIn(cone), FadeIn(socks), run_time=0.68)
        self.at("spot one thing")
        self.play(Create(left_ring), run_time=0.63)
        self.at("single unique feature")
        self.play(focus(left_ring, cone.get_center(), 0.29, 1.12),
                  pavement.animate.set_fill("#9EA7AE"), run_time=0.39)
        self.at("shared clues often take")
        self.play(Create(right_ring), run_time=0.41)
        self.play(check_candidates(right_ring, socks, (0, 1, 2, 5, SOCK_TARGET), 2.30))
        self.finish()


class S12End(EndCard):
    LINE = "One clear clue guides attention fast; shared clues often need scanning."
