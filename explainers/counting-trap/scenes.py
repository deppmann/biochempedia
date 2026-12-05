"""The Counting Trap. One illuminated view with an independent attention ring.

White: everything in plain view. Gold: attention. Red and blue: active targets.
Orange: secondary shapes. Purple: unexpected or swapped details. Grey: clutter.
"""

from bp_parts import *
from bp_style import EndCard
from layout_check import Checker


PURPLE = "#A888E0"
ORANGE = "#F3A45D"
SLATE = "#354B61"
INK = "#202F40"
VIEW_Y = -0.20
HEADING_Y = 3.10
BOOK = np.array([-3.57, -1.28, 0])
PICTURE = np.array([3.55, 0.74, 0])
PLAYER_X = 4.78
BALL_LEFT = -3.53
BALL_RIGHT = 3.53
BALL_Y = -0.25
HOOK_START = np.array([-4.56, -1.56, 0])
HOOK_END = np.array([-3.14, -1.07, 0])
TOY_RED = np.array([-3.45, -1.03, 0])
FRIEND = np.array([-0.30, -0.33, 0])
CARD_Y = -0.22
CARD_BLUE = np.array([-1.45, CARD_Y, 0])
CARD_ORANGE = np.array([1.45, CARD_Y, 0])
PREDICTION = "Spot it, or miss it?"
ROUND_LABELS = ("Round 1: count", "Round 2: watch", "Round 3: swap")


def filled(shape, color, outline=None, stroke=0, opacity=1):
    return shape.set_fill(color, opacity).set_stroke(outline or color, stroke)


def panel_outline():
    return RoundedRectangle(
        width=12.56, height=5.44, corner_radius=0.27, stroke_width=3.8, color=WHITE
    ).move_to([0, VIEW_Y, 0])


def eye():
    left, right = LEFT * 0.45, RIGHT * 0.45
    outline = VMobject(stroke_color=WHITE, stroke_width=3.5, fill_color=SLATE, fill_opacity=1)
    outline.start_new_path(left)
    outline.add_cubic_bezier_curve_to([-0.21, 0.32, 0], [0.21, 0.32, 0], right)
    outline.add_cubic_bezier_curve_to([0.21, -0.32, 0], [-0.21, -0.32, 0], left)
    pupil = filled(Circle(radius=0.108), WHITE)
    return VGroup(outline, pupil).move_to([-5.35, HEADING_Y, 0])


def view():
    frame = panel_outline().set_fill(SLATE, 1).set_z_index(-3)
    return VGroup(frame, scope_tag(size=28, color=TEXT))


def heading(message, color=TEXT):
    return T(message, size=34, color=color, weight=BOLD).move_to([0.35, HEADING_Y, 0])


def prediction():
    return question_card(PREDICTION, y=HEADING_Y, size=37).shift(RIGHT * 0.5)


def ring(center, width, height=None):
    height = width if height is None else height
    return Ellipse(
        width=width, height=height, color=GOLD, stroke_width=7
    ).move_to(center).set_z_index(5)


def rounded_spotlight(center, width, height, corner_radius):
    return RoundedRectangle(
        width=width, height=height, corner_radius=corner_radius,
        color=GOLD, stroke_width=7,
    ).move_to(center).set_z_index(5)


def view_spotlight():
    return rounded_spotlight([0, -0.12, 0], 11.40, 4.84, 0.30)


def picture_spotlight():
    return rounded_spotlight(PICTURE, 2.90, 2.78, 0.22)


def token(shape, center, color, size):
    if shape == "circle":
        mark = Circle(radius=size / 2)
    elif shape == "triangle":
        mark = Triangle().scale_to_fit_width(size)
    elif shape == "diamond":
        mark = Square(side_length=size / np.sqrt(2)).rotate(PI / 4)
    else:
        mark = RoundedRectangle(width=size, height=size, corner_radius=size * 0.09)
    return filled(mark, color).move_to(center)


def hook_world(center, changed=True):
    blue = token("circle", center, BLUE, 1.32)
    surprise = token(
        "diamond" if changed else "square",
        [4.32, 1.13, 0] if changed else [4.82, 1.13, 0],
        PURPLE,
        1.93,
    )
    return VGroup(blue, ring(center, 1.83)), surprise


def toy_bin():
    return VGroup(
        token("square", TOY_RED, RED, 1.35),
        token("triangle", [3.82, 0.86, 0], ORANGE, 1.70),
        token("circle", [-0.45, 0.95, 0], GREY, 1.42),
        token("diamond", [1.45, -1.56, 0], GREY, 1.43),
    )


def sound_wave(center, amplitudes, color, width):
    bars = VGroup()
    for i, amplitude in enumerate(amplitudes):
        x = center[0] + (i - (len(amplitudes) - 1) / 2) * width / len(amplitudes)
        bar = RoundedRectangle(width=0.12, height=amplitude, corner_radius=0.06)
        bars.add(filled(bar, color).move_to([x, center[1], 0]))
    return bars


def friend_wave():
    return sound_wave(FRIEND, (0.43, 0.82, 1.22, 1.68, 1.17, 0.79, 0.42), BLUE, 1.84)


def basketball(center):
    ball = filled(Circle(radius=0.49), BLUE, INK, 2.5)
    seams = VGroup(
        Line(LEFT * 0.31, RIGHT * 0.31),
        ArcBetweenPoints(UP * 0.32, DOWN * 0.32, angle=1.32),
        ArcBetweenPoints(UP * 0.32, DOWN * 0.32, angle=-1.32),
    ).scale(1.42).set_stroke(INK, 3.6)
    return VGroup(ball, seams, ring(ORIGIN, 1.29)).move_to(center).set_z_index(5)


def player(x, facing, reaching=False):
    lean = 0.62 if reaching else 0
    dip = 0.25 if reaching else 0

    def limb(*points, width):
        path = VMobject()
        path.set_points_as_corners([np.array([px * facing, py, 0]) for px, py in points])
        path.set_cap_style(CapStyleType.ROUND)
        return path.set_stroke(WHITE, width)

    torso = filled(
        RoundedRectangle(width=0.85, height=1.24, corner_radius=0.22), WHITE
    ).rotate(-0.20 * facing if reaching else 0).move_to([(lean - 0.04) * facing, 0.17 - dip, 0])
    head = filled(Circle(radius=0.42), WHITE).move_to([(0.08 + lean) * facing, 1.25 - dip, 0])
    back_arm = limb(
        (lean - 0.22, 0.55 - dip), (lean - 0.53, -0.01), (lean - 0.04, -0.20), width=15
    )
    pass_arm = limb(
        (lean + 0.22, 0.55 - dip), (lean + 0.66, 0.03), (0.99 + lean * 0.78, 0.15), width=17
    )
    back_leg = limb(
        (lean - 0.22, -0.38 - dip), (-0.38 + lean * 0.30, -1.00), (-0.60, -1.61), (-0.32, -1.61),
        width=18,
    )
    front_leg = limb(
        (lean + 0.16, -0.37 - dip), (0.42 + lean * 0.66, -0.95), (0.35, -1.61), (0.65, -1.61),
        width=20,
    )
    return VGroup(back_leg, front_leg, back_arm, torso, pass_arm, head).shift([x, -0.40, 0])


def gorilla():
    body = filled(Ellipse(width=1.33, height=1.90), PURPLE).move_to([0, -0.21, 0])
    legs = VGroup(
        filled(Ellipse(width=0.56, height=1.06).rotate(-0.17), PURPLE).move_to([-0.34, -1.03, 0]),
        filled(Ellipse(width=0.56, height=1.06).rotate(0.17), PURPLE).move_to([0.34, -1.03, 0]),
    )
    arms = VGroup(
        filled(Ellipse(width=0.50, height=1.88).rotate(-0.29), PURPLE).move_to([-0.68, -0.40, 0]),
        filled(Ellipse(width=0.50, height=1.88).rotate(0.29), PURPLE).move_to([0.68, -0.40, 0]),
    )
    head = filled(Ellipse(width=0.96, height=0.97), PURPLE).move_to([0, 0.90, 0])
    face = filled(Ellipse(width=0.64, height=0.54), INK).move_to([0, 0.83, 0])
    muzzle = filled(Ellipse(width=0.43, height=0.19), GREY).move_to([0, 0.71, 0])
    eyes = VGroup(Dot([-0.13, 0.96, 0], radius=0.044, color=WHITE), Dot([0.13, 0.96, 0], radius=0.044, color=WHITE))
    shoulders = filled(Ellipse(width=1.77, height=1.10), PURPLE).move_to([0, 0.28, 0])
    chest = filled(Ellipse(width=0.87, height=1.12), INK, opacity=0.27).move_to([0, -0.21, 0])
    return VGroup(legs, arms, shoulders, body, chest, head, face, muzzle, eyes).set_height(3.45).move_to([0.22, -0.12, 0])


def court():
    return VGroup(player(-PLAYER_X, 1), player(PLAYER_X, -1))


def pass_ball(scene, players, ball, seconds, *extra):
    """A bounce pass, with the thrower and receiver shifting weight over planted feet."""
    starts_left = ball.get_x() < 0
    start_x, end_x = (BALL_LEFT, BALL_RIGHT) if starts_left else (BALL_RIGHT, BALL_LEFT)

    def bounce(t):
        x = interpolate(start_x, end_x, t)
        y = BALL_Y - 1.82 * (1 - abs(2 * t - 1)) ** 0.83
        return np.array([x, y, 0])

    def release(t):
        return there_and_back(min(t / 0.62, 1))

    def receive(t):
        return there_and_back(max((t - 0.38) / 0.62, 0))

    path = ParametricFunction(bounce, t_range=[0, 1, 0.025])
    scene.play(
        MoveAlongPath(ball, path, rate_func=linear),
        Transform(players[0], player(-PLAYER_X, 1, reaching=True), rate_func=release if starts_left else receive),
        Transform(players[1], player(PLAYER_X, -1, reaching=True), rate_func=receive if starts_left else release),
        *extra,
        run_time=seconds,
    )


def passes(scene, players, ball, count, seconds):
    for _ in range(count):
        pass_ball(scene, players, ball, seconds / count)


def classroom_picture(shape):
    wall_frame = filled(
        RoundedRectangle(width=2.53, height=2.40, corner_radius=0.14), INK, PURPLE, 5
    ).move_to(PICTURE)
    art = token(shape, PICTURE, PURPLE, 1.33)
    return wall_frame, art


def classroom(shape):
    shelf = filled(
        RoundedRectangle(width=3.26, height=0.19, corner_radius=0.07), GREY
    ).move_to(BOOK + DOWN * 0.88)
    cover = filled(RoundedRectangle(width=1.17, height=1.45, corner_radius=0.12), BLUE).move_to(BOOK)
    spine = Line(BOOK + [-0.36, -0.62, 0], BOOK + [-0.36, 0.62, 0], color=INK, stroke_width=4.2)
    pages = Line(BOOK + [-0.25, -0.51, 0], BOOK + [0.42, -0.51, 0], color=WHITE, stroke_width=4.2)
    wall_frame, art = classroom_picture(shape)
    return VGroup(shelf, cover, spine, pages), wall_frame, art


def picture_label(wall_frame):
    return place_label(T("swapped picture", size=30, color=TEXT), wall_frame, dirs=(DOWN,), buff=0.24)


CARD_WIDTH = 6.70
CARD_HEIGHT = 3.78
MAIN_DECK = ((1, 1), (2, 1), (1, 2))
SHORT_DECK = ((1, 2), (2, 1))


def index_card(dx=0.0, dy=0.0, front=False, paper="#C0CDDC"):
    return filled(
        RoundedRectangle(width=CARD_WIDTH, height=CARD_HEIGHT, corner_radius=0.17),
        "#F9FAFE" if front else paper,
        INK,
        3.2 if front else 0,
    ).move_to([dx, CARD_Y + dy, 0])


def card_stack(layers):
    return VGroup(*(
        index_card(dx=0.13 * i, dy=-0.14 * i, paper=paper)
        for i, paper in reversed(list(enumerate(("#C0CDDC", "#9BAFC5", "#8098B0")[:layers], start=1)))
    ))


def card_face(marks):
    shapes = VGroup(index_card(front=True))
    for count, center, name, color in (
        (marks[0], CARD_BLUE, "circle", BLUE),
        (marks[1], CARD_ORANGE, "square", ORANGE),
    ):
        for i in range(count):
            pos = center + UP * (i - (count - 1) / 2) * 1.25
            shapes.add(token(name, pos, color, 0.89).set_stroke(INK, 3.6))
    return shapes


def card_focus(mode):
    if mode == "watch":
        return RoundedRectangle(
            width=CARD_WIDTH + 0.29, height=CARD_HEIGHT + 0.27, corner_radius=0.27,
            stroke_width=7, color=GOLD,
        ).move_to([0, CARD_Y, 0]).set_z_index(5)
    return ring(CARD_BLUE if mode == "blue" else CARD_ORANGE, 1.73, 2.66)


def flip(scene, old, marks, seconds, direction=1):
    """Turn the leading card edge-on, then show the next face from the other side."""
    new = card_face(marks)
    full_width = new.width
    full_center = new.get_center()
    new.stretch_to_fit_width(0.08).shift(RIGHT * direction * 0.28)
    scene.play(
        old.animate.stretch_to_fit_width(0.08).shift(LEFT * direction * 0.28),
        run_time=seconds / 2,
        rate_func=smooth,
    )
    scene.remove(old)
    scene.play(
        new.animate.stretch_to_fit_width(full_width).move_to(full_center),
        run_time=seconds / 2,
        rate_func=smooth,
    )
    return new


class S00Hook(SpokenScene):
    def construct(self):
        focus, surprise = hook_world(HOOK_START, changed=False)
        self.add(view(), eye(), focus, surprise)
        self.at("can a big", lead=0)
        self.play(
            Transform(surprise, hook_world(HOOK_START)[1]),
            focus.animate.shift(RIGHT * 0.18),
            run_time=0.53,
        )
        self.at("right in front", lead=0)
        self.play(focus.animate.move_to([-4.11, -1.47, 0]), run_time=2.35)
        self.at("we often assume")
        self.play(focus.animate.move_to([-3.80, -1.30, 0]), run_time=2.32)
        self.at("a big picture", lead=0)
        self.play(focus.animate.move_to([-3.62, -1.18, 0]), run_time=1.60)
        self.at("yet a busy mind")
        self.play(focus.animate.move_to(HOOK_END), run_time=2.93)
        self.at("why", lead=0.13)
        question = place_label(T("?", 55, GOLD, weight=BOLD), focus, dirs=(RIGHT,), buff=0.26)
        self.play(FadeIn(question, shift=UP * 0.15), run_time=0.45)
        self.finish()


class S01Title(TitleCard):
    TITLE = "The Counting Trap: What Attention Filters"
    LESSON = "The Counting Trap"

    def construct(self):
        focus, surprise = hook_world(HOOK_END)
        title = T(self.TITLE.replace(": ", ":\n"), size=49, font=TITLE_FONT, line_spacing=0.9)
        title.move_to([-0.12, 0.92, 0])
        self.add(view(), eye(), focus, surprise, title)
        self.play(focus.animate.shift(RIGHT * 0.36 + DOWN * 0.12), run_time=self.narration_s, rate_func=linear)


class S02ToyBin(SpokenScene):
    def construct(self):
        focus, surprise = hook_world(HOOK_END + RIGHT * 0.36 + DOWN * 0.12)
        toys = toy_bin()
        self.add(view(), eye(), focus, surprise)
        self.at("start with what", lead=0)
        self.play(FadeOut(focus, surprise), run_time=0.44)
        self.play(FadeIn(toys[0], toys[2]), run_time=0.88)
        self.at("look into a crowded", lead=0.56)
        self.play(FadeIn(toys[1], toys[3]), run_time=0.92)
        name = heading("crowded toy bin")
        self.play(FadeIn(name), run_time=0.53)
        self.at("even so", lead=0.49)
        spotlight = ring([-0.82, -0.36, 0], 8.30, 3.92).set_z_index(-1)
        self.play(FadeIn(spotlight), run_time=0.72)
        self.play(
            Transform(spotlight, ring([-3.05, -0.82, 0], 3.80, 2.80)),
            run_time=2.63,
        )
        self.at("hunting one red block")
        self.play(Transform(spotlight, ring(TOY_RED, 2.20)), run_time=1.25)
        self.at("locks your mind")
        self.play(swap(name, heading("one job: red block", GOLD), run_time=0.72))
        self.finish()


class S03SelectiveAttention(SpokenScene):
    def construct(self):
        toys = toy_bin()
        # Keep the shapes legible as the focus sweeps past them.
        focus = ring(TOY_RED, 2.20).set_z_index(-1)
        before = heading("one job: red block", GOLD)
        term = heading("selective attention", GOLD)
        self.add(view(), eye(), toys, focus, before)
        self.at("focusing on one", lead=0)
        self.play(Transform(focus, ring(TOY_RED, 2.52)), run_time=1.16)
        self.at("while filtering out")
        self.play(Transform(focus, ring(TOY_RED, 2.16)), run_time=1.28)
        self.at("is called selective")
        self.play(swap(before, term, run_time=0.70))
        self.at("it works with sound", lead=1.06)
        voice = friend_wave()
        chatter = VGroup(
            sound_wave([-3.87, 0.67, 0], (0.33, 0.66, 1.04, 0.71, 0.34), GREY, 1.92),
            sound_wave([3.57, 0.62, 0], (0.48, 0.87, 1.28, 0.85, 0.48), GREY, 2.10),
        )
        self.play(
            FadeOut(toys, term),
            FadeIn(VGroup(voice, chatter)),
            Transform(focus, ring([0, 0.05, 0], 11.40, 4.45)),
            run_time=1.42,
        )
        self.at("listening to one friend")
        friend = heading("one friend", BLUE)
        self.play(FadeIn(friend), Transform(focus, ring(FRIEND, 5.30, 3.22)), run_time=1.35)
        self.at("lets chatter fade")
        self.play(
            chatter.animate.set_opacity(0.34),
            Transform(focus, ring(FRIEND, 2.80, 2.70)),
            run_time=1.62,
        )
        self.at("even with many sites")
        self.play(
            FadeOut(voice, chatter, friend),
            Transform(focus, view_spotlight()),
            run_time=1.20,
        )
        self.play(FadeIn(toys), run_time=0.44)
        self.at("attention can zoom")
        self.play(Transform(focus, ring(TOY_RED, 2.20)), run_time=2.08)
        self.finish()


class S04PredictGorilla(SpokenScene):
    def construct(self):
        sight, toys, focus = eye(), toy_bin(), ring(TOY_RED, 2.20)
        players = court()
        ball = basketball([BALL_LEFT, BALL_Y, 0])
        self.add(view(), sight, toys, focus)
        self.at("now test how", lead=0)
        self.play(FadeOut(sight, toys, focus), FadeIn(players), run_time=1.24)
        self.at("picture adults", lead=0.72)
        self.play(FadeIn(ball), run_time=0.46)
        self.at("whose only job")
        passes(self, players, ball, 3, 4.92)
        self.at("while they count")
        visitor = gorilla()
        entrance = FadeIn(visitor, shift=RIGHT * 1.23)
        pass_ball(self, players, ball, 1.47, entrance)
        self.at("in a gorilla suit", lead=0.72)
        passes(self, players, ball, 2, 2.52)
        self.at("will every counter")
        self.play(FadeIn(prediction()), run_time=0.62)
        passes(self, players, ball, 2, 4.26)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(view(), court(), basketball([BALL_LEFT, BALL_Y, 0]), gorilla(), prediction())
        check = Checker(self)
        check.sample()
        self.wait(float(os.environ["KX_DURATION"]))
        check.flush()


class S06RevealStudy(SpokenScene):
    def construct(self):
        ball, visitor = basketball([BALL_LEFT, BALL_Y, 0]), gorilla()
        players = court()
        answer = heading("many adults missed it", GOLD)
        study = heading("Simons & Chabris, 1999")
        self.add(view(), players, ball, visitor, answer)
        self.at("many adults missed it", lead=0)
        passes(self, players, ball, 1, 2.14)
        self.at("in 1999")
        self.play(swap(answer, study, run_time=0.71))
        self.at("simons and chabris")
        passes(self, players, ball, 3, 4.66)
        self.at("many counters missed")
        passes(self, players, ball, 2, 4.47)
        self.at("later studies replicated")
        ripple = panel_outline().scale(0.87).set_stroke(WHITE, width=5, opacity=0.64)
        ripple.set_z_index(-1)
        self.add(ripple)
        self.play(ripple.animate.scale(1.13).set_stroke(opacity=0), run_time=2.58)
        self.remove(ripple)
        self.at("your eyes see")
        self.play(FadeOut(study), run_time=0.48)
        self.at("but attention picks")
        rim = ball[-1]
        self.play(rim.animate.scale(1.60), run_time=0.55)
        self.play(rim.animate.scale(1 / 1.60), run_time=0.75)
        self.finish()


class S07ChangeBlindness(SpokenScene):
    def construct(self):
        players, ball, visitor = court(), basketball([BALL_LEFT, BALL_Y, 0]), gorilla()
        book, frame, art = classroom("circle")
        spot = ring(BOOK, 1.72, 1.97)
        title = heading("change blindness", PURPLE)
        self.add(view(), players, ball, visitor)
        self.at("the same filter", lead=0)
        self.play(FadeOut(players, ball, visitor), FadeIn(VGroup(eye(), book, frame, art)), run_time=1.72)
        self.at("something shifts between")
        self.play(FadeIn(spot), run_time=0.72)
        self.at("missing a clear")
        triangle = classroom_picture("triangle")[1]
        self.play(swap(art, triangle, run_time=0.42))
        self.at("while focused on")
        self.play(Transform(spot, ring(BOOK, 1.77, 2.02)), run_time=0.99)
        self.at("is called change")
        self.play(FadeIn(title), run_time=0.54)
        self.at("missing the switch")
        circle = classroom_picture("circle")[1]
        self.play(swap(triangle, circle, run_time=0.39))
        self.at("both views are clear")
        triangle = classroom_picture("triangle")[1]
        self.play(swap(circle, triangle, run_time=0.39))
        self.at("searching for a book")
        self.play(Transform(spot, ring(BOOK, 1.72, 1.97)), FadeOut(title), run_time=0.80)
        self.at("a swapped wall picture")
        self.play(FadeIn(picture_label(frame)), run_time=0.52)
        self.finish()


class S08SwitchingJobs(SpokenScene):
    def construct(self):
        book, frame, triangle = classroom("triangle")
        spot = ring(BOOK, 1.72, 1.97).set_z_index(-1)
        old_label = picture_label(frame)
        switching = heading("switch job, shift focus", GOLD)
        often = heading("often, not every time")
        self.add(view(), eye(), book, frame, triangle, spot, old_label)
        self.at("because attention follows", lead=0)
        self.play(FadeOut(old_label), Transform(spot, ring(BOOK, 2.35, 2.48)), run_time=1.33)
        self.at("switching jobs changes")
        self.play(FadeIn(switching), run_time=0.52)
        self.play(Transform(spot, view_spotlight()), run_time=1.31)
        self.at("one narrow job", lead=0.65)
        self.play(Transform(spot, ring(BOOK, 1.72, 1.97)), run_time=2.10)
        self.at("a new job shifts", lead=0.51)
        self.play(Transform(spot, picture_spotlight()), run_time=2.69)
        self.at("still change blindness")
        self.play(
            Transform(spot, ring(BOOK, 1.72, 1.97)),
            swap(switching, often, run_time=0.77),
            run_time=1.13,
        )
        self.at("often not every", lead=0.49)
        circle = classroom_picture("circle")[1]
        self.play(swap(triangle, circle, run_time=0.37))
        self.at("not every time")
        triangle = classroom_picture("triangle")[1]
        self.play(swap(circle, triangle, run_time=0.37))
        self.at("some people notice")
        self.play(Transform(spot, picture_spotlight()), run_time=1.18)
        self.finish()


class S09HomeDemo(SpokenScene):
    def construct(self):
        book, wall, art = classroom("triangle")
        spot = picture_spotlight()
        old = VGroup(book, wall, art, spot, heading("often, not every time"))
        self.add(view(), eye(), old)
        stack = card_stack(3)
        face = card_face(MAIN_DECK[0])
        self.at("try this with", lead=0)
        self.play(FadeOut(old), FadeIn(stack), run_time=0.70)
        self.play(FadeIn(face), run_time=0.62)

        self.at("washable markers")
        blue = card_focus("blue")
        count = heading(ROUND_LABELS[0], GOLD)
        self.play(FadeIn(blue, count), run_time=0.55)
        self.at("your child counts", lead=0.52)
        face = flip(self, face, MAIN_DECK[1], 1.00)
        face = flip(self, face, MAIN_DECK[2], 1.00)

        self.at("then watches the")
        watch = heading(ROUND_LABELS[1], GOLD)
        self.play(
            swap(count, watch, run_time=0.62),
            Transform(blue, card_focus("watch")),
            run_time=0.62,
        )
        for marks in MAIN_DECK:
            face = flip(self, face, marks, 1.00)

        self.at("next they build")
        short = card_stack(1)
        swap_roles = heading(ROUND_LABELS[2], GOLD)
        self.play(
            ReplacementTransform(stack, short),
            Transform(blue, card_focus("orange")),
            swap(watch, swap_roles, run_time=0.87),
            run_time=0.87,
        )
        for marks in SHORT_DECK:
            face = flip(self, face, marks, 1.04, direction=-1)

        self.at("a second look")
        self.play(Transform(blue, card_focus("watch")), run_time=0.84)
        face = flip(self, face, SHORT_DECK[0], 1.12, direction=-1)
        self.at("this is a home")
        label = caption("home demonstration", size=30, color=TEXT, y=-3.29)
        label.align_to([-6.10, 0, 0], LEFT)
        self.play(FadeOut(swap_roles), FadeIn(label), run_time=0.59)
        face = flip(self, face, SHORT_DECK[1], 1.25, direction=-1)
        flip(self, face, SHORT_DECK[0], 1.25, direction=-1)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        face = card_face(SHORT_DECK[0])
        spot = card_focus("watch")
        self.add(view(), eye(), card_stack(1), face, spot)
        self.at("many sites can", lead=0)
        face = flip(self, face, SHORT_DECK[1], 1.08, direction=-1)
        self.at("yet a busy mind")
        self.play(Transform(spot, card_focus("blue")), run_time=0.91)
        self.at("tracks only part")
        face = flip(self, face, SHORT_DECK[0], 1.14, direction=-1)
        self.at("what you notice")
        self.play(Transform(spot, card_focus("watch")), run_time=0.80)
        self.at("the job guiding")
        self.play(Transform(spot, card_focus("blue")), run_time=1.86)
        self.at("flip the deck below")
        self.play(Transform(spot, card_focus("watch")), run_time=0.80)
        for marks in (SHORT_DECK[1], SHORT_DECK[0], SHORT_DECK[1]):
            face = flip(self, face, marks, 1.25, direction=-1)
        self.finish()


class S11End(EndCard):
    LINE = "Your eyes see many things, but attention picks what you notice."
