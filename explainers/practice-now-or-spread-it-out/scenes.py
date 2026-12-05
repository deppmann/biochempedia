"""An overhead card game for comparing spacing and retrieval.

Colour map: BLUE is the all-at-once deck, GREEN the spread-out deck, GOLD
the timer, breaks and memory traces. Paper and picture ink are near-white;
slate and GREY are the table, outlines and unfilled score slots.
"""

from bp_parts import *
from bp_style import EndCard, TitleCard

SLATE = "#2C3543"
DARK_SLATE = "#212B38"
PAPER = "#F1F3F5"
CARD_INK = "#303B4B"
BLUE_FACE = "#294A61"
GREEN_FACE = "#354E3D"
QUESTION = "Which helps you remember tomorrow?"

# The activity's first Green break contains the full Blue routine.
PASS_MIN = 1
PASSES = 3
BREAK_MIN = 5
BLUE_START = PASS_MIN
BLUE_CHECK = BLUE_START + PASSES * PASS_MIN
STRETCH = BLUE_CHECK + 1
GREEN_STARTS = tuple(i * (PASS_MIN + BREAK_MIN) for i in range(PASSES))
TRACK_X = -5.45
TRACK_UNIT = 0.83
BLUE_Y = 0.04
GREEN_Y = -1.85

BLUE_PAIRS = (("sun", "boot"), ("cup", "feather"), ("fish", "key"),
              ("hat", "clock"), ("umbrella", "star"), ("boat", "carrot"))


def p(x, y):
    return np.array([x, y, 0.0])


def tabletop():
    return RoundedRectangle(
        width=13.26, height=6.84, corner_radius=0.32, stroke_width=0,
        fill_color=SLATE, fill_opacity=1,
    )


def text_at(words, x, y, size=30, color=PAPER, weight=NORMAL):
    return T(words, size=size, color=color, weight=weight).move_to(p(x, y))


def picture(name, height=1.2, color=CARD_INK):
    """Simple marker-style pictures from the activity's card list."""
    def line(*pts):
        return VMobject(stroke_color=color, stroke_width=4.3).set_points_as_corners(
            [p(x, y) for x, y in pts]
        ).set_cap_style(CapStyleType.ROUND)

    def loop(*pts):
        return line(*pts, pts[0])

    def circle(radius, x=0, y=0):
        return Circle(radius=radius, color=color, stroke_width=4.2).move_to(p(x, y))

    def arc(radius, start, angle, x=0, y=0):
        return Arc(radius=radius, start_angle=start, angle=angle,
                   arc_center=p(x, y), color=color, stroke_width=4.2)

    if name == "sun":
        art = VGroup(circle(0.36))
        for a in np.arange(8) * TAU / 8:
            art.add(line((0.51 * np.cos(a), 0.51 * np.sin(a)),
                         (0.67 * np.cos(a), 0.67 * np.sin(a))))
    elif name == "boot":
        art = loop((-0.43, 0.51), (0.16, 0.51), (0.12, -0.05), (0.45, -0.11),
                   (0.58, -0.26), (0.57, -0.44), (-0.46, -0.44), (-0.46, -0.21))
        art = VGroup(art, line((-0.42, -0.23), (-0.07, -0.23)))
    elif name == "tree":
        art = VGroup(loop((-0.56, -0.19), (-0.32, 0.08), (-0.43, 0.08), (0, 0.63),
                          (0.43, 0.08), (0.32, 0.08), (0.56, -0.19)),
                     line((-0.11, -0.20), (-0.11, -0.49), (0.11, -0.49), (0.11, -0.20)))
    elif name == "comb":
        art = VGroup(loop((-0.56, -0.02), (-0.56, 0.30), (0.56, 0.30), (0.56, -0.02)))
        for x in np.linspace(-0.51, 0.51, 9):
            art.add(line((x, -0.02), (x, -0.31)))
        art.rotate(0.19)
    elif name == "cup":
        art = VGroup(loop((-0.49, 0.34), (0.26, 0.34), (0.19, -0.37), (-0.38, -0.37)),
                     arc(0.24, -PI / 2, PI, 0.23, 0.04))
    elif name == "feather":
        art = VGroup(loop((-0.48, -0.47), (-0.43, 0.09), (-0.12, 0.40), (0.47, 0.53),
                          (0.37, 0.10), (0.08, -0.21)),
                     line((-0.56, -0.56), (0.21, 0.21)),
                     line((-0.20, -0.20), (-0.23, 0.10)),
                     line((-0.01, -0.01), (0.26, -0.06)))
    elif name == "fish":
        art = VGroup(Ellipse(width=0.95, height=0.61, color=color, stroke_width=4.2).shift(LEFT * 0.17),
                     loop((0.24, 0), (0.66, 0.30), (0.66, -0.30)),
                     Dot(p(-0.40, 0.063), radius=0.053, color=color))
    elif name == "key":
        art = VGroup(circle(0.24, -0.38), line((-0.13, 0), (0.61, 0), (0.61, -0.23)),
                     line((0.37, 0), (0.37, -0.17)))
    elif name == "hat":
        art = VGroup(loop((-0.48, -0.06), (-0.29, 0.44), (0.30, 0.44), (0.49, -0.06)),
                     loop((-0.68, -0.06), (0.68, -0.06), (0.68, -0.25), (-0.68, -0.25)))
    elif name == "clock":
        art = VGroup(circle(0.51), line((0, 0.29), (0, 0), (0.23, -0.11)))
    elif name == "umbrella":
        art = VGroup(arc(0.57, 0, PI, 0, 0.04), line((-0.57, 0.04), (0.57, 0.04)),
                     line((0, 0.04), (0, -0.38)), arc(0.15, PI, PI, 0.15, -0.38))
    elif name == "star":
        art = Star(n=5, outer_radius=0.56, inner_radius=0.25, color=color,
                   stroke_width=4.3, fill_opacity=0)
    elif name == "boat":
        art = VGroup(loop((-0.63, -0.14), (0.63, -0.14), (0.38, -0.43), (-0.42, -0.43)),
                     loop((-0.29, -0.01), (0.19, 0.54), (0.19, -0.01)))
    elif name == "carrot":
        art = VGroup(loop((-0.47, -0.45), (-0.10, 0.33), (0.27, -0.05)),
                     line((0.09, 0.15), (0.47, 0.46)), line((0.09, 0.15), (0.52, 0.21)))
    elif name == "moon":
        art = ArcBetweenPoints(p(0.12, 0.52), p(0.12, -0.52), angle=1.65, color=color, stroke_width=4.2)
        art = VGroup(art, ArcBetweenPoints(p(0.12, -0.52), p(0.12, 0.52),
                                          angle=-3.3, color=color, stroke_width=4.2))
    elif name == "spark":
        art = VGroup(Star(n=4, outer_radius=0.54, inner_radius=0.16, start_angle=PI / 2,
                          color=color, fill_opacity=0.18, stroke_width=4),
                     circle(0.09, 0.55, 0.37))
    elif name == "hourglass":
        art = VGroup(loop((-0.4, -0.55), (-0.4, -0.32), (-0.05, 0), (-0.4, 0.32),
                          (-0.4, 0.55), (0.4, 0.55), (0.4, 0.32), (0.05, 0),
                          (0.4, -0.32), (0.4, -0.55)),
                     line((-0.28, -0.37), (0.28, -0.37)))
    elif name == "animal":
        art = Polygon(p(-0.68, -0.20), p(-0.53, 0.03), p(-0.46, 0.39), p(-0.25, 0.16),
                      p(-0.09, 0.15), p(0.03, 0.39), p(0.14, 0.10), p(0.50, 0.10),
                      p(0.79, 0.32), p(0.63, -0.01), p(0.57, -0.36), p(0.44, -0.36),
                      p(0.44, -0.17), p(0.00, -0.17), p(-0.08, -0.36), p(-0.22, -0.36),
                      p(-0.22, -0.16), p(-0.43, -0.25),
                      color=color, stroke_width=2, fill_color=color, fill_opacity=1)
    else:
        raise ValueError(f"Unknown card picture {name!r}")
    return art.set_height(height).move_to(ORIGIN)


def card(name, color, x, y, w=2.48, h=2.91):
    border = color if color != GREY else "#AEB7C7"
    body = RoundedRectangle(
        width=w, height=h, corner_radius=0.16, stroke_color=border, stroke_width=3.8,
        fill_color=PAPER, fill_opacity=1,
    )
    art = fit(picture(name, h * 0.52), max_w=w * 0.74, max_h=h * 0.62)
    return VGroup(body, art).move_to(p(x, y))


def deck(color, name, x, y, w=3.46, h=2.14, fanned=False):
    """Six sheets, with the only visible picture on the top sheet."""
    sheets = VGroup()
    for i in range(5, 0, -1):
        dx = i * w * (0.085 if fanned else 0.031)
        dy = i * h * (0.065 if fanned else 0.045)
        edge = RoundedRectangle(width=w, height=h, corner_radius=0.13,
                                stroke_width=0, fill_color=color, fill_opacity=1)
        stock = RoundedRectangle(width=w - 0.065, height=h - 0.065, corner_radius=0.105,
                                 stroke_width=0, fill_color=DARK_SLATE, fill_opacity=1)
        sheet = VGroup(edge, stock).move_to(p(x + dx, y + dy))
        sheets.add(sheet)
    if fanned:
        for i in range(5):
            a = sheets[i].get_right()
            sheets.add(Line(a + DOWN * 0.25 + LEFT * 0.042, a + UP * 0.25 + LEFT * 0.042,
                            color=GOLD, stroke_width=2.5))
    sheets.add(card(name, color, x, y, w, h))
    return sheets


def hook_decks(fanned=False):
    return (deck(BLUE, "sun", -4.5, 0.76),
            deck(GREEN, "tree", 3.05, 0.76, fanned=fanned))


def parked_decks():
    return VGroup(deck(BLUE, "sun", -4.62, 2.46, 1.62, 0.94),
                  deck(GREEN, "tree", 4.26, 2.46, 1.62, 0.94, fanned=True))


def film_title():
    title = fit_text(S01Title.TITLE, max_w=12.1, size=51, min_size=38, font=TITLE_FONT)
    title.move_to(p(0, -2.21))
    rule = Line(p(-1.13, -2.91), p(1.13, -2.91), color=GOLD, stroke_width=3.5)
    return title, rule


def kitchen_timer(minutes, x=0, y=0.85, radius=1.08, initial=0.16):
    progress = ValueTracker(initial)
    center = p(x, y)
    body = Circle(radius=radius + 0.18, color=GOLD, stroke_width=3.2,
                  fill_color=DARK_SLATE, fill_opacity=1).move_to(center)
    gauge = dial(progress, center=center, radius=radius, color=GOLD,
                 fmt=f"{minutes} min", size=30 if radius >= 0.8 else 28)
    # The small timer's printed value sits inside its lower semicircle.
    if radius < 0.8:
        gauge[3].clear_updaters()
        gauge[3].move_to(center + DOWN * 0.23)
    if radius >= 0.8:
        sector = always_redraw(lambda: Sector(
            radius=radius - 0.10, start_angle=PI * (1 - progress.get_value()),
            angle=PI * progress.get_value(), arc_center=center,
            fill_color=GOLD, fill_opacity=0.48, stroke_width=0,
        ))
        return VGroup(body, sector, gauge), progress
    return VGroup(body, gauge), progress


def flip(front, back, seconds):
    front_face = front.copy()

    def turn(card_face, alpha):
        # At the edge-on midpoint, switch faces at the same height and width.
        face = front_face if alpha < 0.5 else back
        width = interpolate(0.04, 1, smooth(abs(2 * alpha - 1)))
        card_face.become(face.copy().stretch(width, 0))

    return UpdateFromAlphaFunc(
        front, turn, run_time=seconds, rate_func=linear,
        _on_finish=lambda scene: scene.replace(front, back),
    )


def minute_x(minute):
    return TRACK_X + TRACK_UNIT * minute


def block(x, y, w, color, height=0.76, fill=0.77):
    return Rectangle(width=w, height=height, stroke_width=0, fill_color=color,
                     fill_opacity=fill).move_to(p(x + w / 2, y))


def practice_tiles(starts, y, unit, color, start_x=TRACK_X, duration=PASS_MIN, height=0.76):
    tiles = VGroup()
    for start in starts:
        x = start_x + unit * start
        width = unit * duration
        base = block(x, y, width, color, height=height)
        divider = Line(p(x + width, y - height / 2), p(x + width, y + height / 2),
                       color=DARK_SLATE, stroke_width=2)
        tiles.add(VGroup(base, divider))
    return tiles


def time_gap(start, end, y, x_of=minute_x, opacity=0.21, height=0.76):
    left, right = x_of(start), x_of(end)
    fill = block(left, y, right - left, GOLD, height=height, fill=opacity)
    spine = Line(p(left, y), p(right, y), color=GOLD, stroke_width=2.4)
    return VGroup(fill, spine)


def schedule():
    blue = practice_tiles(range(BLUE_START, BLUE_CHECK), BLUE_Y, TRACK_UNIT, BLUE)
    green = practice_tiles(GREEN_STARTS, GREEN_Y, TRACK_UNIT, GREEN)
    gaps = VGroup(*[time_gap(a + PASS_MIN, b, GREEN_Y) for a, b in zip(GREEN_STARTS, GREEN_STARTS[1:])])
    extras = practice_tiles((BLUE_CHECK, STRETCH), BLUE_Y, TRACK_UNIT, GREY)
    for base, _ in extras:
        base.set_fill(opacity=0.38)
    return blue, green, gaps, extras


def schedule_labels():
    return VGroup(
        text_at("0 breaks", -3.36, 0.76, color=BLUE),
        text_at("two 5-min gaps", -1.17, -1.13, color=GOLD),
        text_at("check", minute_x(BLUE_CHECK + 0.5), -0.70, size=28),
        text_at("stretch", minute_x(STRETCH + 0.5) + 0.16, 0.76, size=28),
    )


def time_scale():
    return table_scope("computed time scale")


def table_scope(label="schematic"):
    return scope_tag(label, size=28, color=PAPER).set_y(-2.97).shift(LEFT * 0.22)


DAY_MIN = 5
DAY_STARTS = (0, 7, 14)
DAY_UNIT = 0.55


def spelling():
    greens = practice_tiles(DAY_STARTS, GREEN_Y, DAY_UNIT, GREEN, duration=DAY_MIN)
    blue = block(TRACK_X, BLUE_Y, DAY_UNIT * PASSES * DAY_MIN, BLUE)
    breaks = VGroup()
    for start, end in zip(DAY_STARTS, DAY_STARTS[1:]):
        x = TRACK_X + DAY_UNIT * (start + DAY_MIN + end) / 2
        breaks.add(VGroup(*[Line(p(x + dx - 0.10, GREEN_Y - 0.25),
                                 p(x + dx + 0.10, GREEN_Y + 0.25),
                                 color=GOLD, stroke_width=3.2)
                            for dx in (-0.12, 0.12)]))
    return greens, blue, breaks


def spelling_labels():
    return VGroup(
        text_at("spaced practice", -3.55, -2.66, color=GREEN),
        text_at("day gaps", 1.34, -2.66, size=28, color=GOLD),
        text_at("15 min", -3.76, 0.77, color=BLUE),
        picture("moon", height=0.52, color=PAPER).move_to(p(3.34, BLUE_Y)),
    )


def memory_card():
    return card("tree", GREY, -4.55, -0.54, 2.82, 3.02)


def memory_steps():
    # Qualitative stages from the lesson. Width, brightness and position are
    # schematic, with no numeric retention axis or fitted forgetting curve.
    return VGroup(
        block(-2.56, 0.26, 2.51, GOLD, height=0.79, fill=0.92),
        block(-0.05, -0.13, 2.51, GOLD, height=0.79, fill=0.63),
        block(2.46, -0.52, 2.51, GOLD, height=0.79, fill=0.34),
    )


def overnight():
    veil = Rectangle(width=3.32, height=2.93, stroke_width=0, fill_color=BG,
                     fill_opacity=0.91).move_to(p(4.12, -0.49))
    return (veil, text_at("?", 4.63, 0.31, 54, color=GREY),
            text_at("tomorrow", 4.55, -1.37))


def fading_label():
    return text_at("memory starts fading", 0.33, 1.26, size=31, color=GOLD)


def neutral_pair():
    return card("tree", GREEN, -2.85, -0.33), card("tree", GREEN, 2.30, -0.33)


def paired_foldout():
    a = card("tree", GREEN, -4.23, -0.33, w=2.49)
    b = card("comb", GREEN, -1.65, -0.33, w=2.49)
    hinge = Line(p(-2.94, -1.36), p(-2.94, 0.69), color=GREEN, stroke_width=3)
    return VGroup(hinge, a, b)


def hidden_choice():
    back = RoundedRectangle(width=1.64, height=2.7, corner_radius=0.16, stroke_color=GREEN,
                            stroke_width=3, fill_color=GREEN_FACE, fill_opacity=1)
    back.move_to(p(3.55, -0.33))
    mark = text_at("?", 3.87, -0.33, size=62, color=GOLD, weight=BOLD)
    return VGroup(back, mark)


def choice_labels():
    return VGroup(text_at("both sides open", -2.91, -2.38, 30),
                  text_at("guess before flipping", 2.72, -2.38, 30))


def choice_trays():
    return VGroup(*[RoundedRectangle(
        width=5.12, height=0.78, corner_radius=0.13,
        stroke_width=0, fill_color=BG, fill_opacity=1,
    ).move_to(p(x, -2.38)) for x in (-2.91, 2.72)])


def choice_ring(x, color=GREY, selected=False):
    ring = Circle(radius=0.203, stroke_color=color, stroke_width=3.8).move_to(p(x, 1.58))
    if selected:
        return VGroup(ring, Dot(ring.get_center(), radius=0.101, color=color))
    return ring


def predict_question():
    q = question_card(QUESTION, y=2.68, size=38, max_w=10.9)
    return q.set_x(0)


def predict_timer():
    return kitchen_timer(3, x=5.24, y=1.48, radius=0.57, initial=0.73)


def predict_world():
    _, front = neutral_pair()
    return VGroup(tabletop(), paired_foldout(), hidden_choice(), front,
                  choice_trays(), choice_labels(), choice_ring(-2.91), choice_ring(2.72),
                  predict_question(), predict_timer()[0])


class S00Hook(SpokenScene):
    def construct(self):
        blue, green = hook_decks()
        timer, progress = kitchen_timer(3)
        question = question_card("Why might one stick?", y=-2.80, size=36).set_x(0)
        mark = text_at("?", 0, -1.64, size=66, color=GOLD, weight=BOLD)
        self.add(tabletop(), blue, green, timer, question, mark)
        self.at("two card decks")
        self.play(progress.animate.set_value(0.70), run_time=2.4, rate_func=linear)
        self.at("why can one stay")
        self.play(Indicate(mark, color=GOLD, scale_factor=1.72), run_time=1.66)
        self.at("in this card game")
        blue_front, green_front = blue[-1], green[-1]
        boot = card("boot", BLUE, -4.5, 0.76, 3.46, 2.14)
        comb = card("comb", GREEN, 3.05, 0.76, 3.46, 2.14)
        self.play(flip(blue_front, boot, 0.80), flip(green_front, comb, 0.80))
        self.at("each deck holds")
        self.play(flip(boot, card("sun", BLUE, -4.5, 0.76, 3.46, 2.14), 0.72),
                  flip(comb, card("tree", GREEN, 3.05, 0.76, 3.46, 2.14), 0.72))
        self.at("all at once")
        self.play(*[a.animate.shift(p(-0.043 * (5 - i), -0.035 * (5 - i)))
                    for i, a in enumerate(blue[:5])], run_time=0.75, rate_func=there_and_back)
        self.at("spreads across breaks")
        fanned = hook_decks(fanned=True)[1]
        self.play(*[a.animate.move_to(b) for a, b in zip(green[:5], fanned[:5])],
                  FadeOut(question), FadeOut(mark), run_time=0.80)
        self.play(FadeIn(fanned[5:10]), run_time=0.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Practice Now or Spread It Out?"
    TITLE = "Same Minutes, Different Memory"

    def construct(self):
        blue, green = hook_decks(fanned=True)
        timer, progress = kitchen_timer(3, initial=0.70)
        title, rule = film_title()
        self.add(tabletop(), blue, green, timer)
        self.play(FadeIn(title, shift=UP * 0.08), GrowFromCenter(rule), run_time=0.38)
        self.play(progress.animate.set_value(0.93), run_time=1.59, rate_func=linear)


class S02TwoSchedules(SpokenScene):
    def construct(self):
        blue, green = hook_decks(fanned=True)
        timer, _ = kitchen_timer(3, initial=0.93)
        title, rule = film_title()
        parked = parked_decks()
        self.add(tabletop(), blue, green, timer, title, rule)
        self.at("one pass means")
        self.play(ReplacementTransform(blue, parked[0]), ReplacementTransform(green, parked[1]),
                  FadeOut(timer), FadeOut(title), FadeOut(rule), run_time=0.58)
        pass_label = text_at("1 pass", 0, -2.50, 34, color=BLUE)
        fronts = VGroup(*[card(a, BLUE, -4.83 + i * 1.93, -0.55, 1.72, 2.12)
                          for i, (a, _) in enumerate(BLUE_PAIRS)])
        backs = VGroup(*[card(b, BLUE, -4.83 + i * 1.93, -0.55, 1.72, 2.12)
                         for i, (_, b) in enumerate(BLUE_PAIRS)])
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in fronts],
                              lag_ratio=0.27), run_time=1.40)
        self.play(LaggedStart(*[flip(a, b, 0.31) for a, b in zip(fronts, backs)],
                              lag_ratio=0.68), FadeIn(pass_label), run_time=1.72)
        self.at("total practice equals")
        formula = text_at("total = passes × min/pass", 0, 0.86, 35)
        self.play(FadeIn(formula, shift=UP * 0.12), FadeOut(pass_label), run_time=0.67)
        self.play(FadeOut(backs), run_time=0.78)
        self.at("both decks get")
        small_timer, tick = kitchen_timer(3, radius=0.57, y=2.39)
        chunks = VGroup(T("3 passes", 32, PAPER), T("× 1 min/pass", 32, PAPER),
                        T("= 3 min", 32, GOLD)).arrange(RIGHT, buff=0.31).move_to(p(0, 1.30))
        self.play(FadeIn(small_timer), formula.animate.set_y(-0.03), run_time=0.67)
        self.at("three one")
        self.play(FadeIn(chunks[0], shift=UP * 0.12), tick.animate.set_value(0.46), run_time=1.12)
        self.at("times one equals")
        self.play(FadeIn(chunks[1], shift=UP * 0.12), tick.animate.set_value(0.68), run_time=0.81)
        self.at("equals three minutes")
        self.play(FadeIn(chunks[2], shift=UP * 0.12), tick.animate.set_value(0.88), run_time=0.59)
        self.play(FadeOut(formula), run_time=0.43)
        self.at("blue runs back")
        b, g, gaps, extras = schedule()
        labels = schedule_labels()
        self.play(LaggedStart(*[GrowFromEdge(t, LEFT) for t in b], lag_ratio=0.32),
                  run_time=1.06)
        self.play(FadeIn(labels[0]), run_time=0.34)
        self.at("and green has")
        self.play(LaggedStart(*[GrowFromEdge(m, LEFT) for m in (g[0], gaps[0], g[1], gaps[1], g[2])],
                              lag_ratio=0.39), FadeIn(time_scale()), run_time=1.18)
        self.play(FadeIn(labels[1]), FadeIn(extras), FadeIn(labels[2]), FadeIn(labels[3]),
                  run_time=0.55)
        self.play(*[Indicate(tile, color=GREEN, scale_factor=1.0) for tile in g],
                  FadeOut(chunks), run_time=0.53)
        self.finish()


class S03FadingAndIllusion(SpokenScene):
    def construct(self):
        layers, labels = VGroup(*schedule()), schedule_labels()
        timer, _ = kitchen_timer(3, radius=0.57, y=2.39, initial=0.88)
        computed = time_scale()
        self.add(tabletop(), parked_decks(), timer, layers, labels, computed)
        self.at("if practice time")
        self.play(*[Indicate(tile, color=GOLD, scale_factor=1.04) for tile in layers[2]], run_time=1.65)
        self.at("why should breaks matter")
        fresh = memory_card()
        self.play(FadeOut(layers), FadeOut(labels), FadeOut(timer), FadeOut(computed), run_time=0.48)
        self.play(FadeIn(fresh, shift=UP * 0.28), run_time=0.71)
        self.at("new memories begin")
        trail = memory_steps()
        schematic = table_scope()
        fading = fading_label()
        self.play(FadeIn(schematic), GrowFromEdge(trail[0], LEFT), run_time=1.12)
        self.at("as soon as practice")
        self.play(GrowFromEdge(trail[1], LEFT), FadeIn(fading), run_time=1.25)
        self.at("a pair you just saw")
        named = card("comb", GREY, -4.55, -0.54, 2.82, 3.02)
        self.play(flip(fresh, named, 1.22), trail[0].animate.set_fill(opacity=1))
        self.play(Indicate(named[0], color=GOLD, scale_factor=1.025), run_time=1.05)
        self.at("while it's fresh")
        self.play(GrowFromEdge(trail[2], LEFT), run_time=1.18)
        self.at("yet feeling smooth")
        veil, unknown, tomorrow = overnight()
        self.add(veil.set_fill(opacity=0))
        self.bring_to_front(trail[2])
        self.play(veil.animate.set_fill(opacity=0.91), trail[2].animate.set_fill(opacity=0.17),
                  run_time=2.42)
        self.at("memories stay tomorrow")
        self.play(FadeIn(unknown), FadeIn(tomorrow), run_time=0.83)
        self.finish()


class S04SpacedPractice(SpokenScene):
    def construct(self):
        b, g, gaps, extras = schedule()
        labels = schedule_labels()
        trail = memory_steps()
        trail[0].set_fill(opacity=1)
        trail[2].set_fill(opacity=0.17)
        veil, unknown, tomorrow = overnight()
        memory = VGroup(card("comb", GREY, -4.55, -0.54, 2.82, 3.02), trail[:2],
                        fading_label(), veil, trail[2], unknown, tomorrow, table_scope())
        self.add(tabletop(), parked_decks(), memory)
        greens, blue, breaks = spelling()
        spaced, days, total, moon = spelling_labels()
        self.at("spreading those same")
        self.play(FadeOut(memory), run_time=0.35)
        self.play(FadeIn(VGroup(b, g, gaps, extras, labels, time_scale())), run_time=0.38)
        self.play(FadeOut(extras), FadeOut(labels), run_time=0.59)
        self.at("is called spaced")
        self.play(FadeIn(spaced), run_time=0.80)
        self.at("think of spelling words")
        spelling_label = text_at("Spelling words", 0, 2.43, size=34, weight=BOLD)
        starts = practice_tiles(DAY_STARTS, GREEN_Y, DAY_UNIT, GREEN)
        self.play(FadeOut(b), FadeOut(gaps), ReplacementTransform(g, starts),
                  FadeIn(spelling_label), run_time=0.88)
        self.at("three days times")
        formula = VGroup(T("3 days", 34, PAPER), T("× 5 min/day", 34, PAPER),
                         T("= 15 min", 34, GOLD)).arrange(RIGHT, buff=0.32).move_to(p(0, 1.40))
        self.play(FadeIn(formula[0], shift=UP * 0.12), run_time=0.63)
        self.at("five minutes a day")
        self.play(FadeIn(formula[1], shift=UP * 0.12), ReplacementTransform(starts, greens),
                  FadeIn(days), FadeIn(breaks), run_time=0.88)
        self.at("equals 15 minutes")
        self.play(FadeIn(formula[2], shift=UP * 0.12), run_time=0.78)
        self.at("15 minutes in one night")
        self.play(GrowFromEdge(blue, LEFT), FadeIn(moon), run_time=1.31)
        self.play(FadeIn(total), run_time=0.42)
        self.at("just spaced apart")
        ghosts = VGroup()
        for tile in greens:
            ghost = Rectangle(width=tile.width - 0.035, height=0.67, color=GREEN, stroke_width=3.4)
            ghost.move_to(tile.get_center())
            ghosts.add(ghost)
        self.add(ghosts)
        self.play(*[ghost.animate.move_to(p(TRACK_X + (i + 0.5) * DAY_MIN * DAY_UNIT, -0.56))
                    for i, ghost in enumerate(ghosts)], run_time=1.30)
        self.at("the timing of practice")
        self.play(*[ghost.animate.move_to(tile.get_center()) for ghost, tile in zip(ghosts, greens)],
                  run_time=1.43)
        self.play(FadeOut(ghosts), FadeOut(formula), FadeOut(spelling_label), run_time=0.52)
        self.finish()


class S05WhyBreaksHelp(SpokenScene):
    def construct(self):
        greens, blue, breaks = spelling()
        spaced, days, total, moon = spelling_labels()
        _, g, gaps, _ = schedule()
        tag = time_scale()
        self.add(tabletop(), parked_decks(), greens, blue, breaks, spaced, days, total, moon, tag)
        self.at("why does returning")
        self.play(Transform(greens, g), FadeOut(blue), FadeOut(breaks), FadeOut(days),
                  FadeOut(total), FadeOut(moon), run_time=1.62)
        schematic = table_scope()
        self.play(FadeIn(gaps), swap(tag, schematic), run_time=0.92)
        self.at("several factors likely")
        intro = text_at("What may help", 0, 2.37, 34, weight=BOLD)
        self.play(FadeIn(intro, shift=UP * 0.12), FadeOut(spaced), run_time=0.73)
        factors = [
            ("fresh attention", picture("spark", 1.05, PAPER), -3.86),
            ("time between passes", picture("hourglass", 1.05, GOLD), 0),
            ("recalling a fading match",
             CurvedArrow(p(0.58, -0.27), p(-0.60, -0.27), angle=PI * 0.8,
                         color=GOLD, stroke_width=4, tip_length=0.21), 3.73),
        ]
        icons = VGroup()
        notes = VGroup()
        for phrase, art, x in factors:
            self.at(phrase)
            art.move_to(p(x, 0.62))
            label = fit_text(phrase, max_w=3.45, size=30, min_size=28, max_lines=2)
            label.move_to(p(x, -0.55))
            self.play(Create(art), run_time=0.50)
            self.play(FadeIn(label), run_time=0.32)
            icons.add(art)
            notes.add(label)
        self.at("timing is one part")
        left, right = neutral_pair()
        self.play(FadeOut(intro), FadeOut(icons), FadeOut(notes), run_time=0.41)
        self.play(FadeOut(greens), FadeOut(gaps), FadeIn(left, shift=DOWN * 0.38), run_time=1.40)
        self.at("what happens on each card")
        self.play(FadeIn(right, shift=DOWN * 0.35), FadeOut(schematic), run_time=1.31)
        self.finish()


class S06PredictRecall(SpokenScene):
    def construct(self):
        left, right = neutral_pair()
        top_decks = parked_decks()
        clock, progress = predict_timer()
        self.add(tabletop(), top_decks, left, right)
        self.at("picture two ways")
        self.play(FadeOut(top_decks), run_time=0.55)
        self.play(FadeIn(clock), progress.animate.set_value(0.27), run_time=0.97)
        self.at("for the same minutes")
        self.play(progress.animate.set_value(0.54), run_time=1.10)
        labels = choice_labels()
        side_a = paired_foldout()
        self.at("one way shows both")
        self.play(Transform(left, side_a[1]), GrowFromEdge(side_a[2], LEFT),
                  FadeIn(side_a[0]), run_time=1.40)
        self.play(FadeIn(labels[0]), run_time=0.55)
        self.at("the other shows only")
        self.play(FadeIn(hidden_choice(), shift=LEFT * 0.21), run_time=1.15)
        # Keep the tree in front as the hidden match slides out from behind it.
        self.bring_to_front(right)
        self.at("guess the hidden match")
        self.play(FadeIn(labels[1]), run_time=0.72)
        self.at("which way better prepares")
        self.play(FadeIn(predict_question()), run_time=0.67)
        self.play(Create(choice_ring(-2.91)), Create(choice_ring(2.72)),
                  progress.animate.set_value(0.73), run_time=1.12)
        self.at("memory for tomorrow", lead=-0.86)
        trays = choice_trays().set_z_index(0.5)
        labels.set_z_index(1)
        self.play(FadeIn(trays, rate_func=rush_into), run_time=1.16)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        self.add(predict_world())
        self.wait(float(os.environ["KX_DURATION"]))


def tomorrow_card():
    front = card("tree", GREEN, 4.78, -0.32, 2.01, 2.54)
    lab = text_at("tomorrow", 4.78, -2.08, size=28)
    return VGroup(front, lab)


def closed_book():
    cover = RoundedRectangle(width=3.27, height=1.91, corner_radius=0.14, color=GREEN,
                             stroke_width=4, fill_color=GREEN_FACE, fill_opacity=1)
    seam = Line(p(-1.31, -0.93), p(-1.31, 0.93), color=GREEN, stroke_width=3)
    pages = Line(p(-1.18, -0.69), p(1.40, -0.69), color=PAPER, stroke_width=3)
    return VGroup(cover, seam, pages).move_to(p(0.12, -0.63))


class S08RevealRetrieval(SpokenScene):
    def construct(self):
        _, left, back, current, trays, labels, lc, rc, prompt, clock = predict_world()
        self.add(tabletop(), left, back, current, trays, labels, lc, rc, prompt, clock)
        self.at("guessing before flipping")
        selected = choice_ring(2.72, GREEN, selected=True)
        self.play(ReplacementTransform(rc, selected),
                  left.animate.set_opacity(0.28), labels[0].animate.set_opacity(0.5), run_time=0.68)
        self.at("tomorrow's check shows")
        old = VGroup(left, back, trays, labels, lc, selected, prompt, clock)
        self.play(FadeOut(old), run_time=0.43)
        later = tomorrow_card()
        self.play(current.animate.move_to(p(-2.65, -0.32)),
                  FadeIn(later, shift=LEFT * 0.32), run_time=1.10)
        self.at("before you answer")
        arrow = Arrow(p(-1.07, -0.28), p(3.26, -0.28), buff=0, color=GOLD,
                      stroke_width=5.5, tip_length=0.23)
        self.play(GrowArrow(arrow), run_time=1.03)
        self.at("trying to pull")
        bubble = RoundedRectangle(width=2.17, height=1.36, corner_radius=0.49,
                                  color=GOLD, stroke_width=3.2, fill_color=DARK_SLATE,
                                  fill_opacity=1).move_to(p(-2.21, 2.27))
        bubbles = VGroup(Dot(p(-2.71, 1.44), 0.08, color=GOLD),
                         Dot(p(-2.81, 1.27), 0.051, color=GOLD))
        remembered = picture("comb", 0.69, color=GOLD).set_stroke(opacity=0.63).move_to(bubble)
        self.play(Create(bubble), FadeIn(bubbles), run_time=0.76)
        self.play(Create(remembered), run_time=1.30)
        self.at("before looking is")
        revealed = card("comb", GREEN, -2.65, -0.32)
        self.play(flip(current, revealed, 0.84))
        self.at("retrieval practice")
        term = text_at("retrieval practice", -2.65, -2.18, size=34, color=GREEN)
        self.play(FadeIn(term), run_time=0.69)
        book = closed_book()
        animal = picture("animal", height=1.30, color=PAPER).move_to(p(0.12, 1.28))
        self.at("it's like quizzing")
        self.play(FadeOut(bubble), FadeOut(bubbles), FadeOut(remembered), FadeOut(term),
                  FadeOut(later), FadeOut(arrow), ReplacementTransform(revealed, book),
                  run_time=0.85)
        self.at("animal names")
        self.play(FadeIn(animal, shift=UP * 0.26), run_time=0.80)
        self.at("you practice recalling")
        front = card("tree", GREEN, -2.65, -0.32)
        self.play(FadeOut(animal), ReplacementTransform(book, front), run_time=1.12)
        self.at("without seeing the answer")
        self.play(FadeIn(later, shift=LEFT * 0.24), run_time=0.86)
        self.at("just like tomorrow")
        self.play(GrowArrow(arrow), run_time=0.92)
        self.finish()


def break_tracks():
    left = -5.40
    height = 1.13
    x_of = lambda n: left + 0.92 * n
    short = practice_tiles((0, 2.12, 4.24), 1.15, 0.92, GREEN, start_x=left, height=height)
    long = practice_tiles((0, 3.08, 6.16), -1.46, 0.92, GREEN, start_x=left, height=height)
    short_gaps = VGroup(*[time_gap(a, b, 1.15, x_of=x_of, opacity=0.32, height=height)
                          for a, b in ((1, 2.12), (3.12, 4.24), (5.24, 7.0))])
    long_gaps = VGroup(*[time_gap(a, b, -1.46, x_of=x_of, opacity=0.40, height=height)
                         for a, b in ((1, 3.08), (4.08, 6.16), (7.16, 10.45))])
    sun = picture("sun", height=1.06, color=GOLD).move_to(p(1.82, 1.15))
    outline = RoundedRectangle(width=1.11, height=0.92, corner_radius=0.12,
                               color=GOLD, stroke_width=3).move_to(p(4.86, -1.46))
    rules = VGroup(Line(p(4.40, -1.30), p(5.31, -1.30), color=GOLD, stroke_width=2),
                   Line(p(4.64, -1.11), p(4.64, -0.87), color=GOLD, stroke_width=3.6),
                   Line(p(5.08, -1.11), p(5.08, -0.87), color=GOLD, stroke_width=3.6))
    calendar = VGroup(outline, rules, Dot(p(4.86, -1.58), 0.08, color=GOLD))
    return short, long, short_gaps, long_gaps, sun, calendar


class S09MatchBreakLength(SpokenScene):
    def construct(self):
        front = card("tree", GREEN, -2.65, -0.32)
        later = tomorrow_card()
        arrow = Arrow(p(-1.07, -0.28), p(3.26, -0.28), buff=0, color=GOLD,
                      stroke_width=5.5, tip_length=0.23)
        self.add(tabletop(), front, later, arrow)
        short, long, short_gaps, long_gaps, sun, calendar = break_tracks()
        self.at("when you pair breaks")
        self.play(FadeOut(arrow), ReplacementTransform(front, short[0]),
                  later.animate.shift(p(-2.66, 1.47)), run_time=1.35)
        self.at("how long should breaks")
        self.play(GrowFromEdge(short_gaps[0], LEFT), FadeIn(short[1]), run_time=1.16)
        self.at("break length depends")
        self.play(GrowFromEdge(short_gaps[1], LEFT), FadeIn(short[2]), run_time=1.00)
        self.play(FadeOut(later[1]), run_time=0.25)
        self.play(GrowFromEdge(short_gaps[2], LEFT), ReplacementTransform(later[0], sun),
                  run_time=1.40)
        self.play(FadeIn(table_scope()), run_time=0.42)
        self.at("five minute breaks")
        self.play(FadeIn(text_at("5-min breaks", -3.36, 2.13, color=GOLD)),
                  *[gap[0].animate.set_fill(opacity=0.69) for gap in short_gaps[:2]],
                  run_time=0.94)
        self.at("next day check")
        self.play(FadeIn(text_at("next-day check", 1.69, 2.11, 30)), run_time=1.0)
        self.at("a break that fits")
        self.play(LaggedStart(*[GrowFromEdge(m, LEFT) for m in
                              (long[0], long_gaps[0], long[1], long_gaps[1], long[2], long_gaps[2])],
                              lag_ratio=0.29), run_time=2.48)
        self.at("for a longer wait")
        self.play(Create(calendar), FadeIn(text_at("longer wait", 4.84, -2.36, 30)), run_time=0.88)
        self.finish()


def pockets_and_decks():
    parts = VGroup()
    for color, name, xpos in ((BLUE, "sun", -4.52), (GREEN, "tree", 1.88)):
        case = RoundedRectangle(width=2.15, height=1.34, corner_radius=0.12, stroke_color=color,
                                stroke_width=2.8, fill_color=DARK_SLATE, fill_opacity=1)
        case.move_to(p(xpos + 1.93, 1.86))
        flap = VMobject(stroke_color=color, stroke_width=2.4).set_points_as_corners([
            case.get_corner(UL) + p(0.13, -0.12), case.get_center() + DOWN * 0.13,
            case.get_corner(UR) + p(-0.13, -0.12),
        ])
        parts.add(VGroup(case, flap), deck(color, name, xpos, 1.78, 1.57, 1.08))
    return parts


SCORE_X = (-1.95, 1.22, 4.35)
SCORE_Y = (-1.40, -2.52)


def observation():
    headers = VGroup(*[text_at(title, x, -0.55, 29)
                       for title, x in zip(("right-away", "next-day", "change"), SCORE_X)])
    rows = VGroup()
    for color, y, name, fill in ((BLUE, SCORE_Y[0], "Blue deck", BLUE_FACE),
                                 (GREEN, SCORE_Y[1], "Green deck", GREEN_FACE)):
        band = RoundedRectangle(width=11.78, height=0.92, corner_radius=0.13, stroke_width=0,
                                fill_color=fill, fill_opacity=1).move_to(p(0, y))
        who = text_at(name, -4.43, y, 29, color)
        rows.add(VGroup(band, who))
    columns = VGroup()
    for x in SCORE_X:
        columns.add(VGroup(*[boxed_label("?", color=GREY, size=29, box=(1.51, 0.59),
                                        pad=0.13, fill_opacity=0.13).move_to(p(x, y))
                             for y in SCORE_Y]))
    return rows, headers, columns


def score_highlight(col, color=GOLD):
    return AnimationGroup(*[slot.box.animate.set_stroke(color, width=4) for slot in col])


def balance():
    stand = VGroup(Line(p(0, 0.08), p(0, 1.77), color=GREY, stroke_width=6),
                   Line(p(-0.70, 0.08), p(0.70, 0.08), color=GREY, stroke_width=6),
                   Dot(p(0, 1.77), radius=0.12, color=GOLD))
    beam = Line(p(-3.10, 1.77), p(3.10, 1.77), color=GOLD, stroke_width=4)
    pans = VGroup()
    for x in (-2.65, 2.65):
        left, right = p(x - 1.08, 0.72), p(x + 1.08, 0.72)
        hangers = VGroup(Line(p(x, 1.77), left, color=GREY, stroke_width=3),
                         Line(p(x, 1.77), right, color=GREY, stroke_width=3))
        dish = ArcBetweenPoints(left, right, angle=0.60, color=GOLD, stroke_width=3.4)
        pans.add(VGroup(hangers, dish))
    return stand, beam, pans


class S10FairTestAndLimits(SpokenScene):
    def construct(self):
        parts = pockets_and_decks()
        rows, headers, columns = observation()
        self.add(tabletop(), parts)
        self.at("count correct matches")
        self.play(FadeIn(rows, shift=UP * 0.18), run_time=0.94)
        self.at("right away and tomorrow")
        self.play(FadeIn(headers[0]), FadeIn(columns[0]), run_time=0.67)
        self.play(FadeIn(headers[1]), FadeIn(columns[1]), run_time=0.79)
        self.at("for both decks")
        self.play(FadeIn(headers[2]), FadeIn(columns[2]), run_time=0.70)
        self.at("subtract each deck's")
        formula = text_at("change = next-day − right-away", 0, 0.59, size=36)
        self.play(FadeIn(formula, shift=UP * 0.12), score_highlight(columns[0]), run_time=1.26)
        self.at("from its next day")
        self.play(score_highlight(columns[1]), score_highlight(columns[0], GREY), run_time=1.18)
        self.at("a drop gives")
        schematic = table_scope().move_to(p(4.40, 1.03))
        drop = text_at("drop = minus", 3.27, 1.83, 31, color=GOLD)
        bar = block(5.12, 1.84, 0.39, GOLD, height=1.16, fill=0.85)
        shorter = bar.copy().stretch(0.59, 1, about_edge=DOWN)
        # Clear the decks before the label appears in the same space.
        clear_decks = squish_rate_func(smooth, 0, 0.4)
        reveal_label = squish_rate_func(smooth, 0.4, 1)
        self.play(FadeOut(parts, rate_func=clear_decks),
                  Transform(bar.set_fill(opacity=0), shorter, introducer=True),
                  FadeIn(drop, rate_func=reveal_label), FadeIn(schematic, rate_func=reveal_label),
                  score_highlight(columns[2]), score_highlight(columns[1], GREY), run_time=0.60)
        self.at("one home game")
        stand, beam, pans = balance()
        line = text_at("One home game", 0, 2.67, size=34)
        self.play(FadeOut(formula), FadeOut(drop), FadeOut(bar), FadeOut(schematic),
                  FadeOut(rows), FadeOut(headers), FadeOut(columns), run_time=0.70)
        self.play(Create(stand), FadeIn(line), run_time=0.87)
        self.at("timing alone caused")
        uncertainty = text_at("timing alone?", 0, -1.21, size=34, color=GOLD)
        extend_beam = GrowFromCenter(beam, rate_func=squish_rate_func(smooth, 0, 0.45))
        draw_pans = [Create(pan, lag_ratio=0.25, rate_func=squish_rate_func(smooth, 0.4, 1))
                     for pan in pans]
        self.play(extend_beam, *draw_pans, FadeIn(uncertainty), run_time=1.07)
        self.at("different pairs")
        pairs = VGroup(card("sun", BLUE, -2.95, 0.94, 0.52, 0.44),
                       card("boot", BLUE, -2.35, 0.94, 0.52, 0.44))
        self.play(FadeIn(pairs), run_time=0.77)
        self.at("fixed deck order")
        order = T("1st→2nd", 28, PAPER, font="Avenir Next Condensed").move_to(p(2.65, 0.89))
        self.play(FadeIn(order), run_time=0.72)
        self.at("can still shift")
        tilt = -0.10
        right_anchor = p(2.65, 0)
        pan_shift = rotate_vector(right_anchor, tilt) - right_anchor
        self.play(Rotate(beam, angle=tilt, about_point=p(0, 1.77)),
                  VGroup(pans[0], pairs).animate.shift(-pan_shift),
                  VGroup(pans[1], order).animate.shift(pan_shift), run_time=1.03)
        self.finish()


class S11ReturnAndClose(SpokenScene):
    def construct(self):
        parts = pockets_and_decks()
        rows, headers, columns = observation()
        timer, progress = kitchen_timer(1, x=0.10, y=1.71, radius=0.71)
        # The recap uses one width for each of the six one-minute practice passes.
        bars = VGroup(
            practice_tiles(range(PASSES), BLUE_Y, 0.54, BLUE, start_x=-5.10),
            practice_tiles((0, 3.55, 7.10), BLUE_Y, 0.54, GREEN, start_x=0.15),
        )
        title = caption("Equal practice time", size=32, color=PAPER, y=-2.37).set_x(0)
        self.add(tabletop(), parts, timer)
        self.at("equal minutes can")
        self.play(FadeIn(title), LaggedStart(*[GrowFromEdge(tile, LEFT)
                  for run in bars for tile in run], lag_ratio=0.25), run_time=2.08)
        self.at("when practice spreads")
        unit = 0.54
        gaps = VGroup(*[time_gap(a, b, BLUE_Y, x_of=lambda minute: 0.15 + unit * minute,
                                 opacity=0.51, height=0.76)
                        for a, b in ((1, 3.55), (4.55, 7.10))])
        self.play(LaggedStart(*[GrowFromEdge(gap, LEFT) for gap in gaps],
                              lag_ratio=0.62), run_time=1.54)
        self.at("asks memory before")
        peek = card("tree", GREEN, 2.76, -0.38, w=1.69, h=1.26)
        self.play(FadeOut(bars), FadeOut(gaps), FadeOut(title), run_time=0.42)
        self.play(FadeIn(peek, shift=DOWN * 0.30), run_time=0.90)
        self.at("pairs generally last")
        self.play(peek.animate.move_to(parts[3][-1].get_center()), run_time=1.06)
        self.remove(peek)
        self.at("set the timer")
        self.play(progress.animate.set_value(0.96), run_time=0.93, rate_func=linear)
        self.at("deal both decks")
        dealt = VGroup(parts[1][-1].copy(), parts[3][-1].copy())
        self.add(dealt)
        self.play(dealt[0].animate.move_to(p(-3.19, -0.12)),
                  dealt[1].animate.move_to(p(3.07, -0.12)), run_time=0.91)
        self.at("and count what stays")
        self.play(FadeOut(dealt, shift=UP * 0.14), run_time=0.38)
        self.play(FadeIn(rows), FadeIn(headers), LaggedStart(*[FadeIn(col) for col in columns],
                  lag_ratio=0.26), run_time=1.21)
        self.finish()


class S12End(EndCard):
    LINE = "Spreading practice across breaks and recalling answers helps memories stay."
