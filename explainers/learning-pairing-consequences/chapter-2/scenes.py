"""Chapter 2: read the direction of a choice, then sort what changed."""

import importlib.util

from bp_parts import *
from bp_style import EndCard


chapter_one_spec = importlib.util.spec_from_file_location(
    "learning_by_pairing_chapter_one", Path(__file__).resolve().parents[1] / "scenes.py"
)
chapter_one = importlib.util.module_from_spec(chapter_one_spec)
chapter_one_spec.loader.exec_module(chapter_one)


# COLOR MAP: BLUE cue; TEAL reaction/choice; GREEN increase/reinforcement;
# RED decrease/punishment; GOLD addition; PURPLE removal; WHITE timeline/brain hub.
PURPLE = "#A888E0"
PANEL = chapter_one.SLATE
SLOT = "#343F55"
ORANGE = chapter_one.ORANGE
TIMELINE_Y = 1.08
CHOICE_X = -0.64
OUTCOME_X = 1.62
OBJECT_Y = -0.94
METER_X = 5.44
GRID_LEFT, GRID_MID, GRID_RIGHT = -3.6, 1.25, 6.1
GRID_BOTTOM, GRID_DIVIDE, GRID_TOP = -2.94, -0.39, 2.16


def pt(x, y):
    return np.array([x, y, 0.0])


def panel(w, h, x, y, fill=PANEL, edge=chapter_one.DIM_RAIL, opacity=1):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.24, stroke_color=edge,
        stroke_width=2, fill_color=fill, fill_opacity=opacity,
    ).move_to(pt(x, y))


def label(words, x, y, color=TEXT, size=30):
    return T(words, size, color, weight="SEMIBOLD").move_to(pt(x, y))


def outline(points, color=TEXT, width=4, closed=False):
    shape = VMobject(stroke_color=color, stroke_width=width)
    coords = [pt(x, y) for x, y in points]
    shape.set_points_as_corners(coords + ([coords[0]] if closed else []))
    return shape


def timeline():
    """The white before/after timeline and its fixed chapter landmarks."""
    backdrop = panel(12.65, 4.48, 0, -0.54).set_z_index(-2)
    before = Line(pt(-5.94, TIMELINE_Y), pt(CHOICE_X, TIMELINE_Y), color=TEXT, stroke_width=5)
    before.set_stroke(opacity=0.42)
    after = Arrow(pt(CHOICE_X, TIMELINE_Y), pt(5.99, TIMELINE_Y), buff=0,
                  color=TEXT, stroke_width=5, tip_length=0.19)
    center = Line(pt(CHOICE_X, 0.86), pt(CHOICE_X, 1.3), color=TEAL, stroke_width=5)
    heads = VGroup(label("before", -3.5, 1.96), label("after", 2.49, 1.96))
    return VGroup(backdrop, before, after, center, heads)


def interval(x0, x1, y, color, h=0.27):
    return Rectangle(width=x1 - x0, height=h, fill_color=color, fill_opacity=1,
                     stroke_width=0).move_to(pt((x0 + x1) / 2, y))


def cursor(x, color=TEXT):
    return Dot(pt(x, TIMELINE_Y), radius=0.105, color=color, stroke_width=0)


def tag():
    return chapter_one.schematic()


def likelihood_bar(level=0.42, title="choice likelihood"):
    """A qualitative teal fill, with no numerical scale."""
    bottom, h = -2.23, 2.78
    track = panel(1.42, 3.08, METER_X, -0.84, fill=BG, edge=TEAL)

    def fill(value):
        return RoundedRectangle(
            corner_radius=0.15, width=1.13, height=h * value, stroke_width=0,
            fill_color=TEAL, fill_opacity=1,
        ).move_to(pt(METER_X, bottom + h * value / 2))

    bar = fill(level)
    name = label(title, 4.96, 1.96, TEAL)
    return track, bar, name, fill


def choice_slot(text="choice"):
    return boxed_label(text, TEAL, size=30, box=(1.58, 0.53), pad=0.13,
                       min_size=28).move_to(pt(CHOICE_X, 2.07))


def outcome_slot():
    return panel(2.32, 1.96, OUTCOME_X, OBJECT_Y, fill=SLOT)


def earmuffs():
    band = Arc(radius=0.86, start_angle=0, angle=PI, color=TEXT, stroke_width=10)
    cups = VGroup(*[
        panel(0.43, 0.88, x, -0.2, fill=PURPLE, edge=WHITE)
        for x in (-0.86, 0.86)
    ])
    return VGroup(band, cups).move_to(ORIGIN)


def sound_waves(x, y, color=BLUE):
    return VGroup(*[
        Arc(radius=r, start_angle=-0.64, angle=1.28, arc_center=pt(x - 0.95, y),
            color=color, stroke_width=5)
        for r in (0.99, 1.25, 1.51)
    ])


def stance():
    head = Circle(0.2, color=TEXT, stroke_width=5).move_to(pt(-0.23, 0.78))
    body = outline([(-0.23, 0.52), (-0.44, -0.05), (0.12, -0.3), (0.36, -0.79),
                    (0.65, -0.79)], TEAL, 6)
    leg = outline([(-0.44, -0.05), (-0.83, -0.35), (-0.78, -0.79), (-1.06, -0.79)], TEAL, 6)
    arms = outline([(-0.26, 0.43), (0.22, 0.23), (0.53, 0.59)], TEXT, 5)
    ball = Circle(0.21, color=ORANGE, stroke_width=4, fill_opacity=0.32).move_to(pt(0.68, 0.71))
    return VGroup(head, body, leg, arms, ball)


def hoop():
    board = outline([(0.62, 0.18), (0.62, 0.82), (0.85, 0.82), (0.85, 0.18)], TEXT, closed=True)
    rim = Ellipse(width=1.25, height=0.27, color=TEXT, stroke_width=5).shift(UP * 0.18)
    mesh = VGroup(outline([(-0.6, 0.15), (-0.37, -0.59), (0.35, -0.59),
                            (0.58, 0.15)], TEXT), *[
        Line(pt(x, 0.11), pt(x * 0.55, -0.57), color=TEXT, stroke_width=2)
        for x in (-0.28, 0, 0.28)
    ])
    return VGroup(board, mesh, rim)


def directions():
    up = Arrow(pt(3.98, -2.15), pt(3.98, -0.17), color=GREEN, buff=0,
               stroke_width=11, tip_length=0.28)
    down = Arrow(pt(5.34, -0.17), pt(5.34, -2.15), color=RED, buff=0,
                 stroke_width=11, tip_length=0.28)
    top = label("Reinforcement ↑", 4.66, 0.31, GREEN, 28)
    bottom = label("Punishment ↓", 4.66, -2.5, RED, 28)
    return up, down, top, bottom


def sign(positive=True):
    color = GOLD if positive else PURPLE
    disk = Circle(radius=0.42, fill_color=color, fill_opacity=0.26, color=color, stroke_width=4)
    mark = VGroup(Line(LEFT * 0.19, RIGHT * 0.19, color=color, stroke_width=6))
    if positive:
        mark.add(Line(DOWN * 0.19, UP * 0.19, color=color, stroke_width=6))
    return VGroup(disk, mark)


def sort_grid():
    """Both axes stay fixed across the examples, the question and its reveal."""
    colors = ("#273C34", "#283A40", "#3C3038", "#352F49")
    cell_w = GRID_MID - GRID_LEFT
    cell_h = GRID_TOP - GRID_DIVIDE
    xs = ((GRID_LEFT + GRID_MID) / 2, (GRID_MID + GRID_RIGHT) / 2)
    ys = ((GRID_DIVIDE + GRID_TOP) / 2, (GRID_BOTTOM + GRID_DIVIDE) / 2)
    cells = [
        Rectangle(width=cell_w, height=cell_h, stroke_width=0, fill_color=color, fill_opacity=1)
        .move_to(pt(x, y)) for color, (x, y) in zip(colors, [(x, y) for y in ys for x in xs])
    ]
    frame = Rectangle(width=2 * cell_w, height=2 * cell_h, color=TEXT, stroke_width=3)
    frame.move_to(pt(GRID_MID, GRID_DIVIDE))
    across = Line(pt(GRID_LEFT, GRID_DIVIDE), pt(GRID_RIGHT, GRID_DIVIDE), color=TEXT, stroke_width=3)
    split = Line(pt(GRID_MID, GRID_BOTTOM), pt(GRID_MID, GRID_TOP), color=TEXT, stroke_width=3)
    headings = VGroup(
        label("+ Adds (positive)", xs[0], 2.68, GOLD),
        label("− Removes (negative)", xs[1], 2.68, PURPLE),
        T("Choice goes\nup", 28, GREEN, line_spacing=0.75, weight="SEMIBOLD").move_to(pt(-5.12, ys[0])),
        T("Choice goes\ndown", 28, RED, line_spacing=0.75, weight="SEMIBOLD").move_to(pt(-5.12, ys[1])),
    )
    VGroup(frame, across, split).set_z_index(1)
    return VGroup(*cells, frame, across, split, headings)


def cell_point(column, row):
    return pt((-1.175, 3.675)[column], (0.885, -1.665)[row])


def prediction():
    return question_card("Which cell and why?", y=3.38, size=37, color=TEXT).move_to(pt(0.8, 3.38))


def question_band(color="#465571"):
    return panel(5.95, 0.69, 0.8, 3.38, fill=color, edge=color).set_z_index(-1)


def star():
    return Star(n=5, outer_radius=0.53, inner_radius=0.24, color=GOLD,
                stroke_width=3, fill_color=GOLD, fill_opacity=0.85)


def broom():
    handle = Line(pt(-0.22, -0.12), pt(0.45, 0.78), color=TEXT, stroke_width=9)
    brush = Polygon(pt(-0.41, 0.06), pt(-0.08, -0.15), pt(-0.23, -0.67), pt(-0.86, -0.25),
                    color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.48)
    # Keep the bristle tips just above the slanted lower edge of the brush.
    bristles = VGroup(*[
        Line(pt(x, -0.16), pt(x - 0.15, -0.255 - (2 / 3) * (x + 0.62)),
             color=TEXT, stroke_width=2)
        for x in (-0.62, -0.46, -0.3)
    ])
    return VGroup(handle, brush, bristles).move_to(ORIGIN)


def timer():
    face = Circle(radius=0.56, color=PURPLE, stroke_width=5, fill_color=PURPLE, fill_opacity=0.22)
    crown = Line(pt(-0.15, 0.67), pt(0.15, 0.67), color=PURPLE, stroke_width=6)
    pause = VGroup(*[Line(pt(x, -0.19), pt(x, 0.19), color=TEXT, stroke_width=8) for x in (-0.13, 0.13)])
    return VGroup(face, crown, pause).move_to(ORIGIN)


def example(icon, words, column, row):
    center = cell_point(column, row)
    return (icon.move_to(center + UP * 0.26),
            label(words, center[0], center[1] - 0.73, size=29))


def row_outline(row):
    y = cell_point(0, row)[1]
    return RoundedRectangle(width=9.35, height=2.22, corner_radius=0.13,
                            color=(GREEN, RED)[row], stroke_width=6).move_to(pt(GRID_MID, y))


def basketball_world():
    player = stance().move_to(pt(CHOICE_X, OBJECT_Y))
    basket = hoop().move_to(pt(2.25, OBJECT_Y))
    ball = player[-1]
    player.remove(ball)
    return player, basket, ball


class S00LinkAndHook(SpokenScene):
    def construct(self):
        prior_rail, prior_labels = chapter_one.before_after()
        prior_y = chapter_one.TRACK_Y
        prior_cursor = chapter_one.marker(5.68, prior_y, TEAL)
        prior_emphasis = chapter_one.active_half(0.25, 5.72, color=TEAL)
        dog = VGroup(chapter_one.dog_head(), chapter_one.brain()).scale(0.72, about_point=ORIGIN)
        dog.shift(LEFT * 1.82)
        for shape in dog.family_members_with_points():
            shape.set_fill(opacity=shape.get_fill_opacity() * 0.7, family=False)
            shape.set_stroke(opacity=shape.get_stroke_opacity() * 0.7, family=False)
        saliva, reaction = chapter_one.meter(pt(METER_X, -0.84), height=3.08, width=1.42, level=0.16)
        saliva_name = label("saliva reaction", 4.96, 0.94, TEAL)

        muffs = earmuffs().move_to(pt(OUTCOME_X, OBJECT_Y))
        incoming = sound_waves(-0.35, OBJECT_Y)
        outgoing = sound_waves(3.14, OBJECT_Y).set_stroke(opacity=0.82)
        q = label("Why wear them more?", 0.62, 3.49, TEXT, 38)
        self.add(prior_rail, prior_labels, prior_emphasis, prior_cursor, dog,
                 muffs, incoming, outgoing, q, saliva, saliva_name, tag())

        self.at("crinkle")
        noise = chapter_one.event("cue", -3.62, prior_y)
        self.play(FadeIn(noise), FadeOut(prior_emphasis),
                  prior_cursor.animate.move_to(pt(-3.62, prior_y)), run_time=0.72)
        self.at("dog drool")
        self.play(reaction.animate.set_value(0.59), run_time=0.87)
        self.at("wear earmuffs", lead=0.42)
        self.play(FadeOut(outgoing, shift=LEFT * 0.24), FadeOut(noise),
                  prior_cursor.animate.move_to(pt(OUTCOME_X, prior_y)), run_time=0.74)

        rail = timeline()
        position = cursor(OUTCOME_X)
        track, bar, name, fill = likelihood_bar(0.31)
        self.play(FadeOut(VGroup(prior_rail, prior_labels, prior_cursor, dog, saliva, saliva_name, q)),
                  run_time=0.34)
        self.play(FadeIn(rail), FadeIn(position), FadeIn(track), FadeIn(bar), FadeIn(name),
                  run_time=0.39)

        player, basket, ball = basketball_world()
        self.at("player tries")
        self.play(FadeOut(muffs), FadeOut(incoming), FadeIn(player), FadeIn(ball),
                  position.animate.move_to(pt(CHOICE_X, TIMELINE_Y)), run_time=0.86)
        self.at("hears a swish", lead=0.5)
        self.play(FadeIn(basket), run_time=0.34)
        path = ArcBetweenPoints(ball.get_center(), basket.get_center() + UP * 0.26, angle=-0.86)
        self.play(MoveAlongPath(ball, path), run_time=0.79)
        self.at("and repeats", lead=0)
        self.play(FadeOut(ball, shift=DOWN * 0.66), Transform(bar, fill(0.72)), run_time=1.25)
        self.at("right after a choice")
        elapsed_link = interval(CHOICE_X, 2.25, TIMELINE_Y - 0.055, TEAL)
        self.play(position.animate.move_to(pt(2.25, TIMELINE_Y)),
                  GrowFromEdge(elapsed_link, LEFT), run_time=1.48)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Learning by Pairing and Consequences"
    TITLE = "How Consequences Shape Choices"

    def construct(self):
        track, bar, name, _ = likelihood_bar(0.72)
        position = cursor(2.25)
        elapsed_link = interval(CHOICE_X, 2.25, TIMELINE_Y - 0.055, TEAL)
        player, basket, _ = basketball_world()
        self.add(timeline(), elapsed_link, player, basket, track, bar, name, tag(), position)
        title = T(self.TITLE, 44, TEXT, font=TITLE_FONT).move_to(pt(0, 3.32))
        lesson = label(self.LESSON, 0, 2.62, TEXT, 28)
        self.play(FadeIn(title), FadeIn(lesson),
                  position.animate.move_to(pt(4.43, TIMELINE_Y)), run_time=self.beat(0.3))
        self.wait(self.beat(0.7))


class S02Consequences(SpokenScene):
    def construct(self):
        rail = timeline()
        choice, slot = choice_slot(), outcome_slot()
        position = cursor(CHOICE_X)
        track, bar, name, fill = likelihood_bar(0.46)
        outcome = label("outcome", OUTCOME_X, OBJECT_Y, TEXT)
        link = label("Learning by consequences", 0, 3.18, TEXT, 39)
        self.add(rail, tag(), position, choice, slot, track, bar, name)

        self.at("an outcome")
        self.play(position.animate.move_to(pt(OUTCOME_X, TIMELINE_Y)),
                  FadeIn(outcome), slot.animate.set_fill("#4D6174"), run_time=1.43)
        self.at("more or less likely")
        self.play(Transform(bar, fill(0.89)), run_time=0.59)
        self.play(Transform(bar, fill(0.14)), run_time=0.67)
        self.at("that process", lead=0.08)
        self.play(Transform(bar, fill(0.46)), run_time=0.76)
        self.at("learning by consequences")
        self.play(FadeIn(link), run_time=0.65)

        prompt = label("First, check direction", 0, 3.18, TEAL, 39)
        self.at("sort any consequence")
        self.play(swap(link, prompt, 1.09))
        up, down, top, bottom = directions()
        self.at("checking direction first")
        self.play(FadeOut(track), FadeOut(bar), FadeOut(name),
                  GrowArrow(up), GrowArrow(down), slot.animate.set_fill(SLOT), run_time=1.32)
        token_up = Dot(pt(3.98, -1.18), radius=0.15, color=TEAL)
        token_down = Dot(pt(5.34, -1.18), radius=0.15, color=TEAL)
        up_card = panel(1.14, 2.2, 3.98, -1.15, fill="#4A6D53", edge=GREEN).set_z_index(-1)
        down_card = panel(1.14, 2.2, 5.34, -1.15, fill="#683E48", edge=RED).set_z_index(-1)
        self.at("reinforcement")
        self.play(FadeIn(top), FadeIn(token_up), FadeIn(up_card), run_time=0.62)
        self.at("more likely next time")
        self.play(token_up.animate.move_to(pt(3.98, -0.32)), run_time=1.02)
        self.at("punishment")
        self.play(FadeOut(token_up), FadeOut(up_card), FadeIn(bottom), FadeIn(token_down),
                  FadeIn(down_card), run_time=0.68)
        self.play(token_down.animate.move_to(pt(5.34, -1.98)), run_time=0.78)
        self.play(FadeOut(token_down), FadeOut(prompt), FadeOut(down_card), run_time=0.53)
        self.finish()


class S03PositiveNegative(SpokenScene):
    def construct(self):
        slot = outcome_slot()
        outcome = label("outcome", OUTCOME_X, OBJECT_Y)
        self.add(timeline(), cursor(OUTCOME_X), choice_slot(), slot, outcome, *directions(), tag())
        question = label("Then, check what changed", 0, 3.18, TEXT, 39)
        plus = sign().move_to(pt(-0.8, OBJECT_Y))
        minus = sign(False).move_to(pt(OUTCOME_X, OBJECT_Y))
        added = label("Positive adds", -2.55, -0.23, GOLD, 34)
        removed = label("Negative removes", -2.94, -1.53, PURPLE, 34)
        self.at("ask what")
        self.play(FadeIn(question), run_time=0.65)
        self.at("add something", lead=0.65)
        self.play(FadeOut(outcome), run_time=0.28)
        self.play(FadeIn(plus, shift=RIGHT * 0.42), run_time=0.27)
        self.play(plus.animate.move_to(minus), slot.animate.set_fill("#5D5037"), run_time=0.54)
        self.at("remove something", lead=0.06)
        self.play(FadeOut(plus), run_time=0.22)
        self.play(FadeIn(minus), slot.animate.set_fill("#554269"), run_time=0.26)
        self.play(minus.animate.move_to(pt(-0.25, -1.53)), slot.animate.set_fill(SLOT),
                  run_time=0.86)

        self.at("positive means")
        self.play(FadeIn(added), FadeIn(plus.move_to(pt(-0.25, -0.23))), run_time=0.79)
        self.at("negative means")
        self.play(FadeIn(removed), minus.animate.set_fill(opacity=0.36), run_time=0.72)
        self.at("never good or bad")
        crossed = label("good / bad", OUTCOME_X, OBJECT_Y, TEXT, 28)
        strike = Line(crossed.get_left() + LEFT * 0.07, crossed.get_right() + RIGHT * 0.07,
                      color=RED, stroke_width=4)
        strike.layout_ok = "covered"  # Intentional strike-through of “good / bad”.
        self.play(FadeIn(crossed), run_time=0.31)
        self.play(Create(strike), run_time=0.51)
        self.play(FadeOut(crossed), FadeOut(strike), run_time=0.48)
        self.finish()


class S04ThreeCorners(SpokenScene):
    def construct(self):
        grid = sort_grid()
        rail = timeline()
        axis = rail[2]
        up, down, top, bottom = directions()
        old = VGroup(rail[0], rail[1], rail[3], rail[4], cursor(OUTCOME_X),
                     choice_slot(), outcome_slot(), top, bottom,
                     sign().move_to(pt(-0.25, -0.23)), sign(False).move_to(pt(-0.25, -1.53)),
                     label("Positive adds", -2.55, -0.23, GOLD, 34),
                     label("Negative removes", -2.94, -1.53, PURPLE, 34),
                     label("Then, check what changed", 0, 3.18, TEXT, 39))
        self.add(old, axis, up, down, tag())
        self.at("place both questions")
        self.play(FadeOut(old), FadeOut(down), run_time=0.65)
        self.play(ReplacementTransform(axis, grid[5]), ReplacementTransform(up, grid[6]),
                  FadeIn(grid[:4]), Create(grid[4]), run_time=1.23)
        self.play(FadeIn(grid[7]), run_time=0.65)

        reward, math = example(star(), "Checking math", 0, 0)
        self.at("a star after")
        self.play(GrowFromCenter(reward), run_time=0.63)
        self.at("checking math")
        self.play(FadeIn(math), run_time=0.46)
        up_row = row_outline(0)
        self.at("makes checking more likely")
        self.play(Create(up_row), run_time=1.03)
        self.at("adding the star")
        self.play(grid[7][0].animate.set_color(WHITE), run_time=0.58)
        math_type = label("Positive reinforcement", cell_point(0, 0)[0], cell_point(0, 0)[1] - 0.73, GREEN, 28)
        self.at("positive reinforcement")
        self.play(swap(math, math_type, 0.81))

        clean, paint = example(broom(), "Leaving paint out", 0, 1)
        self.at("adding cleanup")
        self.play(FadeOut(reward), FadeOut(math_type), FadeOut(up_row),
                  grid[7][0].animate.set_color(GOLD), run_time=0.48)
        self.play(GrowFromCenter(clean), run_time=0.65)
        self.at("leaving paint out")
        self.play(FadeIn(paint), run_time=0.62)
        down_row = row_outline(1)
        self.at("choice less likely")
        self.play(Create(down_row), run_time=0.98)
        paint_type = label("Positive punishment", cell_point(0, 1)[0], cell_point(0, 1)[1] - 0.73, RED, 28)
        self.at("that's positive punishment")
        self.play(grid[7][0].animate.set_color(WHITE), swap(paint, paint_type, 0.86))

        game, chores = example(timer(), "Skipping chores", 1, 1)
        self.at("losing game time")
        self.play(FadeOut(clean), FadeOut(paint_type), grid[7][0].animate.set_color(GOLD), run_time=0.49)
        self.play(GrowFromCenter(game), run_time=0.61)
        self.at("skipping chores")
        self.play(FadeIn(chores), run_time=0.62)
        self.at("chores makes that choice", lead=-1.4)
        self.play(down_row.animate.set_stroke(width=9), run_time=0.74)
        game_type = label("Negative punishment", cell_point(1, 1)[0], cell_point(1, 1)[1] - 0.73, RED, 28)
        self.at("that's negative punishment")
        self.play(grid[7][1].animate.set_color(WHITE), swap(chores, game_type, 0.82))
        self.wait(1.1)
        self.play(FadeOut(game), FadeOut(game_type), FadeOut(down_row),
                  grid[7][1].animate.set_color(PURPLE), run_time=0.67)
        self.finish()


def headset_world():
    stage = panel(12.65, 4.48, 0, -0.54)
    muffs = earmuffs().scale(1.62).move_to(pt(-0.4, -0.47))
    incoming = sound_waves(-3.53, -0.47).scale(1.7)
    outgoing = sound_waves(1.63, -0.47).scale(1.46)
    return stage, muffs, incoming, outgoing


class S05Predict(SpokenScene):
    def construct(self):
        grid, q = sort_grid(), prediction()
        self.add(grid, tag())
        heads = grid[7]
        row_keys = VGroup(
            Arrow(pt(GRID_LEFT - 0.18, 0.23), pt(GRID_LEFT - 0.18, 1.53),
                  color=GREEN, buff=0, tip_length=0.18),
            Arrow(pt(GRID_LEFT - 0.18, -1.02), pt(GRID_LEFT - 0.18, -2.32),
                  color=RED, buff=0, tip_length=0.18),
        )
        row_spot = VGroup(
            panel(2.48, 1.22, -5.12, cell_point(0, 0)[1], fill="#36574A", edge=GREEN),
            panel(2.48, 1.22, -5.12, cell_point(0, 1)[1], fill="#53353C", edge=RED),
        ).set_z_index(-1)
        column_spot = panel(9.7, 0.66, GRID_MID, 2.68, fill="#46526B").set_z_index(-1)
        self.at("more or less likely")
        self.play(FadeIn(row_spot), LaggedStart(*[GrowArrow(key) for key in row_keys], lag_ratio=0.34),
                  run_time=1.12)
        self.at("something was added")
        self.play(FadeOut(row_keys), FadeOut(row_spot), FadeIn(column_spot), heads[0].animate.set_color(WHITE),
                  heads[1].animate.set_color(WHITE), run_time=0.68)
        self.play(FadeOut(column_spot), heads[0].animate.set_color(GOLD),
                  heads[1].animate.set_color(PURPLE), run_time=0.64)
        stage, muffs, incoming, outgoing = headset_world()
        track, bar, name, fill = likelihood_bar(0.27)
        self.at("suppose earmuffs", lead=0.74)
        self.play(FadeOut(grid), run_time=0.36)
        self.play(FadeIn(stage), FadeIn(muffs), FadeIn(incoming), FadeIn(outgoing),
                  FadeIn(track), FadeIn(bar), FadeIn(name), run_time=0.75)
        self.at("block loud mower noise")
        self.play(FadeOut(outgoing, shift=LEFT * 0.38), run_time=1.12)
        self.at("wear them more often")
        self.play(Transform(bar, fill(0.81)), run_time=1.55)
        self.at("where does that example", lead=0.66)
        self.play(FadeOut(VGroup(stage, muffs, incoming, track, bar, name)), run_time=0.42)
        self.play(FadeIn(grid), run_time=0.55)
        self.at("in the grid")
        self.play(FadeIn(q), run_time=0.74)
        self.at("and why", lead=-1.04)
        self.add(question_band())
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(sort_grid(), question_band(), prediction(), tag())
        self.wait(4.5)


def earmuff_answer():
    return earmuffs().scale(0.98).move_to(cell_point(1, 0))


class S07Reveal(SpokenScene):
    def construct(self):
        grid = sort_grid()
        answer = label("Negative reinforcement", 0.8, 3.38, GREEN, 37)
        band = question_band("#334C3B")
        self.at("negative reinforcement")
        self.add(grid, band, answer, tag())

        top = row_outline(0)
        self.at("check direction first")
        self.play(Create(top), run_time=1.21)
        self.at("mix it up with punishment")
        self.play(grid[7][3].animate.set_color("#BFA3AD"), run_time=0.81)
        muffs = earmuff_answer()
        self.at("wearing earmuffs")
        self.play(FadeOut(answer), FadeOut(band), FadeIn(muffs, shift=RIGHT * 0.92), run_time=1.2)
        self.at("in the reinforcement row")
        self.play(top.animate.set_stroke(width=9), grid[7][2].animate.set_color(WHITE), run_time=0.91)

        noise = sound_waves(4.94, cell_point(1, 0)[1]).scale(1.22).set_stroke(width=8)
        self.at("blocking the noise", lead=0.43)
        self.play(FadeIn(noise), grid[1].animate.set_fill("#425C68"), run_time=0.43)
        self.play(FadeOut(noise, shift=LEFT * 0.22),
                  grid[1].animate.set_fill("#443858"), run_time=0.88)
        self.at("the negative column")
        col = SurroundingRectangle(grid[7][1], buff=0.13, color=PURPLE, stroke_width=4, corner_radius=0.13)
        self.play(Create(col), grid[1].animate.set_fill("#504567"),
                  grid[3].animate.set_fill("#503B61"), run_time=0.91)
        self.finish()


class S08PunishmentLimit(SpokenScene):
    def construct(self):
        grid = sort_grid()
        grid[1].set_fill("#504567")
        grid[3].set_fill("#503B61")
        top = row_outline(0).set_stroke(width=9)
        grid[7][2].set_color(WHITE)
        grid[7][3].set_color("#BFA3AD")
        col = SurroundingRectangle(grid[7][1], buff=0.13, color=PURPLE, stroke_width=4, corner_radius=0.13)
        muffs = earmuff_answer()
        self.add(grid, top, col, muffs, tag())

        rail = timeline()
        track, bar, name, fill = likelihood_bar(0.76)
        unwanted = label("Unwanted choice", -3.62, -0.91, TEAL, 31)
        penalty = boxed_label("Punishment", RED, size=30, box=(2.04, 0.73),
                              min_size=28).move_to(pt(OUTCOME_X, 0.23))
        self.at("punishment also")
        self.play(FadeOut(VGroup(grid[:5], grid[6:], top, col)),
                  FadeOut(muffs), FadeIn(rail[0]), run_time=0.53)
        self.play(ReplacementTransform(grid[5], rail[2]), FadeIn(rail[1]),
                  FadeIn(rail[3:]), run_time=1.0)
        self.play(FadeIn(choice_slot()), FadeIn(penalty), FadeIn(track), FadeIn(bar),
                  FadeIn(name), FadeIn(unwanted), run_time=0.78)

        self.at("lower an unwanted choice")
        self.play(Transform(bar, fill(0.13)), penalty.box.animate.set_fill("#654042", opacity=1),
                  run_time=1.74)
        blank = DashedLine(pt(-1.0, -0.91), pt(3.79, -0.91),
                           color=TEXT, stroke_width=4, dash_length=0.18)
        wonder = label("What to do?", 1.42, -1.58, TEXT, 32)
        self.at("shows what not to do")
        empty_path = panel(5.32, 1.22, 1.42, -1.26, fill=BG, edge=GREY)
        self.play(FadeIn(empty_path), Create(blank), run_time=0.86)
        self.play(FadeIn(wonder), run_time=0.55)

        travel = ArcBetweenPoints(pt(-1.65, -1.26), pt(-2.78, -2.34),
                                  angle=0.54, color=RED, stroke_width=6)
        dashed = DashedVMobject(travel, num_dashes=8)
        arrowhead = outline([(-2.81, -2.08), (-2.78, -2.34), (-2.52, -2.28)], RED, 6)
        path = VGroup(dashed, arrowhead)
        avoidance = label("Possible avoidance", -0.32, -2.41, RED, 28)
        situation = panel(5.75, 2.64, 1.42, -0.62, fill="#704E56").set_z_index(-1)
        situation.set_stroke(width=0)

        self.at("avoid the situation")
        avoidance_token = Dot(pt(-1.65, -1.26), radius=0.24, color=TEAL)
        self.play(FadeIn(situation), Create(path), FadeIn(avoidance_token), run_time=0.72)
        self.play(MoveAlongPath(avoidance_token, travel), FadeIn(avoidance), run_time=1.22)

        route = Arrow(pt(-1.66, -0.95), pt(4.46, -0.95), color=GREEN, stroke_width=7,
                      buff=0, tip_length=0.23)
        helpful = label("Helpful action", -3.62, -0.91, TEAL, 31)
        teach = label("Teaches helpful action", 1.42, -1.58, GREEN, 31)
        self.at("reinforcing a helpful action")
        self.play(FadeOut(penalty), FadeOut(path), FadeOut(avoidance), FadeOut(blank),
                  FadeOut(wonder), FadeOut(empty_path), FadeOut(situation),
                  FadeOut(avoidance_token), swap(unwanted, helpful, 0.87))
        self.play(GrowArrow(route), Transform(bar, fill(0.78)), run_time=1.32)
        self.at("what to do instead")
        self.play(FadeIn(teach), run_time=0.59)
        self.finish()


TOP_Y, BOTTOM_TRACK_Y = 1.22, -1.34
ACTION_X, IMMEDIATE_X, DELAYED_X = -2.1, -0.25, 4.77


def tracks():
    plates = VGroup(*[panel(12.64, 1.96, 0, y) for y in (TOP_Y, BOTTOM_TRACK_Y)])
    rails = VGroup(*[
        Arrow(pt(-3.06, y), pt(5.92, y), color=TEXT, stroke_width=3, buff=0,
              max_tip_length_to_length_ratio=0.035, tip_length=0.15).set_opacity(0.46)
        for y in (TOP_Y, BOTTOM_TRACK_Y)
    ])
    return plates, rails


def graph_icon():
    """A paper pictogram without a quantitative plot."""
    sheet = panel(0.86, 1.06, 0, 0, fill=BG, edge=TEAL)
    lines = VGroup(*[
        Line(pt(-0.24, y), pt(0.24, y), color=TEAL, stroke_width=2)
        for y in (-0.22, 0, 0.22)
    ])
    axes = outline([(-0.25, 0.31), (-0.25, -0.28), (0.26, -0.28)], TEXT, 3)
    return VGroup(sheet, lines, axes)


def timing_labels():
    return (label("Right away", -4.56, TOP_Y, GREEN),
            label("Days later", -4.56, BOTTOM_TRACK_Y, TEXT))


def clear_feedback():
    paper = graph_icon().move_to(pt(ACTION_X, TOP_Y))
    medal = star().scale(0.8).move_to(pt(IMMEDIATE_X, TOP_Y))
    join = Line(paper.get_right() + RIGHT * 0.05, medal.get_left() + LEFT * 0.04,
                color=GREEN, stroke_width=7)
    return paper, medal, join


def vague_feedback():
    paper = graph_icon().move_to(pt(ACTION_X, BOTTOM_TRACK_Y))
    medal = star().scale(0.8).set_opacity(0.56).move_to(pt(DELAYED_X, BOTTOM_TRACK_Y))
    gap = VGroup(*[
        Dot(pt(x, BOTTOM_TRACK_Y), radius=0.08 if i < 4 else 0.06, color=TEAL,
            fill_opacity=max(0.18, 0.94 - i * 0.075), stroke_width=0)
        for i, x in enumerate(np.linspace(-1.44, 4.05, 10))
    ])
    return paper, medal, gap


class S09Timing(SpokenScene):
    def construct(self):
        plates, rails = tracks()
        top_name, bottom_name = timing_labels()
        paper, medal, join = clear_feedback()
        later_paper, later_medal, gap = vague_feedback()
        rail = timeline()
        self.add(rail[0], rail[2], tag())

        self.at("an outcome arrives")
        self.play(ReplacementTransform(rail[0], plates), ReplacementTransform(rail[2], rails[0]),
                  Create(rails[1]), run_time=1.24)
        self.play(FadeIn(paper), FadeIn(later_paper), run_time=0.9)
        self.at("immediate praise")
        self.play(FadeIn(top_name), GrowFromCenter(medal),
                  plates[0].animate.set_fill("#345948"), run_time=0.87)
        self.at("shows clearly")
        self.play(Create(join), plates[0].animate.set_fill("#41694D"), run_time=0.97)
        self.at("vague feedback days later")
        self.play(FadeIn(bottom_name), FadeIn(later_medal, shift=RIGHT * 1.03),
                  plates[1].animate.set_fill("#453B54"), run_time=1.29)
        self.at("wide gap")
        self.play(LaggedStart(*[FadeIn(d) for d in gap], lag_ratio=0.16), run_time=1.08)
        self.at("blurring which action mattered")
        fading = [dot.animate.set_opacity(0.18) for dot in gap[3:]]
        self.play(LaggedStart(*fading, lag_ratio=0.12), run_time=1.01)
        self.finish()


TRY_X, REWARD_X = -0.57, 3.44


def try_mark():
    tile = panel(1.37, 1.32, 0, 0, fill="#29555D", edge=TEAL, opacity=1)
    mark = outline([(-0.30, -0.02), (-0.10, -0.23), (0.33, 0.27)], TEAL, 8)
    return VGroup(tile, mark)


def reward_tile(symbol=None):
    tile = panel(1.74, 1.48, 0, 0, fill="#6D5636", edge=GOLD)
    symbol = star().scale(1.16) if symbol is None else symbol
    return VGroup(tile, symbol.move_to(tile))


def reward_slot(y):
    opened = panel(1.74, 1.48, REWARD_X, y, fill=BG, edge=GREY, opacity=0)
    outline = DashedVMobject(opened, num_dashes=16)
    floor = panel(1.74, 1.48, REWARD_X, y, fill="#222237", edge=BG)
    floor.set_stroke(width=0)
    return VGroup(floor, outline)


def stream_labels():
    return (label("Consistent", -4.55, TOP_Y + 0.21, GOLD, 30),
            label("Every right try", -4.55, TOP_Y - 0.24, TEXT, 28),
            label("Unpredictable", -4.55, BOTTOM_TRACK_Y + 0.21, GOLD, 30),
            label("Gaps", -4.55, BOTTOM_TRACK_Y - 0.24, TEXT, 28))


def reward_cycle(scene, y, right_try, outcome, reward=True, seconds=1.55):
    """Replace one try–outcome pair and follow its feedback along the same rail."""
    scene.play(FadeOut(right_try), FadeOut(outcome), run_time=seconds * 0.19)
    next_try = try_mark().move_to(pt(TRY_X, y))
    next_outcome = reward_tile().move_to(pt(REWARD_X, y)) if reward else reward_slot(y)
    scene.play(FadeIn(next_try, shift=RIGHT * 1.09), run_time=seconds * 0.29)
    connection = interval(TRY_X + 0.72, REWARD_X - (0.92 if reward else 1.55),
                          y, GREEN if reward else GREY, h=0.43)
    deliver = FadeIn(next_outcome)
    scene.play(GrowFromEdge(connection, LEFT), run_time=seconds * 0.30)
    scene.play(deliver, FadeOut(connection), run_time=seconds * 0.22)
    return next_try, next_outcome


class S10Steadiness(SpokenScene):
    def construct(self):
        plates, rails = tracks()
        plates[0].set_fill("#41694D")
        plates[1].set_fill("#453B54")
        prior_top, prior_bottom = timing_labels()
        paper, medal, join = clear_feedback()
        later_paper, later_medal, gap = vague_feedback()
        for dot in gap[3:]:
            dot.set_opacity(0.18)
        self.add(plates, rails, prior_top, prior_bottom, paper, medal, join, later_paper, later_medal, gap, tag())
        names = stream_labels()
        correct = try_mark().move_to(pt(TRY_X, TOP_Y))
        consistent_reward = reward_tile().move_to(pt(REWARD_X, TOP_Y))
        self.at("steadiness shapes choices")
        self.play(FadeOut(prior_top), FadeOut(prior_bottom), FadeOut(later_paper),
                  FadeOut(later_medal), FadeOut(join), FadeOut(gap),
                  plates[0].animate.set_fill(PANEL), plates[1].animate.set_fill(PANEL),
                  ReplacementTransform(paper, correct), ReplacementTransform(medal, consistent_reward),
                  run_time=1.37)
        self.at("a consistent reward")
        self.play(FadeIn(names[0]), plates[0].animate.set_fill("#364F47"), run_time=0.56)
        self.at("follows every right try")
        self.play(FadeIn(names[1]), run_time=0.5)
        correct, consistent_reward = reward_cycle(self, TOP_Y, correct, consistent_reward, seconds=1.82)
        self.at("builds a new choice")
        correct, consistent_reward = reward_cycle(self, TOP_Y, correct, consistent_reward, seconds=1.82)
        self.at("earns an immediate reward", lead=0.86)
        correct, consistent_reward = reward_cycle(self, TOP_Y, correct, consistent_reward, seconds=1.74)
        link = interval(correct.get_right()[0] + 0.08, consistent_reward.get_left()[0] - 0.08, TOP_Y,
                        GREEN, h=0.43)
        self.at("tell which action worked")
        self.play(GrowFromEdge(link, LEFT), run_time=1.12)

        late_try = try_mark().move_to(pt(TRY_X, BOTTOM_TRACK_Y))
        a_star = reward_tile().move_to(pt(REWARD_X, BOTTOM_TRACK_Y))
        self.at("an unpredictable reward")
        self.play(FadeOut(link), FadeIn(names[2]), FadeIn(late_try), GrowFromCenter(a_star),
                  plates[0].animate.set_fill(PANEL), plates[1].animate.set_fill("#443B54"),
                  run_time=0.83)
        self.at("leaves gaps")
        self.play(FadeIn(names[3]), run_time=0.46)
        late_try, a_star = reward_cycle(self, BOTTOM_TRACK_Y, late_try, a_star, reward=False, seconds=1.43)
        self.at("which try will bring")
        reward_cycle(self, BOTTOM_TRACK_Y, late_try, a_star, seconds=1.61)
        self.finish()


def alert_bell():
    hood = ArcBetweenPoints(pt(-0.48, -0.2), pt(0.48, -0.2), angle=-2.5,
                           color=GOLD, stroke_width=6)
    lip = Line(pt(-0.51, -0.22), pt(0.51, -0.22), color=GOLD, stroke_width=5)
    clapper = Dot(pt(0, -0.38), radius=0.08, color=GOLD)
    return VGroup(hood, lip, clapper)


def game_prize():
    cup = Polygon(pt(-0.31, 0.42), pt(0.31, 0.42), pt(0.20, -0.08), pt(-0.20, -0.08),
                  color=GOLD, stroke_width=5, fill_color=GOLD, fill_opacity=0.24)
    handles = VGroup(*[
        ArcBetweenPoints(pt(0.29 * i, 0.31), pt(0.21 * i, 0.01),
                         angle=-i * 2.1, color=GOLD, stroke_width=4)
        for i in (-1, 1)
    ])
    stem = outline([(0, -0.1), (0, -0.41), (-0.22, -0.41), (0.22, -0.41)], GOLD, 5)
    return VGroup(cup, handles, stem)


def metronome():
    body = Polygon(pt(-0.52, -0.63), pt(-0.27, 0.58), pt(0.27, 0.58), pt(0.52, -0.63),
                   color=TEXT, stroke_width=4, fill_color=SLOT, fill_opacity=1)
    pivot = pt(0, -0.4)
    arm = VGroup(Line(pivot, pt(-0.19, 0.42), color=BLUE, stroke_width=10),
                 Dot(pt(-0.13, 0.2), radius=0.105, color=BLUE))
    return VGroup(body, arm), arm, pivot


class S11Handoff(SpokenScene):
    def construct(self):
        plates, rails = tracks()
        names = stream_labels()
        plates[1].set_fill("#443B54")
        top_try = try_mark().move_to(pt(TRY_X, TOP_Y))
        low_try = try_mark().move_to(pt(TRY_X, BOTTOM_TRACK_Y))
        top_reward = reward_tile().move_to(pt(REWARD_X, TOP_Y))
        arriving = reward_tile().move_to(pt(REWARD_X, BOTTOM_TRACK_Y))
        self.add(plates, rails, *names, top_try, top_reward, low_try, arriving, tag())

        self.at("app alerts")
        bell = reward_tile(alert_bell()).move_to(arriving)
        alert_trace = interval(TRY_X + 0.72, REWARD_X - 0.92, BOTTOM_TRACK_Y, GOLD, h=0.43)
        self.play(ReplacementTransform(arriving, bell), GrowFromEdge(alert_trace, LEFT), run_time=0.68)
        self.at("game prizes")
        self.play(FadeOut(bell), FadeOut(alert_trace), run_time=0.22)
        next_star = reward_tile().move_to(pt(REWARD_X, BOTTOM_TRACK_Y))
        self.play(FadeIn(next_star, shift=RIGHT * 0.4), run_time=0.35)
        prize = reward_tile(game_prize()).move_to(next_star)
        prize_trace = interval(TRY_X + 0.72, REWARD_X - 0.92, BOTTOM_TRACK_Y, GOLD, h=0.43)
        self.play(ReplacementTransform(next_star, prize), GrowFromEdge(prize_trace, LEFT), run_time=0.6)
        self.at("unpredictable times")
        self.play(FadeOut(prize_trace), run_time=0.28)
        low_try, gap = reward_cycle(self, BOTTOM_TRACK_Y, low_try, prize, reward=False, seconds=1.52)

        rail = timeline()
        where = cursor(CHOICE_X)
        choice = choice_slot()
        slot = outcome_slot()
        plus = sign().move_to(pt(OUTCOME_X - 0.51, OBJECT_Y))
        minus = sign(False).move_to(pt(OUTCOME_X + 0.51, OBJECT_Y))
        track, bar, name, fill = likelihood_bar(0.52)
        self.at("look right after")
        self.play(FadeOut(VGroup(plates, rails, *names, top_try, top_reward, low_try, gap)), run_time=0.4)
        self.play(FadeIn(rail), FadeIn(choice), FadeIn(slot), FadeIn(where), run_time=0.65)
        self.play(where.animate.move_to(pt(OUTCOME_X, TIMELINE_Y)), FadeIn(plus), FadeIn(minus),
                  FadeIn(track), FadeIn(bar), FadeIn(name), run_time=0.69)
        self.at("more or less likely")
        up = Arrow(pt(4.63, -0.73), pt(4.63, 0.29), buff=0, color=GREEN, stroke_width=7, tip_length=0.22)
        down = Arrow(pt(4.63, -1.05), pt(4.63, -2.04), buff=0, color=RED, stroke_width=7, tip_length=0.22)
        self.play(GrowArrow(up), Transform(bar, fill(0.82)), run_time=0.93)
        self.play(GrowArrow(down), Transform(bar, fill(0.23)), run_time=0.93)
        self.play(Transform(bar, fill(0.52)), run_time=0.57)

        self.at("read pavlov's records")
        self.play(FadeOut(VGroup(rail[1:], where, choice, slot, plus, minus, up, down, track, bar, name)),
                  run_time=0.59)
        device, arm, pivot = metronome()
        shift = pt(1.42, -0.73)
        device.scale(2.04, about_point=ORIGIN).shift(shift)
        pivot = pivot * 2.04 + shift
        self.play(FadeIn(device), run_time=0.52)
        self.at("a ticking sound")
        self.play(Rotate(arm, angle=-0.57, about_point=pivot), run_time=0.48)
        self.play(Rotate(arm, angle=0.57, about_point=pivot), run_time=0.48)
        self.at("a fair timing test")
        cards = VGroup(*[panel(1.25, 1.62, x, -0.86, fill="#52627C", edge=WHITE)
                         for x in (3.63, 5.19)])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.16) for c in cards], lag_ratio=0.4), run_time=0.86)
        self.finish()


class S12End(EndCard):
    LINE = "Consequences steer choices up or down by adding or removing something."
