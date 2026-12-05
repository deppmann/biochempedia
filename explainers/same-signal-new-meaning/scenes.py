"""How a Sound Becomes a Cue — schematic tabletop, viewed from the guesser's side.

Colour map: SLATE table, BLUE Circle, GOLD Star, GREY folder, TEAL bowl/tap,
PURPLE table pat, ORANGE socks, and white paper and home base.
"""

from bp_parts import *
from bp_style import EndCard

SLATE = "#303E50"
EDGE = "#202B3A"
PAPER = "#F2EEE6"
INK = "#172536"
PURPLE = "#A888E0"
ORANGE = "#F5A66E"
WOOD = "#D2A276"
ADULT = "#D89E80"
CHILD = "#EEC59A"
BOWL_AT = (-0.95, 1.88)
PAT_AT = (1.55, 0.44)
PAPERS = {"circle": (-3.64, -0.95), "star": (3.64, -0.95)}
TUCKED = (0, 0.79)
ROUNDS = (
    "Round 1: steady pairing", "Round 2: swapped pairings",
    "Round 3: mixed outcomes", "Round 4: swap roles",
)
QUESTION = "First tap: know the shape?"


def pt(x, y):
    return np.array([x, y, 0.0])


def silhouette(start, segments, fill, stroke, width=2.4, closed=True, opacity=1):
    shape = VMobject()
    shape.start_new_path(pt(*start))
    for handles in segments:
        shape.add_cubic_bezier_curve_to(*(pt(*p) for p in handles))
    if closed:
        shape.close_path()
    return shape.set_fill(fill, opacity if closed else 0).set_stroke(stroke, width)


def table_surface():
    top = Polygon(
        pt(-5.52, 2.72), pt(5.52, 2.72), pt(6.5, -2.91), pt(-6.5, -2.91),
        fill_color=SLATE, fill_opacity=1, stroke_color="#596C80", stroke_width=2.8,
    )
    edge = Polygon(
        pt(-6.5, -2.91), pt(6.5, -2.91), pt(6.34, -3.19), pt(-6.34, -3.19),
        fill_color=EDGE, fill_opacity=1, stroke_color=EDGE, stroke_width=2,
    )
    return VGroup(edge, top).set_z_index(-8)


def shape_sheet(name):
    color = BLUE if name == "circle" else GOLD
    backing = RoundedRectangle(
        width=2.96, height=2.46, corner_radius=0.12, stroke_width=0,
        fill_color=INK, fill_opacity=0.9,
    ).shift(pt(0.09, -0.09))
    sheet = RoundedRectangle(
        width=2.96, height=2.46, corner_radius=0.12, stroke_width=0,
        fill_color=PAPER, fill_opacity=1,
    )
    symbol = Circle(radius=0.69) if name == "circle" else Star(outer_radius=0.77, inner_radius=0.36)
    symbol.set_stroke("#16748D" if name == "circle" else "#815A15", 4.3)
    symbol.set_fill(color, 0.85).move_to(pt(0, -0.03))
    label = T(name.capitalize(), 30, INK, weight=BOLD).move_to(pt(0, -1.00))
    return VGroup(backing, sheet, symbol, label).move_to(pt(*PAPERS[name]))


def bowl_cartoon():
    dome = silhouette(
        (-1.12, -0.27),
        [((-0.98, 0.64), (-0.60, 0.78), (0, 0.78)),
         ((0.60, 0.78), (0.98, 0.64), (1.12, -0.27))],
        "#247C86", TEAL, 3.5,
    )
    base = Ellipse(width=2.35, height=0.26, color="#82D8DB", stroke_width=2,
                   fill_color="#1B535E", fill_opacity=1).move_to(pt(0, -0.26))
    shine = CubicBezier(pt(-0.67, 0.20), pt(-0.52, 0.59), pt(-0.23, 0.64), pt(0.10, 0.63))
    shine.set_stroke("#92E0DC", 3.3)
    return VGroup(dome, base, shine).move_to(pt(*BOWL_AT))


def spoon_cartoon():
    grip = RoundedRectangle(
        width=1.34, height=0.13, corner_radius=0.06,
        stroke_width=1.5, stroke_color="#875C42", fill_color=WOOD, fill_opacity=1,
    )
    head = Ellipse(width=0.53, height=0.27, fill_color="#E8BA86", fill_opacity=1,
                   stroke_color="#875C42", stroke_width=2).move_to(pt(0.8, 0))
    tool = VGroup(grip, head)
    tool.rotate(-9 * DEGREES).move_to(pt(-2.43, 2.57))
    return tool


def folder_cartoon():
    back = Polygon(
        pt(-1.45, 0.54), pt(1.48, 0.54), pt(0.91, 1.45), pt(-1.11, 1.45),
        fill_color="#6E8297", fill_opacity=0.24, stroke_color=GREY, stroke_width=2,
    )
    front = Polygon(
        pt(-1.45, 0.54), pt(1.48, 0.54), pt(1.28, 1.34), pt(0.42, 1.34),
        pt(0.32, 1.47), pt(-1.22, 1.47),
        fill_color="#A6ADBC", fill_opacity=0.68, stroke_color="#BDC6D4", stroke_width=2.4,
    )
    return VGroup(back, front)


def rolled_socks():
    cuff = RoundedRectangle(width=1.29, height=0.63, corner_radius=0.27,
                            stroke_color="#6C4029", stroke_width=2,
                            fill_color=ORANGE, fill_opacity=1)
    toe = Ellipse(width=0.57, height=0.62, fill_color="#F7BF8C", fill_opacity=1,
                  stroke_color="#AD6546", stroke_width=2.3).shift(RIGHT * 0.38)
    welt = Arc(radius=0.17, angle=1.55 * PI, start_angle=-PI / 2, color="#B76E4D", stroke_width=2)
    welt.shift(RIGHT * 0.4)
    ribs = VGroup(*(Line(pt(x, -0.20), pt(x, 0.20), color="#CF805A", stroke_width=2)
                    for x in (-0.43, -0.31, -0.19)))
    return VGroup(cuff, toe, welt, ribs).move_to(pt(*TUCKED)).set_z_index(2)


def resting_hand(color):
    start = (-0.37, -0.68)
    outline = [start, (-0.40, -0.17), (-0.59, 0.04), (-0.53, 0.19), (-0.40, 0.19),
               (-0.23, 0.02), (-0.27, 0.57), (-0.19, 0.70), (-0.08, 0.65),
               (0.00, 0.27), (-0.01, 0.72), (0.08, 0.79), (0.17, 0.69),
               (0.19, 0.24), (0.24, 0.58), (0.34, 0.62), (0.41, 0.51), (0.38, 0.17),
               (0.45, 0.40), (0.55, 0.40), (0.61, 0.30), (0.51, -0.20), (0.36, -0.68)]
    hand = Polygon(*(pt(*p) for p in outline), color="#775241", stroke_width=1.8,
                   fill_color=color, fill_opacity=1)
    hand.round_corners(0.06)
    return hand


def player_hands(adult=False, far=False):
    color = ADULT if adult else CHILD
    scale = 1.05 if adult else 0.76
    left = resting_hand(color).scale(scale).rotate(-0.19).move_to(pt(-1.75, -2.36))
    right = left.copy().flip(UP).move_to(pt(1.75, -2.36))
    hands = VGroup(left, right)
    if far:
        hands.rotate(PI).scale(0.62).move_to(pt(1.83, 2.38))
    return hands


def home_base():
    plate = RoundedRectangle(width=5.75, height=0.60, corner_radius=0.13,
                             fill_color=PAPER, fill_opacity=1, stroke_width=0).move_to(pt(0, -2.72))
    label = T("home base", 29, INK, weight=BOLD).move_to(plate)
    return VGroup(plate, label)


class Tabletop:
    """The only coordinates for carried props, assembled to suit each beat."""

    def __init__(self):
        self.surface = table_surface()
        self.scope = scope_tag(size=28, color=TEXT).shift(DOWN * 0.14)
        self.circle = shape_sheet("circle")
        self.star = shape_sheet("star")
        self.bowl = bowl_cartoon()
        self.spoon = spoon_cartoon()
        self.folder = folder_cartoon().set_z_index(4)
        self.home = home_base()
        self.child = player_hands()
        self.adult = player_hands(adult=True)
        self.child_far = player_hands(far=True).set_z_index(-1)
        self.adult_far = player_hands(adult=True, far=True).set_z_index(-1)

    def papers(self):
        return (self.circle, self.star)

    def game(self):
        return (self.surface, self.scope, *self.papers(), self.bowl, self.spoon, self.folder)


def heading(words):
    return boxed_label(words, TEXT, size=32, pad=0.17, fill_opacity=0.10).move_to(pt(0, 3.29))


def signal_ring(center, color, radius, width=4, opacity=0.9):
    oval = Ellipse(width=radius * 2, height=radius * 0.81, stroke_color=color, stroke_width=width)
    return oval.move_to(center).set_stroke(opacity=opacity)


def ripple(center, color, reach=1.55, duration=1.25, perspective_drop=0, layer=0):
    """One brief wavefront from a tap or beep, followed by its weaker echoes."""
    def traveling_ring(start, end, width):
        ring = signal_ring(center, color, start, width).set_z_index(layer)
        return UpdateFromAlphaFunc(
            ring,
            lambda m, a: m.become(signal_ring(
                center + DOWN * perspective_drop * a,
                color, interpolate(start, end, a), width, (1 - a) ** 0.77,
            ).set_z_index(layer)),
            remover=True,
        )

    return LaggedStart(
        traveling_ring(0.32, reach, 11), traveling_ring(0.27, reach * 0.88, 7),
        traveling_ring(0.22, reach * 0.73, 4.5), lag_ratio=0.24,
        run_time=duration, rate_func=linear,
    )


def cue_path(sound, target, *, dashed=False, opacity=1):
    color = TEAL if sound == "tap" else PURPLE
    start = pt(-0.98, 1.45) if sound == "tap" else pt(*PAT_AT)
    if target == "tucked":
        curve = CubicBezier(start, pt(-0.41, 1.43), pt(-0.28, 0.93), pt(0, 0.65))
    else:
        x, _ = PAPERS[target]
        curve = CubicBezier(start, pt(x * 0.46, 1.5), pt(x * 0.9, 1.17), pt(x, 0.36))
    if dashed:
        curve = DashedVMobject(curve, num_dashes=12, dashed_ratio=0.59)
    return curve.set_stroke(color, 10.0 if not dashed else 6.8, opacity=opacity)


def unknown_paths():
    paths = []
    for x, _ in PAPERS.values():
        curve = CubicBezier(pt(0, 0.51), pt(x * 0.42, 0.36), pt(x * 0.76, 1.34), pt(x, 0.36))
        paths.append(DashedVMobject(curve, num_dashes=12, dashed_ratio=0.6)
                     .set_stroke(TEAL, 4.6, opacity=0.61))
    return paths


def uncertainty_marks():
    return [T("?", 72, TEXT, weight=BOLD).move_to(pt(x, 0.88)) for x in (-4.26, 4.26)]


def corner_note(words, x, y, color=TEXT, size=30):
    return T(words, size, color, weight=BOLD).move_to(pt(x, y))


def kitchen_timer(at):
    body = Circle(radius=0.87, stroke_width=4, stroke_color=TEAL,
                  fill_color="#22515C", fill_opacity=1)
    rim = Circle(radius=0.62, stroke_width=2, stroke_color="#99D7DA")
    marks = VGroup()
    for i in range(12):
        direction = pt(np.sin(i * TAU / 12), np.cos(i * TAU / 12))
        marks.add(Line(0.49 * direction, 0.55 * direction, color="#B2DDE0", stroke_width=2))
    hand = Line(ORIGIN, pt(0.24, 0.31), color=TEXT, stroke_width=4.5)
    knob = RoundedRectangle(width=0.43, height=0.19, corner_radius=0.07,
                            stroke_width=0, fill_opacity=1, fill_color=TEAL).move_to(pt(0, 0.99))
    return VGroup(knob, body, rim, marks, hand).move_to(at)


def oven_cartoon():
    case = RoundedRectangle(width=2.45, height=2.25, corner_radius=0.17, color="#A7B8CB",
                             stroke_width=3, fill_color=EDGE, fill_opacity=1)
    window = RoundedRectangle(width=1.87, height=1.19, corner_radius=0.11,
                               stroke_color="#A7B8CB", stroke_width=2.5,
                               fill_color="#4C556C", fill_opacity=1).shift(DOWN * 0.32)
    handle = Line(pt(-0.72, 0.40), pt(0.72, 0.40), color=TEXT, stroke_width=4)
    controls = VGroup(*(Dot(pt(x, 0.76), radius=0.085, color=GREY) for x in (-0.67, -0.29, 0.51)))
    return VGroup(case, window, handle, controls).move_to(pt(2.75, 0.1))


def lock_cartoon():
    loop = Arc(radius=0.19, start_angle=0, angle=PI, color=GOLD, stroke_width=4).shift(UP * 0.12)
    block = RoundedRectangle(width=0.52, height=0.37, corner_radius=0.06, stroke_width=0,
                             fill_color=GOLD, fill_opacity=1).shift(DOWN * 0.06)
    hole = Dot(pt(0, -0.055), radius=0.042, color=INK)
    return VGroup(loop, block, hole).move_to(pt(2.13, 1.16))


def tally_chart(rows, center, *, row_height=0.43, width=9.30):
    breaks = (-width / 2, -width / 8, width / 4, width / 2)
    centers = [(left + right) / 2 for left, right in zip(breaks, breaks[1:])]
    header = 0.66
    height = header + rows * row_height + 0.24
    top = height / 2
    page = RoundedRectangle(width=width, height=height, corner_radius=0.13,
                            fill_color=PAPER, fill_opacity=1, stroke_color="#99A9BE", stroke_width=2)
    grid = VGroup(
        *(Line(pt(-width / 2 + 0.16, top - header - i * row_height),
               pt(width / 2 - 0.16, top - header - i * row_height), color="#8B9BAF", stroke_width=1.6)
          for i in range(rows + 1)),
        *(Line(pt(x, top - 0.14), pt(x, -top + 0.19), color="#8B9BAF", stroke_width=1.6)
          for x in breaks[1:-1]),
    )
    labels = VGroup(*(T(name, 29, INK, weight=BOLD).move_to(pt(x, top - 0.32))
                      for name, x in zip(("Early matches", "Early misses", "Waited"),
                                         centers)))
    chart = VGroup(page, grid, labels).move_to(center)
    chart.labels = labels
    return chart


def underline(label, color):
    start = label.get_corner(DL) + DOWN * 0.13
    end = label.get_corner(DR) + DOWN * 0.13
    return Line(start, end, color=color, stroke_width=4.5)


def lesson_link():
    return CubicBezier(pt(-2.58, 0.37), pt(-1.20, 2.92), pt(1.20, 2.92), pt(2.58, 0.37)).set_stroke(TEAL, 9)


def school_bell():
    cup = silhouette(
        (-0.91, -0.42),
        [((-0.57, -0.29), (-0.69, 0.21), (-0.47, 0.59)),
         ((-0.28, 0.96), (0.28, 0.96), (0.47, 0.59)),
         ((0.69, 0.21), (0.57, -0.29), (0.91, -0.42))],
        "#287C88", TEAL, 4,
    )
    lip = Ellipse(width=1.82, height=0.27, stroke_color=TEAL, stroke_width=4,
                  fill_color="#1E5662", fill_opacity=1).shift(DOWN * 0.42)
    knob = Dot(pt(0, 0.85), radius=0.105, color=TEAL)
    clapper = Dot(pt(0, -0.59), radius=0.16, color="#8BDBDE")
    return VGroup(cup, lip, clapper, knob).move_to(pt(-3.52, 0.12))


def classroom_door():
    frame = RoundedRectangle(width=1.62, height=2.30, corner_radius=0.08,
                             color=GREY, stroke_width=4, fill_color="#1B2530", fill_opacity=1)
    panel = Polygon(pt(-0.67, 1.03), pt(0.30, 0.84), pt(0.30, -0.87), pt(-0.67, -1.03),
                    stroke_color=GOLD, stroke_width=3.4, fill_color="#896D3A", fill_opacity=1)
    knob = Dot(pt(0.10, -0.10), radius=0.065, color=PAPER)
    return VGroup(frame, panel, knob).move_to(pt(3.54, 0.09))


def ear_cartoon():
    ear = silhouette(
        (0.14, -0.60),
        [((-0.14, -0.72), (-0.37, -0.52), (-0.31, -0.23)),
         ((-0.34, 0.06), (-0.61, 0.17), (-0.46, 0.49)),
         ((-0.32, 0.83), (0.26, 0.82), (0.44, 0.53)),
         ((0.67, 0.16), (0.31, -0.10), (0.31, -0.32)),
         ((0.31, -0.48), (0.25, -0.60), (0.14, -0.60))],
        "#754F48", "#F2BC9D", 3.5,
    )
    fold = silhouette(
        (-0.25, 0.27),
        [((-0.25, 0.50), (0.10, 0.58), (0.24, 0.36)),
         ((0.37, 0.06), (-0.06, 0.21), (-0.03, -0.17))],
        ORANGE, "#F2BC9D", 3, closed=False,
    )
    return VGroup(ear, fold).move_to(pt(-1.49, -1.86))


def brain_cartoon():
    brain = silhouette(
        (-0.61, -0.24),
        [((-0.96, -0.20), (-1.00, 0.25), (-0.69, 0.39)),
         ((-0.76, 0.77), (-0.20, 0.89), (0.00, 0.64)),
         ((0.23, 0.86), (0.78, 0.68), (0.68, 0.35)),
         ((0.96, 0.22), (0.99, -0.34), (0.50, -0.38)),
         ((0.39, -0.65), (-0.08, -0.58), (-0.17, -0.37)),
         ((-0.40, -0.47), (-0.56, -0.42), (-0.61, -0.24))],
        "#433D63", "#BBA4F2", 3.4,
    )
    middle = silhouette(
        (0, 0.63), [((0.06, 0.35), (-0.17, 0.35), (-0.10, 0.14)),
                    ((-0.03, -0.05), (0.13, -0.10), (-0.17, -0.37))],
        PURPLE, "#BBA4F2", 2.8, closed=False,
    )
    return VGroup(brain, middle).move_to(pt(0.67, -1.86))


class TableScene(SpokenScene):
    """Actions on the tabletop, shared across all four rounds."""

    def tap(self, table, duration=0.92, reach=2.0, *alongside):
        pivot = table.spoon.get_left() + RIGHT * 0.12
        self.play(
            Rotate(table.spoon, angle=-0.20, about_point=pivot,
                   rate_func=there_and_back, run_time=0.42),
            Succession(Wait(0.16), ripple(pt(-0.88, 1.94), TEAL,
                                         reach=reach, duration=duration - 0.16,
                                         perspective_drop=0.38)),
            *alongside,
        )

    def pat(self, duration=0.84):
        hand = resting_hand(ADULT).scale(0.54).rotate(PI).move_to(pt(1.73, 1.0))
        self.play(
            Succession(FadeIn(hand, shift=UP * 0.20, run_time=0.29),
                       FadeOut(hand, shift=UP * 0.16, run_time=duration - 0.29)),
            Succession(Wait(0.21), ripple(pt(*PAT_AT), PURPLE, reach=1.22, duration=duration - 0.21)),
        )

    def slide(self, target, duration=0.82):
        socks = rolled_socks().scale(1.20)
        x, _ = PAPERS[target]
        path = CubicBezier(pt(*TUCKED), pt(x * 0.10, 0.16), pt(x * 0.68, 0.04), pt(x, 0.04))
        self.play(MoveAlongPath(socks, path), run_time=duration)
        return socks

    def landing(self, table, target, *alongside, duration=0.45):
        sheet, color = (table.circle, BLUE) if target == "circle" else (table.star, GOLD)
        self.play(sheet[1].animate(rate_func=there_and_back).set_fill(color),
                  sheet[2].animate(rate_func=there_and_back).set_stroke(color, 9),
                  *alongside, run_time=duration)


class S00Hook(TableScene):
    def construct(self):
        table = Tabletop()
        self.add(table.surface, table.scope, *table.papers(), table.bowl, table.spoon)
        self.at("gentle bowl tap", lead=0.47)
        question = T("?", 70, TEAL, weight=BOLD).move_to(pt(0, -2.20))
        self.play(
            Rotate(table.spoon, angle=-0.20, about_point=table.spoon.get_left() + RIGHT * 0.12,
                   rate_func=there_and_back, run_time=0.48),
            Succession(Wait(0.18), ripple(pt(-0.88, 1.94), TEAL, reach=5.0,
                                         duration=2.22, perspective_drop=1.76)),
            Succession(Wait(1.0), FadeIn(question, shift=RIGHT * 0.35, run_time=0.8)),
        )
        self.at("a kitchen timer", lead=0.6)
        timer = kitchen_timer(pt(-2.7, 0.2)).scale(1.22)
        self.play(FadeOut(question, table.spoon, *table.papers()),
                  ReplacementTransform(table.bowl, timer), run_time=0.84)
        self.at("beeps and people")
        oven = oven_cartoon().scale(1.25)
        self.play(ripple(timer.get_center(), TEAL, reach=4.95, duration=1.55),
                  FadeIn(oven, run_time=0.72))
        self.at("check the oven", lead=-0.42)
        self.play(oven[1].animate(rate_func=there_and_back).set_fill("#69758F"), run_time=1.0)
        self.at("yet a beep")
        self.play(FadeOut(oven), ReplacementTransform(timer, bowl_cartoon()), run_time=1.10)
        self.play(FadeIn(table.spoon, *table.papers()), run_time=0.70)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Same Signal, New Meaning"
    TITLE = "How a Sound Becomes a Cue"

    def construct(self):
        table = Tabletop()
        title = fit_text(self.TITLE, size=51, min_size=42, font=TITLE_FONT).move_to(pt(0, 3.32))
        self.add(table.surface, table.scope, *table.papers(), table.bowl, table.spoon, title)
        self.play(ripple(pt(-0.88, 1.94), TEAL, reach=3.75,
                         duration=self.narration_s, perspective_drop=0.94))


class S02Setup(TableScene):
    def construct(self):
        table = Tabletop()
        circle_position = table.circle.get_center()
        table.circle.shift(LEFT * 0.43)
        self.add(table.surface, table.scope, table.circle)
        self.at("place a drawn")
        self.play(table.circle.animate.move_to(circle_position), run_time=0.73)
        self.at("and a star", lead=0.73)
        self.play(FadeIn(table.star, shift=LEFT * 0.43), run_time=0.72)

        self.at("hide an upside")
        self.play(FadeIn(table.bowl, table.spoon, shift=DOWN * 0.24), run_time=0.68)
        self.at("behind a folder", lead=0.53)
        self.play(FadeIn(table.folder, shift=UP * 0.45), run_time=0.68)
        folder_label = corner_note("folder", 2.46, 1.89)
        self.play(FadeIn(folder_label), run_time=0.35)
        self.at("rolled socks in")
        socks = rolled_socks().move_to(pt(2.69, 1.46))
        socks_label = place_label(T("rolled socks", 28, ORANGE), socks, dirs=(RIGHT,), buff=0.25)
        self.play(FadeOut(folder_label), FadeIn(socks), run_time=0.38)
        self.play(FadeIn(socks_label), run_time=0.32)
        self.play(FadeOut(socks, shift=UP * 0.90), FadeOut(socks_label), run_time=0.96)

        self.at("your child rests")
        self.play(FadeIn(table.home[0]), run_time=0.50)
        self.play(FadeIn(table.child, shift=UP * 0.34), run_time=0.99)
        self.at("called home base")
        self.play(FadeIn(table.home[1]), run_time=0.62)
        self.at("they can touch")
        hand = table.child[0]
        resting = hand.get_center()
        self.play(hand.animate.move_to(pt(-2.64, -0.91)), run_time=0.86)
        self.at("or wait on")
        self.play(hand.animate.move_to(resting), run_time=0.86)
        self.finish()


class S03TurnAndCue(TableScene):
    def construct(self):
        table = Tabletop()
        self.add(*table.game(), table.home, table.child)
        tap_label = corner_note("bowl tap", -3.93, 1.47, TEAL)
        self.at("make one gentle")
        self.tap(table, 1.40, 2.54,
                 Succession(Wait(0.84), FadeIn(tap_label, run_time=0.42)))
        self.at("silently count to", lead=0.64)
        ring, run = countdown(1.85, center=pt(0, -0.75), radius=0.86, color=TEAL)
        count = ValueTracker(1)
        digits = counter("{:.0f}", count, at=pt(0, -0.75), size=71)
        dial_face = Circle(radius=0.87, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(ring)
        self.add(dial_face, ring, digits)
        self.play(run, Succession(Wait(0.92), count.animate(run_time=0.10).set_value(2)),
                  FadeOut(tap_label, run_time=0.35))
        self.at("then slide the", lead=-0.02)
        self.play(FadeOut(dial_face, ring, digits), run_time=0.16)
        socks = self.slide("circle", duration=1.0)
        self.landing(table, "circle", duration=0.54)

        self.at("at first a")
        self.play(FadeOut(socks, table.home, table.child), run_time=0.40)
        self.at("bowl tap or")
        self.play(ripple(pt(-0.88, 1.94), TEAL, reach=2.17, duration=0.64), FadeIn(tap_label))
        self.at("or table pat", lead=0.02)
        pat_label = corner_note("table pat", 4.05, 1.73, PURPLE)
        self.pat(0.64)
        self.play(FadeIn(pat_label), run_time=0.38)
        self.at("gives no clue", lead=0.22)
        marks = VGroup(*uncertainty_marks())
        self.play(FadeIn(marks, scale=0.90),
                  table.circle[1].animate.set_fill("#A9B3C1"),
                  table.star[1].animate.set_fill("#A9B3C1"), run_time=0.72)

        self.at("when a sound")
        self.play(FadeOut(tap_label, pat_label, marks),
                  table.circle[1].animate.set_fill(PAPER),
                  table.star[1].animate.set_fill(PAPER), run_time=0.32)
        self.tap(table, 0.62, 1.75)
        socks = self.slide("circle", duration=0.70)
        self.landing(table, "circle", FadeOut(socks), duration=0.37)
        self.tap(table, 0.61, 1.74)
        socks = self.slide("circle", duration=0.70)
        self.at("the brain links", lead=-0.43)
        tentative = cue_path("tap", "circle", dashed=True, opacity=0.62)
        self.landing(table, "circle", Create(tentative), duration=0.66)
        self.at("that clue for")
        strong = cue_path("tap", "circle")
        self.play(FadeOut(socks, tentative), Create(strong), run_time=1.24)
        self.at("is a cue")
        self.play(FadeIn(corner_note("cue", -3.55, 1.40, TEAL, 36)), run_time=0.56)
        self.finish()


class S04AssociativeLearning(TableScene):
    def construct(self):
        table = Tabletop()
        sheet_labels = VGroup(table.circle[3], table.star[3])
        world = VGroup(table.surface, *table.circle[:3], *table.star[:3],
                       table.bowl, table.spoon, table.folder)
        full_world = world.copy()
        small_link = cue_path("tap", "circle")
        cue = corner_note("cue", -3.55, 1.40, TEAL, 36)
        self.add(world, sheet_labels, table.scope, small_link, cue)
        self.at("forming that link")
        link = lesson_link().set_z_index(6)
        self.play(FadeOut(sheet_labels, cue), run_time=0.28)
        self.play(world.animate.fade(0.93), ReplacementTransform(small_link, link), run_time=1.11)
        signal = signal_ring(pt(-3.52, 0.12), TEAL, 1.14, 6).set_z_index(6)
        target = Circle(radius=0.96, color=BLUE, stroke_width=5,
                        fill_color=BLUE, fill_opacity=0.27).move_to(pt(3.54, 0.12)).set_z_index(6)
        self.at("a cue and", lead=0.04)
        self.play(Create(signal), run_time=0.82)
        self.at("what reliably follows", lead=0.57)
        self.play(DrawBorderThenFill(target), run_time=0.93)
        self.at("is associative learning")
        name = corner_note("Associative learning", 0, 3.18, TEXT, 43).set_z_index(7)
        self.play(FadeIn(name, shift=UP * 0.14), run_time=0.95)
        self.at("associative learning", lead=-0.78)
        light = link.copy().set_stroke("#B1EBE8", 3.4)
        self.play(Create(light), run_time=1.00)

        self.at("how a school", lead=0.47)
        bell = school_bell().set_z_index(7)
        self.play(ReplacementTransform(signal, bell), run_time=0.94)
        self.at("signals class ending", lead=0.38)
        door = classroom_door().set_z_index(7)
        self.play(ReplacementTransform(target, door), run_time=0.90)
        door_label = corner_note("Class ends", 3.54, -1.52, GOLD, 34).set_z_index(7)
        self.play(FadeIn(door_label), run_time=0.60)
        self.at("the same bell sound")
        wave = ripple(pt(-3.52, 0.12), TEAL, reach=2.68, duration=1.55, layer=7)
        self.play(wave)
        self.at("becomes a clue", lead=-0.42)
        self.play(light.animate.set_stroke("#D4FFF7", 5.1), run_time=0.74)

        self.at("ears hear the sound", lead=0.48)
        ear = ear_cartoon().set_z_index(7)
        self.play(FadeIn(ear, shift=RIGHT * 0.18, run_time=0.62),
                  ripple(pt(-3.52, -0.18), TEAL, reach=2.52, duration=1.23,
                         perspective_drop=1.30, layer=7))
        self.at("and the brain", lead=0.36)
        brain = brain_cartoon().set_z_index(7)
        self.play(FadeIn(brain, scale=0.85), run_time=0.72)
        self.at("brain links it", lead=-0.24)
        self.play(brain[0].animate.set_fill("#7864A1"), light.animate.set_stroke(width=6),
                  run_time=0.74)
        self.at("what follows", lead=-0.18)
        self.play(FadeOut(ear, brain, bell, door, door_label, name, light), run_time=0.40)
        self.play(Transform(world, full_world), FadeIn(sheet_labels),
                  ReplacementTransform(link, cue_path("tap", "circle")), run_time=0.65)
        self.finish()


def hidden_chart():
    return tally_chart(2, pt(-2.04, -0.75), row_height=0.35, width=8.02)


class S05Round1Tallies(TableScene):
    def construct(self):
        table = Tabletop()
        first = cue_path("tap", "circle")
        badge = heading(ROUNDS[0])
        self.add(*table.game(), first)
        self.at("in round one")
        self.play(FadeIn(badge, shift=DOWN * 0.14), FadeOut(first), run_time=0.79)
        self.at("keep the rules")
        lock = lock_cartoon()
        self.play(FadeIn(lock, scale=0.80), run_time=0.63)

        self.at("pair bowl taps", lead=0.76)
        self.play(FadeOut(lock), run_time=0.20)
        self.tap(table, 0.67)
        socks = self.slide("circle", duration=0.77)
        self.landing(table, "circle", Create(first), FadeOut(socks), duration=0.43)
        self.at("and table pats", lead=0.02)
        self.pat(0.76)
        socks = self.slide("star", duration=0.92)
        second = cue_path("pat", "star")
        self.landing(table, "star", Create(second), FadeOut(socks), duration=0.55)

        self.at("talley only the", lead=0.47)
        chart = hidden_chart()
        self.play(FadeOut(first, second, table.circle),
                  FadeIn(chart[0], shift=DOWN * 0.65), run_time=0.71)
        self.at("first touch before", lead=0.42)
        self.play(Create(chart[1]), FadeIn(chart.labels), run_time=0.84)
        self.at("a match or", lead=0.15)
        matches = underline(chart.labels[0], "#16748D")
        self.play(Create(matches), run_time=0.50)
        self.at("or miss", lead=-0.10)
        misses = underline(chart.labels[1], "#7654B6")
        self.play(Create(misses), run_time=0.53)
        self.at("talley waited if")
        waited = underline(chart.labels[2], "#8A631A")
        self.play(FadeOut(matches, misses), Create(waited), FadeIn(table.home), run_time=0.73)
        self.play(FadeIn(table.child, shift=UP * 0.32), run_time=0.56)
        self.at("stay put until", lead=-0.22)
        # Keep the hands at home base until the slide starts.
        self.play(waited.animate.set_stroke(width=7), run_time=0.46)
        self.at("until the slide", lead=-0.18)
        socks = self.slide("star", duration=0.86)
        self.landing(table, "star", FadeOut(socks), duration=0.42)
        self.at("that hidden chart")
        self.play(FadeOut(waited, table.home, table.child),
                  chart[0].animate.set_stroke(TEAL, 3.8), run_time=1.19)
        self.finish()


class S06SilentSwap(TableScene):
    def construct(self):
        table = Tabletop()
        chart = hidden_chart()
        chart[0].set_stroke(TEAL, 3.8)
        old_badge, new_badge = (heading(name) for name in ROUNDS[:2])
        old_tap = cue_path("tap", "circle")
        old_pat = cue_path("pat", "star")
        self.add(table.surface, table.scope, table.star, table.bowl, table.spoon,
                 table.folder, chart, old_badge)
        self.at("sounds become clues")
        self.play(FadeOut(chart), run_time=0.29)
        self.play(FadeIn(table.circle), run_time=0.30)
        self.tap(table, 0.82)
        socks = self.slide("circle", duration=0.80)
        self.landing(table, "circle", Create(old_tap), FadeOut(socks), duration=0.48)
        self.at("and clues can change")
        self.pat(0.72)
        socks = self.slide("star", duration=0.79)
        self.landing(table, "star", Create(old_pat), FadeOut(socks), duration=0.47)
        self.play(old_tap.animate.set_stroke(opacity=0.35),
                  old_pat.animate.set_stroke(opacity=0.35), run_time=0.54)

        self.at("round 2 keeps")
        self.play(swap(old_badge, new_badge, run_time=0.94))
        self.at("but pairs taps", lead=0.57)
        self.tap(table, 0.79)
        socks = self.slide("star", duration=0.89)
        self.landing(table, "star", FadeOut(socks), duration=0.37)
        self.at("and pats with", lead=-0.11)
        self.pat(0.67)
        socks = self.slide("circle", duration=0.85)
        self.landing(table, "circle", FadeOut(socks), duration=0.46)

        self.at("associative learning")
        tap_link = cue_path("tap", "star", dashed=True, opacity=0.60)
        pat_link = cue_path("pat", "circle", dashed=True, opacity=0.60)
        self.play(FadeOut(old_tap, old_pat), run_time=0.74)
        self.play(Create(tap_link), run_time=0.75)
        self.play(Create(pat_link), run_time=0.77)
        self.at("surprising slides", lead=0.24)
        self.tap(table, 0.65)
        socks = self.slide("star", duration=0.72)
        self.landing(table, "star", FadeOut(socks),
                     tap_link.animate.set_stroke(opacity=1), duration=0.46)
        self.pat(0.58)
        socks = self.slide("circle", duration=0.69)
        self.at("though switching speed", lead=-0.24)
        self.landing(table, "circle", FadeOut(socks),
                     pat_link.animate.set_stroke(opacity=1), duration=0.45)
        self.play(FadeIn(corner_note("pace varies", 0, -2.50, size=36)), run_time=0.64)
        self.finish()


def mixed_paths(opacity):
    return VGroup(*(cue_path("tap", target, dashed=True, opacity=opacity)
                    for target in ("circle", "tucked", "star")))


class S07MixedOutcomes(TableScene):
    def construct(self):
        table = Tabletop()
        old_badge, badge = (heading(name) for name in ROUNDS[1:3])
        old_paths = VGroup(cue_path("tap", "star", dashed=True),
                           cue_path("pat", "circle", dashed=True))
        pace = corner_note("pace varies", 0, -2.50, size=36)
        self.add(*table.game(), old_badge, old_paths, pace)
        self.at("a new steady")
        self.play(old_paths.animate.set_stroke(width=7.0), FadeOut(pace), run_time=0.96)
        self.at("but what if")
        self.play(old_paths.animate.set_stroke(opacity=0.19),
                  table.circle[1].animate.set_fill("#A9B3C1"),
                  table.star[1].animate.set_fill("#A9B3C1"), run_time=0.78)
        self.at("no steady rule")
        unknown = VGroup(*uncertainty_marks())
        self.play(FadeIn(unknown, scale=0.84), run_time=0.76)
        self.at("in round 3", lead=0.53)
        self.play(swap(old_badge, badge, run_time=1.0),
                  FadeOut(old_paths, unknown, run_time=0.85),
                  table.circle[1].animate(run_time=0.65).set_fill(PAPER),
                  table.star[1].animate(run_time=0.65).set_fill(PAPER))

        self.at("the same bull tap", lead=0.30)
        self.tap(table, 0.90)
        self.at("leads to circle", lead=-0.13)
        left, tucked, right = mixed_paths(0.64)
        socks = self.slide("circle", duration=0.47)
        self.landing(table, "circle", Create(left), FadeOut(socks), duration=0.20)
        self.at("star", lead=0.43)
        self.tap(table, 0.42)
        socks = self.slide("star", duration=0.48)
        self.landing(table, "star", Create(right), FadeOut(socks), duration=0.22)
        self.at("or no slide", lead=-0.17)
        no_slide = corner_note("no slide", 0, -0.57, size=35)
        tucked_outcome = Succession(
            Wait(0.23), AnimationGroup(Create(tucked), FadeIn(no_slide), run_time=0.38),
        )
        self.tap(table, 0.61, 2.0, tucked_outcome)

        self.at("without a steady", lead=0.37)
        self.play(FadeOut(no_slide), run_time=0.32)
        self.at("that tap becomes", lead=0.24)
        self.play(ripple(pt(-0.88, 1.94), TEAL, reach=3.25, duration=1.05, perspective_drop=0.38))
        self.at("becomes less reliable", lead=-0.34)
        self.play(VGroup(left, tucked, right).animate.set_stroke(opacity=0.36),
                  FadeIn(corner_note("less reliable cue", 0, -2.51, size=35)),
                  run_time=1.14)
        self.finish()


def predict_card():
    card = question_card(QUESTION, ("Yes", "No"), y=3.29, size=37, chip_size=32)
    card.question.move_to(pt(-1.28, 3.29))
    for choice in card.chips:
        choice[0].stretch_to_fit_width(1.72).stretch_to_fit_height(0.72)
        choice[0].set_fill("#B3C0D0", opacity=1)
        choice[1].set_color(INK)
    card.chips.arrange(RIGHT, buff=0.28).move_to(pt(3.75, 3.29))
    return card


def predict_signal():
    return signal_ring(pt(-0.88, 1.94), TEAL, 0.95, 3.6, 0.64)


def predict_backdrop(table):
    return (*table.game(), table.home, table.adult, table.child_far, *unknown_paths(),
            *uncertainty_marks(), predict_signal())


class S08Predict(TableScene):
    def construct(self):
        table = Tabletop()
        old_badge, badge = (heading(name) for name in ROUNDS[2:])
        old = mixed_paths(0.36)
        note = corner_note("less reliable cue", 0, -2.51, size=35)
        self.add(*table.game(), old_badge, old, note)
        self.at("so far you ran")
        self.play(FadeOut(note), run_time=0.30)
        self.play(FadeIn(table.home, table.child, table.adult_far), run_time=0.76)
        self.at("round four trade", lead=0.34)
        self.play(swap(old_badge, badge, run_time=1.30),
                  FadeOut(old, table.child, table.adult_far, run_time=0.68))
        self.play(FadeIn(table.adult, shift=UP * 0.24), FadeIn(table.child_far), run_time=0.95)
        self.at("behind the folder")
        lock = lock_cartoon().scale(2.22).move_to(pt(3.60, 1.60))
        closed = lock[0].get_center()
        lock[0].rotate(-PI / 5).shift(UP * 0.22 + RIGHT * 0.18)
        self.play(GrowFromCenter(lock), run_time=0.73)
        secret = place_label(T("secret rule", 32, GOLD, weight=BOLD), lock,
                             avoid=[table.child_far, table.star], dirs=(LEFT,), buff=0.24)
        self.at("picks a secret rule")
        self.play(lock[0].animate.rotate(PI / 5).move_to(closed), run_time=0.52)
        self.play(FadeIn(secret), run_time=0.36)

        self.at("and taps once", lead=0.4)
        self.play(FadeOut(lock, secret), run_time=0.29)
        self.tap(table, 1.17, 2.7)
        self.at("because you already")
        paths = unknown_paths()
        self.play(FadeIn(predict_signal()), *(Create(path) for path in paths), run_time=1.10)
        self.play(*(FadeIn(mark) for mark in uncertainty_marks()), run_time=0.51)
        self.at("will that first tap", lead=0.32)
        question = predict_card()
        self.play(FadeOut(badge), run_time=0.34)
        self.play(FadeIn(question.question), run_time=0.43)
        self.at("cue the right shape", lead=-1.72)
        self.add(question.chips)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*predict_backdrop(Tabletop()), predict_card())
        self.wait(5)


class S10Reveal(TableScene):
    def construct(self):
        table = Tabletop()
        game = table.game()
        backdrop = predict_backdrop(table)
        question = predict_card()
        # The aligner transcribes the spoken "No" as "Now".
        self.at("now knowing")
        yes, no = question.chips
        yes[0].set_fill("#39475B", 1)
        yes[1].set_color(TEXT)
        no[0].set_stroke(TEAL, 4).set_fill(TEAL, 1)
        self.add(*backdrop, question)
        self.play(FadeOut(*backdrop[len(game):-1]), run_time=0.72)
        self.at("knowing the game")
        self.play(FadeOut(question, backdrop[-1]), run_time=0.46)
        props = VGroup(*table.papers(), table.spoon, table.folder)
        large_bowl = bowl_cartoon().scale(2.93).move_to(pt(0, -0.01))
        self.at("never puts meaning", lead=0.35)
        self.play(FadeOut(props, run_time=0.45), Transform(table.bowl, large_bowl, run_time=1.04))
        self.at("inside the bowl", lead=0.12)
        self.play(table.bowl[0].animate.set_fill("#247C86", opacity=0.23),
                  table.bowl[1].animate.set_fill("#1B535E", opacity=0.50), run_time=0.74)
        self.play(Transform(table.bowl, bowl_cartoon(), run_time=0.84),
                  Succession(Wait(0.46), FadeIn(props, run_time=0.38)))

        self.at("that first tap")
        self.play(ripple(pt(-0.88, 1.94), TEAL, reach=3.30, duration=1.05))
        clue = boxed_label("no clue yet", TEXT, size=36, pad=0.25).move_to(pt(0, -0.85))
        self.at("gives no clue")
        self.play(FadeIn(clue, scale=0.87), run_time=0.46)
        self.at("you haven't seen", lead=-0.15)
        self.play(FadeOut(clue), run_time=0.47)
        self.at("the new pairing", lead=0.03)
        socks = self.slide("star", duration=1.0)
        self.landing(table, "star", duration=0.51)

        self.at("you can learn")
        self.play(FadeOut(socks), run_time=0.17)
        self.tap(table, 0.74)
        socks = self.slide("star", duration=0.75)
        link = cue_path("tap", "star", dashed=True, opacity=0.59)
        label = corner_note("learn the new pairing", 0, -2.53, size=33)
        turns = [Dot(pt(x, -2.04), radius=0.087, color=TEAL) for x in (-0.34, 0, 0.34)]
        self.at("and may catch", lead=-0.32)
        self.play(Create(link), FadeOut(socks), FadeIn(label, *turns[:2]), run_time=0.69)
        self.at("or need several", lead=0.41)
        self.tap(table, 0.65)
        socks = self.slide("star", duration=0.69)
        self.landing(table, "star", FadeOut(socks), FadeIn(turns[2]),
                     link.animate.set_stroke(opacity=0.90), duration=0.54)
        self.finish()


class S11Return(TableScene):
    def construct(self):
        table = Tabletop()
        recently_learned = cue_path("tap", "star", dashed=True, opacity=0.90)
        self.add(*table.game(), recently_learned)
        self.at("this screen free")
        self.play(FadeIn(table.home), FadeIn(table.child, shift=UP * 0.30),
                  FadeIn(table.adult_far), run_time=1.07)
        self.at("game for ages", lead=0.03)
        badge = heading("Paired-sound learning (ages 5–10)").shift(UP * 0.11)
        self.play(FadeIn(badge), run_time=0.82)
        self.at("learn from paired", lead=0.65)
        self.tap(table, 1.17)
        self.play(recently_learned.animate.set_stroke(opacity=1, width=5.8), run_time=0.76)

        self.at("meaning never lives")
        self.play(FadeOut(badge, recently_learned, table.home, table.child, table.adult_far),
                  table.bowl[0].animate(rate_func=there_and_back).set_fill("#4499A1"), run_time=0.98)
        self.at("or a beep", lead=0.46)
        timer = kitchen_timer(pt(*BOWL_AT)).scale(0.76)
        self.play(Transform(table.bowl, timer), FadeOut(table.spoon), run_time=0.71)
        self.play(ripple(pt(*BOWL_AT), TEAL, reach=1.85, duration=1.02))
        self.play(Transform(table.bowl, bowl_cartoon()), FadeIn(table.spoon), run_time=0.72)

        self.at("it grows from", lead=-0.07)
        circle = cue_path("tap", "circle")
        self.play(Create(circle), run_time=0.99)
        self.landing(table, "circle", duration=0.51)
        self.at("and can shift")
        star = cue_path("tap", "star")
        self.play(ReplacementTransform(circle, star), run_time=0.91)
        self.landing(table, "star", duration=0.43)
        self.at("outcomes change", lead=-0.65)
        dashed = mixed_paths(0.53)
        self.play(FadeOut(star), LaggedStart(*(Create(path) for path in dashed), lag_ratio=0.19),
                  run_time=0.93)

        self.at("play all four rounds", lead=0.10)
        self.play(FadeOut(dashed, *table.papers(), table.bowl, table.spoon),
                  table.folder.animate.stretch(0.18, dim=1, about_edge=DOWN), run_time=0.88)
        chart = tally_chart(6, ORIGIN)
        self.play(FadeOut(table.folder), FadeIn(chart[0], shift=DOWN * 0.28),
                  FadeIn(table.adult_far), run_time=0.56)
        self.play(Create(chart[1]), run_time=0.55)
        self.at("compare your chart")
        self.play(FadeIn(chart.labels),
                  FadeIn(table.child, shift=UP * 0.20), run_time=1.28)
        self.finish()


class S12End(EndCard):
    LINE = "The same sound can mean something new when what follows changes."
