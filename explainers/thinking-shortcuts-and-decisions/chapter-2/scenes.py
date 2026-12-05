"""Same Math, Different Words — chapter 2 of Shortcuts in Thinking and Making Decisions.

Colour map: TEXT/white for cues and people, slate blue for the decision hub and
bench, amber for shortcuts and coins, teal for checks and constants, green for
gain wording, coral red for loss wording, purple for minority choices.
"""
from bp_parts import *
from bp_style import EndCard


AMBER = GOLD
SLATE_BLUE = "#647DA8"
PURPLE = "#A888E0"
BENCH = "#263448"
GAIN_BED = "#2D412C"
LOSS_BED = "#482D31"
CHECK_BED = "#233D45"
MONEY_COLORS = (GREEN, RED)
OFFER_FILLS = ("#3C5738", "#654147")
LANES = (1.32, -1.32)
OFFER_LABELS = ("gain wording", "loss wording")
SNACK_LABELS = ("80% fruit ingredients", "20% other ingredients")
QUESTION = "Did wording cause the gap?"
QUESTION_STYLE = dict(y=3.03, color=TEXT, size=40)
FLIPS = (0, 1, 0, 0)
STARTS = (1_000, 2_000)
SURE = (500, -500)
GAMBLES = ((0, 1_000), (0, -1_000))


def xy(x, y):
    return np.array([x, y, 0.0])


def label(value, x, y, size=34, color=TEXT, weight=NORMAL):
    return T(value, size, color, weight=weight).move_to(xy(x, y))


def number(value, x, y, size=40, color=TEXT):
    return M(value, size, color).move_to(xy(x, y))


def plate(width, height, x, y, fill, rim=None, radius=0.20):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        fill_color=fill, fill_opacity=1,
        stroke_color=rim or fill, stroke_width=2.4 if rim else 0,
    ).move_to(xy(x, y))


def ribbon(width, height, x, y, color):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.20,
        fill_color=color, fill_opacity=1, stroke_width=0,
    ).move_to(xy(x, y))


def bench():
    """Fixed horizontal lane geometry, also used when returning to the money test."""
    return VGroup(*(ribbon(12.35, 2.02, 0, y, fill)
                    for y, fill in zip(LANES, (GAIN_BED, LOSS_BED)))).set_z_index(-4)


def decision_track():
    hub = plate(2.2, 4.66, -4.98, 0, BENCH, SLATE_BLUE, radius=0.55)
    routes = VGroup(ribbon(8.84, 2.02, 1.75, LANES[0], "#4D3D25"),
                    ribbon(8.84, 2.02, 1.75, LANES[1], CHECK_BED)).set_z_index(-4)
    entrances = VGroup(*[Line(xy(-4.98, y), xy(-2.72, y), color=c, stroke_width=5)
                         for y, c in zip(LANES, (AMBER, TEAL))])
    doors = VGroup(*[Circle(radius=0.37, stroke_color=c, stroke_width=3,
                            fill_color=BENCH, fill_opacity=1).move_to(xy(-4.98, y))
                     for y, c in zip(LANES, (AMBER, TEAL))])
    names = VGroup(label("fast shortcut", 1.78, LANES[0] + 0.53, color=AMBER),
                   label("slow check", 1.78, LANES[1] + 0.53, color=TEAL))
    return routes, VGroup(hub, entrances, doors, names)


def money_card(index, x=-4.16, highlighted=False):
    color, y = MONEY_COLORS[index], LANES[index]
    body = plate(3.35, 1.48, x, y, OFFER_FILLS[index] if highlighted else BG)
    money = label("£", x - 1.24, y, 47, color, BOLD)
    wording = label(OFFER_LABELS[index], x + 0.28, y, 28, TEXT, SEMIBOLD)
    return VGroup(body, money, wording)


def choice_port(index):
    x, y = 5.02, LANES[index]
    body = plate(1.70, 1.42, x, y, BG, MONEY_COLORS[index])
    track = Line(xy(x - 0.49, y - 0.35), xy(x + 0.49, y - 0.35),
                 color=GREY, stroke_opacity=0.65, stroke_width=6)
    return VGroup(body, track, label("?", x, y + 0.15, 45))


def check_sign(text):
    return boxed_label(text, TEAL, 30, pad=0.19).move_to(xy(-0.15, 0))


def language_links(cards, sign):
    paths = []
    for i, c in enumerate(cards):
        y = LANES[i]
        start = c.get_right() + RIGHT * 0.12
        corner = xy(-1.8, y)
        end = xy(-1.8, 0.0) + UP * (0.22 if i == 0 else -0.22)
        # Each offer reaches a different edge of the same check.
        dest = xy(sign.get_left()[0] - 0.08, end[1])
        path = VMobject(color=TEAL, stroke_width=3)
        path.set_points_as_corners([start, corner, end, dest])
        paths.append(path)
    return VGroup(*paths)


def money_world(highlighted=False):
    lanes = bench()
    cards = VGroup(*(money_card(i, highlighted=highlighted) for i in range(2)))
    ports = VGroup(*(choice_port(i) for i in range(2)))
    sign = check_sign("same total")
    links = language_links(cards, sign)
    return lanes, cards, ports, sign, links, scope_tag()


def group_cluster(i, count):
    y = LANES[i]
    dots = VGroup(*(Dot(xy(-4.92 + col * 0.30, y + 0.37 - row * 0.37),
                        radius=0.079, color=TEXT)
                    for row in range(3) for col in range(3)))
    return dots, label(f"{count} people", -3.04, y, 30)


def input_slot(i):
    y = LANES[i]
    body = plate(3.35, 1.48, -0.10, y, BG, TEAL)
    slots = VGroup(*(Line(xy(x - 0.32, y - 0.10), xy(x + 0.32, y - 0.10),
                          color=TEAL, stroke_width=4) for x in (-1.08, -0.10, 0.88)))
    return VGroup(body, slots)


def calculation_plate():
    return plate(12.78, 4.98, 0, 0, BG, TEAL).set_z_index(-5)


def offer_equation(i, amount, y=None, size=35):
    """Typeset a start, signed change and computed final amount as separate slots."""
    y = LANES[i] if y is None else y
    sign = "−" if i else "+"
    return VGroup(
        number(f"{STARTS[i]:,}", -2.66, y, size),
        number(f"{sign} {abs(amount):,}", -0.62, y, size, MONEY_COLORS[i]),
        number("=", 0.92, y, size),
        number(f"{STARTS[i] + amount:,}", 2.45, y, size, TEXT),
    )


def arithmetic_tiles(i):
    y = LANES[i]
    fill = ("#496643", "#75454A")[i]
    return VGroup(*(ribbon(width, 1.22, x, y, fill)
                    for x, width in ((-2.66, 1.65), (-0.62, 1.9), (1.97, 2.89)))).set_z_index(-2)


def option_name(text, i):
    return label(text, -5.34 if text == "Flip" else -4.72, LANES[i], 31, TEXT, SEMIBOLD)


def flip_indicator(i):
    y = LANES[i]
    stem = VGroup(Line(xy(-4.81, y), xy(-3.83, y), color=AMBER, stroke_width=2.8),
                  Line(xy(-3.83, y - 0.46), xy(-3.83, y + 0.46), color=AMBER, stroke_width=2.8))
    tips = VGroup(*(Line(xy(-3.83, y + offset), xy(-3.62, y + offset),
                         color=AMBER, stroke_width=2.8) for offset in (-0.46, 0.46)))
    chances = VGroup(*(number("50%", -4.40, y + offset, 28, AMBER)
                       for offset in (-0.46, 0.46)))
    return VGroup(stem, tips), chances


def equality_link():
    return VGroup(
        Line(xy(2.45, -0.97), xy(2.45, -0.39), color=TEAL, stroke_width=5),
        number("=", 2.45, 0, 36, TEAL),
        Line(xy(2.45, 0.39), xy(2.45, 0.97), color=TEAL, stroke_width=5),
    )


def matching_totals():
    return VGroup(*(offer_equation(i, SURE[i])[-1] for i in range(2)))


def study_board():
    return plate(12.35, 5.1, 0, 0.06, BENCH).set_z_index(-3)


def replication_summary():
    return VGroup(label("Across countries and questions", 0, 1.64, 37),
                  label("77% of choice shifts", 0, 0.06, 61, TEXT, BOLD),
                  label("smaller than in 1979", 0, -1.49, 41, TEAL, SEMIBOLD))


def trends_picture():
    """An illustrative 80/20 split, with the observed minority range labelled separately."""
    border = plate(12.35, 4.82, 0, 0, BENCH, TEAL)
    majority = ribbon(8.62, 2.38, -1.08, 0.02, "#40536B")
    minority = ribbon(2.10, 2.38, 4.43, 0.02, "#523F70")
    dots = VGroup(*(Dot(xy(-4.67 + c * 1.03, -0.38 + r * 0.83), radius=0.115,
                        color=TEXT) for r in range(2) for c in range(8)))
    others = VGroup(*(Dot(xy(4.04 + c * 0.78, -0.38 + r * 0.83), radius=0.115,
                          color=PURPLE) for r in range(2) for c in range(2)))
    return border, majority, minority, dots, others


def trend_guide():
    return label("Group trend, not every person", 0, 1.82, 37, TEAL, SEMIBOLD)


def minority_range():
    return (plate(3.54, 0.83, 4.00, -1.75, "#6E568D"),
            number("8% to 31%", 4.00, -1.75, 38))


def snack_icon(x, y, scale=1.0):
    """Same notional snack, regardless of label wording or photo treatment."""
    wrapper = plate(2.06, 0.83, 0, 0, "#C5AD78", AMBER, radius=0.12)
    seam = VGroup(*(Line(xy(s * 0.78, -0.31), xy(s * 0.78, 0.31),
                         color="#756044", stroke_width=2.5) for s in (-1, 1)))
    center = plate(1.13, 0.59, 0, 0, "#826146", radius=0.09)
    pieces = VGroup(*(Circle(radius=0.048, stroke_width=0, fill_opacity=1,
                             fill_color="#E9CF96").move_to(xy(a, b))
                      for a, b in ((-0.37, -0.08), (-0.19, 0.11), (0.02, -0.12),
                                   (0.18, 0.09), (0.36, -0.04))))
    return VGroup(wrapper, seam, center, pieces).scale(scale).move_to(xy(x, y))


def snack_labels():
    return VGroup(*(boxed_label(s, c, size=31, pad=0.24).move_to(xy(-2.72, y))
                    for s, c, y in zip(SNACK_LABELS, MONEY_COLORS, LANES)))


def ingredients(i):
    """Both builds use identical widths because both labels describe the same snack."""
    x0, y, full, h = -0.06, LANES[i], 3.46, 0.79
    fruit = Rectangle(width=full * 0.8, height=h, stroke_width=0,
                      fill_color=GREEN, fill_opacity=0.83).move_to(xy(x0 + full * 0.4, y))
    other = Rectangle(width=full * 0.2, height=h, stroke_width=0,
                      fill_color=RED, fill_opacity=0.90).move_to(xy(x0 + full * 0.9, y))
    return fruit, other


def weight_math():
    return VGroup(number("80%", -2.45, -2.91, 38, GREEN),
                  number("+ 20%", 0, -2.91, 38, RED),
                  number("= 100%", 2.69, -2.91, 38, TEAL))


def weight_heading():
    check = boxed_label("By weight", TEXT, size=37, box=(4.72, 0.78), stroke=0)
    check.box.set_fill(CHECK_BED, opacity=1)
    return check.move_to(xy(0, 2.97))


def independent_variable():
    return label("Independent variable", 0, 0, 33, TEAL, SEMIBOLD)


def snack_panels():
    panels = TwoPanel("Group 1", "Group 2", colors=MONEY_COLORS,
                      top=2.42, bottom=-2.89, gap=0.56, width=12.36, size=32)
    for frame, bed in zip((panels.left_frame, panels.right_frame), (GAIN_BED, LOSS_BED)):
        frame.set_fill(bed, opacity=1)
        frame.set_z_index(-3)
    panels.left_head.set_color(TEXT)
    panels.right_head.set_color(TEXT)
    return panels


def snack_panel_x(i):
    return (-3.23, 3.23)[i]


def panel_wording(i):
    return label(SNACK_LABELS[i], snack_panel_x(i), 1.29, 31)


def photo(x, y, alternate=False):
    fill, border = ("#493D66", "#B4A1E3") if alternate else ("#B99651", "#FFE2A1")
    frame = plate(2.03, 1.14, x, y, fill, border, radius=0.13)
    bar = snack_icon(x, y, 0.66)
    if alternate:
        bar.rotate(-0.20)
    return VGroup(frame, bar)


def room(x, y, noisy=False):
    color = RED if noisy else TEAL
    body = plate(1.55, 1.08, x, y, BG, color, radius=0.13)
    door = Rectangle(width=0.45, height=0.65, stroke_color=TEXT, stroke_width=2.5)
    door.move_to(xy(x - 0.13, y - 0.02))
    handle = Dot(xy(x - 0.02, y - 0.04), radius=0.025, color=TEXT)
    if not noisy:
        return VGroup(body, door, handle)
    waves = VGroup(*(Arc(radius=r, start_angle=-0.79, angle=1.58,
                         arc_center=xy(x + 0.16, y + 0.02),
                         color=color, stroke_width=3.0) for r in (0.22, 0.40)))
    return VGroup(body, door, handle, waves)


def room_cue(i):
    x = snack_panel_x(i)
    return VGroup(room(x + 1.45, 0.22, noisy=bool(i)),
                  label(("Quiet room", "Noisy hallway")[i], x + 1.45, -0.66, 28))


def photo_cue(i):
    x = snack_panel_x(i)
    return VGroup(photo(x - 1.45, 0.22, alternate=bool(i)),
                  label(("Bright photo", "Different photo")[i], x - 1.45, -0.66, 28))


def rating_position(x, value, y=-1.78):
    return xy(x + (value - 3) * 0.64, y)


def rating_axis(x, y=-1.78, title="Health rating"):
    line = Line(rating_position(x, 1, y), rating_position(x, 5, y),
                color=TEXT, stroke_opacity=0.7, stroke_width=3.2)
    dots = VGroup(*(Dot(rating_position(x, i, y), radius=0.045, color=TEXT) for i in range(1, 6)))
    axis = VGroup(line, dots, label("1", x - 1.28, y - 0.43, 29),
                  label("5", x + 1.28, y - 0.43, 29))
    if title:
        axis.add(label(title, x, y + 0.54, 28))
    return axis


def rating_marker(i, value):
    return Dot(rating_position(snack_panel_x(i), value), radius=0.117,
               color=MONEY_COLORS[i], stroke_color=TEXT, stroke_width=2.5)


def predict_question():
    q = question_card(QUESTION, ["○ Yes", "○ No"], chips_at=ORIGIN,
                      chip_size=30, **QUESTION_STYLE)
    q.chips.arrange(RIGHT, buff=0.35).move_to(xy(-0.40, -3.37))
    q.tray = plate(4.88, 0.80, -0.40, -3.37, "#36455D").set_z_index(-2)
    q.add(q.tray)
    return q


def classroom_setup():
    return (snack_panels(), VGroup(*(panel_wording(i) for i in range(2))),
            [photo_cue(i) for i in range(2)], [room_cue(i) for i in range(2)],
            [rating_axis(snack_panel_x(i)) for i in range(2)],
            [rating_marker(i, v) for i, v in enumerate((4.1, 3.1))])


def timer(x, y):
    face = Circle(radius=0.48, color=TEAL, stroke_width=3).move_to(xy(x, y))
    arms = VGroup(Line(xy(x, y), xy(x, y + 0.26), color=TEXT, stroke_width=3),
                  Line(xy(x, y), xy(x + 0.22, y - 0.10), color=TEXT, stroke_width=3))
    top = Line(xy(x - 0.13, y + 0.59), xy(x + 0.13, y + 0.59), color=TEAL, stroke_width=4)
    return VGroup(face, arms, top)


def shared_cue(kind):
    content = VGroup()
    for i in range(2):
        x = snack_panel_x(i)
        if kind == "Snack photo":
            content.add(photo(x, 0.02))
        elif kind == "Rating scale":
            content.add(rating_axis(x, 0.03, "1 to 5"))
        elif kind == "Quiet room":
            content.add(room(x, 0.02))
        else:
            content.add(timer(x, 0.02))
    return VGroup(content, label(kind, -0.40, -3.36, 33, TEAL, SEMIBOLD))


def coin_face():
    coin = Circle(radius=0.50, color=AMBER, stroke_width=4, fill_color="#554224", fill_opacity=1)
    inset = Circle(radius=0.36, color=AMBER, stroke_width=1.5)
    return VGroup(coin, inset)


def flip_face(outcome):
    return label(("Heads", "Tails")[outcome], -3.25, 0.85 if outcome == 0 else -0.85, 29)


def sort_world():
    """The common entry point is the coin; each flip sends one volunteer along a route."""
    tracks = bench()
    volunteers = VGroup(*(Dot(xy(-5.20 + (i % 2) * 0.49, 0.14 - (i // 2) * 0.28),
                              radius=0.115, color=TEXT) for i in range(len(FLIPS))))
    paths = VGroup(*(VMobject(color=c, stroke_width=3.2).set_points_as_corners(
        [xy(-2.69, 0), xy(-1.53, 0), xy(-0.54, y), xy(0.44, y)])
        for c, y in zip(MONEY_COLORS, LANES)))
    return tracks, volunteers, paths


def assigned_place(outcome, order):
    return xy(1.05 + order * 0.49, LANES[outcome])


def fair_ratings():
    lanes = bench()
    axes = VGroup(*(rating_axis(1.4, y - 0.22, title=None) for y in LANES))
    markers = VGroup(*(Dot(rating_position(1.4, v, y - 0.22), radius=0.115,
                           color=c, stroke_color=TEXT, stroke_width=2.5)
                       for y, v, c in zip(LANES, (4.1, 3.1), MONEY_COLORS)))
    names = VGroup(*(label(s, -3.43, y, 30, TEXT)
                     for s, y in zip(SNACK_LABELS, LANES)))
    names.add(label("Health rating", 4.54, LANES[0], 30))
    return lanes, axes, markers, names


def rating_gap(markers):
    upper, lower = (m.get_center() for m in markers)
    start, stop = lower[0], upper[0]
    return VGroup(
        DashedLine(upper + DOWN * 0.18, xy(stop, 0.09), color=TEAL, stroke_width=2.4),
        DashedLine(lower + UP * 0.18, xy(start, -0.09), color=TEAL, stroke_width=2.4),
        Line(xy(start, 0), xy(stop, 0), color=TEAL, stroke_width=4),
        *(Line(xy(x, -0.10), xy(x, 0.10), color=TEAL, stroke_width=3) for x in (start, stop)),
    )


class S00LinkAndHook(SpokenScene):
    def construct(self):
        routes, track = decision_track()
        cue1 = Dot(xy(-4.98, LANES[0]), radius=0.125, color=TEXT)
        cue2 = Dot(xy(-4.98, LANES[1]), radius=0.125, color=TEXT)
        tag = scope_tag()
        self.add(routes, track, cue1, cue2, tag)
        self.at("Fast shortcuts")
        self.play(cue1.animate.move_to(xy(4.75, LANES[0])), run_time=1.75, rate_func=rush_into)
        self.at("slow checks")
        self.play(cue2.animate.move_to(xy(4.75, LANES[1])), run_time=1.06, rate_func=linear)
        lanes, cards, ports, sign, links, _ = money_world()
        self.at("surface labels")
        self.play(FadeOut(track), FadeOut(cue1), FadeOut(cue2),
                  Transform(routes, lanes), run_time=0.59)
        self.play(FadeIn(cards), run_time=0.42)
        q = question_card("Can words shift choices?", y=3.01, color=TEXT, size=42)
        self.play(FadeIn(q), run_time=0.37)
        self.at("end with identical")
        self.play(Create(links), run_time=0.76)
        self.play(FadeIn(sign), run_time=0.50)
        self.at("as a gain")
        self.play(cards[0][0].animate.set_fill(OFFER_FILLS[0]), run_time=0.77)
        self.at("a loss")
        self.play(cards[1][0].animate.set_fill(OFFER_FILLS[1]), run_time=0.85)
        self.at("researchers test")
        self.play(GrowFromCenter(ports[0][0]), GrowFromCenter(ports[1][0]), run_time=0.88)
        self.at("words alone shift")
        self.play(FadeIn(VGroup(*ports[0][1:], *ports[1][1:])), run_time=1.22)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Shortcuts in Thinking and Making Decisions"
    TITLE = "Same Math, Different Words"

    def construct(self):
        lanes, cards, ports, _, _, tag = money_world(highlighted=True)
        title = fit_text(self.TITLE, max_w=11.1, size=53, min_size=44,
                         font=TITLE_FONT, max_lines=1).move_to(xy(-0.10, 0))
        backing = plate(11.66, 0.95, -0.10, 0, BG)
        # Present the title over the same offers, with the middle of the bench clear.
        self.add(lanes, cards, ports, tag, backing, title)
        self.wait(self.narration_s)


class S02MatchedChoiceSetup(SpokenScene):
    def construct(self):
        lanes, cards, ports, sign, links, tag = money_world(highlighted=True)
        self.add(lanes, cards, ports, sign, links, tag)
        self.at("In 1979")
        year = label("1979", 0, 2.98, 43, TEXT, BOLD)
        names = label("Kahneman and Tversky", 0, 2.98, 40, TEXT, SEMIBOLD)
        self.play(FadeIn(year), run_time=0.65)
        self.at("Daniel Kahneman")
        self.play(swap(year, names, run_time=1.16))
        self.at("separate groups")
        self.play(FadeOut(links), FadeOut(sign), run_time=0.47)
        self.play(*(cards[i].animate.move_to(xy(1.45, LANES[i])) for i in range(2)), run_time=1.36)
        self.at("match choice questionnaire")
        method = label("Matched-choice questionnaire", 0, 2.98, 39, TEXT, SEMIBOLD)
        self.play(swap(names, method, run_time=0.88))
        upper, upper_name = group_cluster(0, 70)
        lower, lower_name = group_cluster(1, 68)
        self.at("of 70")
        self.play(LaggedStartMap(GrowFromCenter, upper, lag_ratio=0.08),
                  FadeIn(upper_name), run_time=0.79)
        self.at("and 68")
        self.play(LaggedStartMap(GrowFromCenter, lower, lag_ratio=0.08),
                  FadeIn(lower_name), run_time=1.03)
        self.at("students and teachers")
        people = label("Students and teachers", 0, 2.98, 39)
        self.play(swap(method, people, run_time=0.90))
        self.at("imaginary money choices")
        money = caption("Imaginary money", 32, TEXT)
        self.play(FadeIn(money), *(cards[i].animate.move_to(xy(0.24, LANES[i]))
                                   for i in range(2)), run_time=1.55)
        self.at("Israeli pounds")
        currency = caption("Imaginary Israeli pounds", 32, TEXT)
        self.play(swap(money, currency, run_time=0.96))
        self.at("Finding each ending")
        slot0, slot1 = (input_slot(i) for i in range(2))
        self.play(FadeOut(VGroup(upper, upper_name, lower, lower_name, people, currency)), run_time=0.51)
        self.play(*(cards[i].animate.move_to(xy(-0.10, LANES[i])) for i in range(2)), run_time=1.03)
        self.play(FadeOut(cards), run_time=0.35)
        self.play(FadeIn(slot0), FadeIn(slot1), run_time=0.66)
        self.at("final total check")
        self.play(FadeIn(check_sign("final-total check")), run_time=0.88)
        self.finish()


class S03SameMathCheck(SpokenScene):
    def construct(self):
        lanes, ports = bench(), VGroup(*(choice_port(i) for i in range(2)))
        sign = check_sign("final-total check")
        slots = VGroup(*(input_slot(i) for i in range(2)))
        schematic = scope_tag()
        self.add(lanes, ports, sign, slots, schematic)
        heading = label("Final-total check", -0.40, 2.98, 40, TEAL, SEMIBOLD)
        computed = scope_tag("computed")
        sure0 = offer_equation(0, SURE[0])
        sure1 = offer_equation(1, SURE[1])
        sure_names = [option_name("Sure", i) for i in range(2)]
        cells0, cells1 = (arithmetic_tiles(i) for i in range(2))
        self.at("Group 1 adds")
        self.play(FadeOut(slots), FadeOut(sign), run_time=0.42)
        self.remove(schematic)
        self.play(FadeIn(calculation_plate()), FadeIn(heading), FadeIn(computed), run_time=0.40)
        self.at("adds 500")
        self.play(GrowFromEdge(cells0[1], LEFT), FadeIn(sure0[1]), run_time=0.48)
        self.at("to 1")
        self.play(GrowFromEdge(cells0[0], LEFT), FadeIn(sure0[0]), run_time=0.55)
        self.at("for sure 1")
        self.play(GrowFromEdge(cells0[2], LEFT), FadeIn(sure_names[0]),
                  FadeIn(sure0[2]), FadeIn(sure0[3]), run_time=0.96)

        flip0 = [offer_equation(0, a, LANES[0] + d, size=33)
                 for a, d in zip(GAMBLES[0], (0.46, -0.46))]
        flip1 = [offer_equation(1, a, LANES[1] + d, size=33)
                 for a, d in zip(GAMBLES[1], (0.46, -0.46))]
        flip_name0, flip_name1 = [option_name("Flip", i) for i in range(2)]
        (branches0, odds0), (branches1, odds1) = (flip_indicator(i) for i in range(2))
        self.at("Its flip adds")
        self.play(FadeOut(VGroup(sure_names[0], *sure0, *cells0)), run_time=0.33)
        self.play(FadeIn(flip_name0), Create(branches0), FadeIn(odds0), run_time=0.42)
        self.play(FadeIn(flip0[0][0]), FadeIn(flip0[0][1]), run_time=0.44)
        self.at("or 1 000 leaving")
        self.play(FadeIn(flip0[1][0]), FadeIn(flip0[1][1]), run_time=0.46)
        self.at("leaving 1 or")
        self.play(LaggedStart(*(FadeIn(m) for eq in flip0 for m in eq[2:]), lag_ratio=0.23), run_time=1.1)

        self.at("starts at 2")
        self.play(FadeOut(VGroup(flip_name0, branches0, odds0,
                                 *(m for eq in flip0 for m in eq))),
                  GrowFromEdge(cells1[0], LEFT), FadeIn(sure1[0]), run_time=0.64)
        self.at("Subtract 500", lead=0.43)
        self.play(GrowFromEdge(cells1[1], LEFT), FadeIn(sure1[1]),
                  FadeIn(sure_names[0]), FadeIn(sure0), run_time=0.35)
        self.play(GrowFromEdge(cells1[2], LEFT), FadeIn(sure_names[1]),
                  FadeIn(sure1[2]), FadeIn(sure1[3]), run_time=0.35)
        self.at("or 0 or", lead=0)
        self.play(FadeOut(VGroup(sure_names[1], *sure1, *cells1)), run_time=0.32)
        self.play(FadeIn(flip_name1), Create(branches1), FadeIn(odds1), run_time=0.45)
        self.play(FadeIn(flip1[0]), run_time=0.34)
        self.at("for the flip")
        self.play(FadeOut(VGroup(sure_names[0], sure0)), FadeIn(flip1[1]), run_time=0.36)
        self.play(FadeIn(flip_name0), Create(branches0), FadeIn(odds0),
                  *(FadeIn(eq) for eq in flip0), run_time=0.43)
        self.at("Totals match")
        self.play(FadeOut(VGroup(flip_name1, branches1, odds1, *flip1,
                                 flip_name0, branches0, odds0, *flip0)), run_time=0.35)
        self.play(FadeIn(sure0[3]), FadeIn(sure1[3]), Create(equality_link()), run_time=0.80)
        self.finish()


class S04ReplicationCheck(SpokenScene):
    def construct(self):
        lanes, board = bench(), study_board()
        ports = VGroup(*(choice_port(i) for i in range(2)))
        totals, link = matching_totals(), equality_link()
        heading = label("Final-total check", -0.40, 2.98, 40, TEAL, SEMIBOLD)
        surround, tag = calculation_plate(), scope_tag("computed")
        self.add(surround, lanes, ports, totals, link, heading, tag)
        self.at("Groups differed")
        self.play(Indicate(ports[0][0], color=GREEN, scale_factor=1),
                  Indicate(ports[1][0], color=RED, scale_factor=1), run_time=1.45)
        self.at("Did that pattern")
        question = label("Did that pattern return?", -0.40, 2.98, 40)
        self.play(swap(heading, question, run_time=0.76))
        self.at("In 2020")
        year = label("2020", 0, 2.97, 45, TEAL, BOLD)
        self.play(FadeOut(VGroup(ports, totals, link, question, lanes, surround)),
                  FadeIn(board), run_time=0.47)
        self.play(FadeIn(year), run_time=0.46)
        self.at("researchers tested")
        people = label("4,098 people", 0, 0.67, 68)
        self.play(FadeIn(people), run_time=1.34)
        dots = VGroup(*(Dot(xy((i - 9) * 0.54, 0.99), radius=0.115, color=TEXT)
                        for i in range(19)))
        countries = label("19 countries", 0, 0.36, 31)
        self.at("across 19 countries")
        self.play(people.animate.scale(0.64).set_y(1.88), run_time=0.48)
        self.play(LaggedStartMap(GrowFromCenter, dots, lag_ratio=0.10),
                  FadeIn(countries), run_time=1.88)
        self.at("patterns repeated")
        self.play(FadeOut(people), countries.animate.shift(UP * 0.67),
                  dots.animate.shift(UP * 0.67), run_time=0.54)
        centers = [xy((i - 8) * 0.66, 0.04) for i in range(17)]
        tiles = VGroup(*(Square(side_length=0.58, stroke_width=0,
                                fill_opacity=1, fill_color="#576478").move_to(p)
                         for p in centers))
        self.play(FadeIn(tiles), run_time=0.38)
        self.at("16 of 17")
        self.play(LaggedStart(*(cell.animate.set_fill(TEAL) for cell in tiles[:16]),
                             lag_ratio=0.11), run_time=2.03)
        self.at("Divide 16")
        formula = label("replicated ÷ total", 0, -0.97, 36, TEXT)
        self.play(FadeIn(formula), run_time=0.82)
        result = number(f"16 ÷ 17 ≈ {16 / 17:.0%}", 0, -1.80, 46)
        result_plate = plate(6.80, 0.85, 0, -1.80, "#365A67")
        self.at("for about")
        self.play(GrowFromEdge(result_plate, LEFT), FadeIn(result), run_time=0.94)
        self.at("Shifts varied")
        self.play(FadeOut(formula), FadeOut(result_plate), FadeOut(result), run_time=0.61)
        summary = replication_summary()
        self.at("Across countries and")
        self.play(FadeOut(VGroup(dots, countries, tiles, year, tag)), run_time=0.42)
        self.play(FadeIn(summary[0]), run_time=0.50)
        self.at("77 %")
        self.play(FadeIn(summary[1]), run_time=1.36)
        self.at("smaller than in")
        self.play(FadeIn(summary[2]), run_time=1.33)
        self.finish()


class S05GroupTrendsVsIndividuals(SpokenScene):
    def construct(self):
        board, summary = study_board(), replication_summary()
        self.add(board, summary)
        frame, majority, minority, dots, others = trends_picture()
        self.at("most people lean")
        self.play(FadeOut(summary), run_time=0.47)
        self.remove(board)
        self.add(frame, scope_tag())
        self.play(GrowFromEdge(majority, LEFT), run_time=0.84)
        for dot in dots:
            dot.origin = dot.get_center().copy()
            dot.shift(RIGHT * 0.72)
        self.play(LaggedStart(*(dot.animate.move_to(dot.origin) for dot in dots),
                             lag_ratio=0.08), run_time=1.48)
        self.at("every individual choice")
        self.play(GrowFromEdge(minority, RIGHT), run_time=0.74)
        for dot in others:
            dot.origin = dot.get_center().copy()
            dot.shift(LEFT * 0.27)
        self.play(LaggedStart(*(dot.animate.move_to(dot.origin) for dot in others),
                             lag_ratio=0.16), run_time=1.16)
        self.at("row of the lesson")
        minor_label = label("Less popular option", 2.64, 1.80, 33, PURPLE, SEMIBOLD)
        self.play(FadeIn(minor_label), run_time=0.71)
        self.at("8 to 31 percent")
        range_plate, interval = minority_range()
        self.play(GrowFromEdge(range_plate, LEFT), FadeIn(interval), run_time=1.05)
        self.at("less popular option")
        self.play(Indicate(minority, color="#68518A", scale_factor=1), run_time=1.39)
        self.at("Fair tests isolate")
        self.play(FadeOut(minor_label), run_time=0.52)
        guide = trend_guide()
        self.play(FadeIn(guide), run_time=0.84)
        self.at("equal totals")
        self.play(Indicate(frame, color=TEAL, scale_factor=1), run_time=1.65)
        self.at("every person")
        self.play(Indicate(others, color=PURPLE, scale_factor=1.14), run_time=0.85)
        self.finish()


class S06ClassroomDesignSetup(SpokenScene):
    def construct(self):
        lanes, cards, _, _, _, tag = money_world()
        previous = VGroup(*trends_picture(), trend_guide(), *minority_range())
        self.add(previous, tag)
        self.at("same test bench")
        self.play(FadeOut(previous), FadeIn(lanes), run_time=0.52)
        self.play(FadeIn(cards), run_time=0.48)
        snacks = VGroup(*(snack_icon(0.28, y, 1.47) for y in LANES))
        self.at("classroom snack")
        self.play(FadeOut(cards[0][1]), FadeOut(cards[0][2]),
                  FadeOut(cards[1][1]), FadeOut(cards[1][2]), run_time=0.49)
        self.play(*(ReplacementTransform(cards[i][0], snacks[i]) for i in range(2)), run_time=1.55)
        fruit, other = (VGroup(*tiles) for tiles in zip(*(ingredients(i) for i in range(2))))
        math = weight_math()
        self.at("80 % fruit")
        self.play(*(snack.animate.set_x(-1.88) for snack in snacks), run_time=0.64)
        self.play(*(GrowFromEdge(bar, LEFT) for bar in fruit), FadeIn(math[0]), run_time=1.24)
        self.at("20 % other")
        self.play(*(GrowFromEdge(bar, LEFT) for bar in other), FadeIn(math[1]), run_time=1.42)
        self.at("100 % by")
        weight_check = weight_heading()
        self.play(GrowFromEdge(weight_check.box, LEFT), FadeIn(weight_check.label),
                  FadeIn(math[2]), run_time=1.22)
        wordings = snack_labels()
        self.at("the label wording")
        self.play(*(snacks[i].animate.set_x(2.61) for i in range(2)),
                  FadeOut(fruit), FadeOut(other), run_time=0.94)
        self.play(LaggedStart(*(FadeIn(w) for w in wordings), lag_ratio=0.30), run_time=1.14)
        self.at("change on purpose")
        self.play(Indicate(wordings[0][0], color=GREEN, scale_factor=1),
                  Indicate(wordings[1][0], color=RED, scale_factor=1), run_time=0.99)
        self.at("independent variable")
        self.play(FadeIn(independent_variable()), run_time=0.91)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        panels, wording, photos, rooms, axes, markers = classroom_setup()
        tag = scope_tag()
        lanes = bench()
        recap = VGroup(snack_labels(), weight_math(), weight_heading(), independent_variable())
        snacks = VGroup(*(snack_icon(2.61, y, 1.47) for y in LANES))
        self.add(lanes, snacks, recap, tag)
        self.at("Suppose Group 1")
        self.play(FadeOut(recap), FadeOut(lanes), run_time=0.46)
        self.play(FadeIn(panels), *(snack.animate.scale(0.66 / 1.47).move_to(
                    xy(snack_panel_x(i) - 1.45, 0.22)) for i, snack in enumerate(snacks)),
                  run_time=0.82)
        self.at("fruit label")
        self.play(FadeIn(wording[0]), run_time=0.52)
        self.at("a bright")
        self.remove(snacks[0])
        self.play(FadeIn(photos[0][0]), run_time=0.41)
        self.play(FadeIn(photos[0][1]), run_time=0.30)
        self.at("quiet room")
        self.play(FadeIn(rooms[0][0]), run_time=0.45)
        self.play(FadeIn(rooms[0][1]), run_time=0.38)
        self.at("other label")
        self.play(FadeIn(wording[1]), run_time=0.60)
        self.at("a different")
        self.remove(snacks[1])
        self.play(FadeIn(photos[1][0]), run_time=0.55)
        self.play(FadeIn(photos[1][1]), run_time=0.38)
        self.at("noisy hallway")
        noisy = rooms[1][0]
        self.play(FadeIn(VGroup(*noisy[:3])), run_time=0.45)
        self.play(Create(noisy[3]), FadeIn(rooms[1][1]), run_time=0.93)
        self.at("rates the snack")
        self.play(FadeIn(VGroup(*axes)), run_time=0.50)
        self.play(*(GrowFromCenter(m) for m in markers), run_time=0.73)
        self.at("does that show")
        q = predict_question()
        self.play(FadeIn(q.question), run_time=0.69)
        self.at("the gap", lead=0.03)
        self.play(LaggedStart(*(FadeIn(c) for c in q.chips), lag_ratio=0.36), run_time=0.89)
        self.play(GrowFromCenter(q.tray), run_time=0.58)
        self.finish()


class S08PredictPause(PredictPause):
    QUESTION = QUESTION

    def construct(self):
        # The prediction holds the final spoken frame for the exact silent clip.
        panels, wording, photos, rooms, axes, markers = classroom_setup()
        self.add(panels, wording, *photos, *rooms, *axes, *markers,
                 scope_tag(), predict_question())
        self.wait(self.narration_s)


class S09RevealConstantsAndRandom(SpokenScene):
    def construct(self):
        panels, wording, photos, rooms, axes, markers = classroom_setup()
        q, tag = predict_question(), scope_tag()
        self.add(panels, wording, *photos, *rooms, *axes, *markers, tag, q)
        self.at("No")
        self.remove(q.question)
        answer = boxed_label("No", TEXT, size=38, box=(3.35, 0.82), stroke=0)
        answer.box.set_fill("#81454C", opacity=1)
        answer.move_to(xy(-0.40, 3.01))
        self.add(answer)
        self.play(q.chips[1][0].animate.set_fill(RED, opacity=0.55), run_time=0.58)
        self.at("the photo and noise")
        self.play(Indicate(photos[1][0][0], color=RED, scale_factor=1), run_time=0.94)
        self.play(Indicate(rooms[1][0][3], color=RED, scale_factor=1.13), run_time=1.12)
        self.at("cannot tell what")
        self.play(FadeOut(VGroup(*photos, *rooms, *markers)), run_time=1.30)
        self.play(FadeOut(VGroup(*axes, q.chips, q.tray, answer)), run_time=0.62)
        self.at("A fair test")
        constants = plate(12.91, 5.68, 0, -0.17, BG, TEAL).set_fill(opacity=0)
        constants.set_z_index(-5)
        common = label("Constants", 0, 2.97, 38, TEAL, SEMIBOLD)
        self.play(Create(constants), FadeIn(common), run_time=0.75)
        self.at("snack photo")
        shown = shared_cue("Snack photo")
        self.play(FadeIn(shown), run_time=0.62)
        for phrase, name in (("rating scale", "Rating scale"), ("quiet room", "Quiet room"),
                             ("reading time", "Reading time")):
            self.at(phrase)
            target = shared_cue(name)
            self.play(swap(shown, target, run_time=0.78))
            shown = target
        self.at("the same")
        self.play(Indicate(constants, color=TEAL, scale_factor=1), run_time=1.0)
        self.at("Sort volunteers")
        lanes, dots, paths = sort_world()
        self.play(FadeOut(VGroup(panels, wording, constants, common, shown)),
                  FadeIn(lanes), run_time=0.61)
        self.play(FadeIn(dots), Create(paths), run_time=0.70)
        coin_pos = xy(-3.25, 0)
        coin = coin_face().move_to(coin_pos)
        self.at("a coin for")
        self.play(GrowFromCenter(coin), run_time=0.36)
        placed = [0, 0]
        face_name = None
        for i, outcome in enumerate(FLIPS):
            if face_name:
                self.remove(face_name)
            dot = dots[i]
            approach = Line(dot.get_center(), coin_pos + LEFT * 0.61)
            destination = assigned_place(outcome, placed[outcome])
            route = VMobject().set_points_as_corners(
                [coin_pos + LEFT * 0.61, coin_pos, xy(-1.53, 0),
                 xy(-0.54, LANES[outcome]), destination])
            self.play(MoveAlongPath(dot, approach),
                      Rotate(coin, angle=TAU, axis=UP, about_point=coin_pos), run_time=0.30)
            face_name = flip_face(outcome)
            self.add(face_name)
            self.play(MoveAlongPath(dot, route), run_time=0.38, rate_func=linear)
            placed[outcome] += 1
        self.at("random assignment")
        self.play(FadeIn(label("Random assignment", 0, 2.96, 40, TEAL, SEMIBOLD)), run_time=0.89)
        self.finish()


class S10LimitsAndHandoff(SpokenScene):
    def construct(self):
        lanes, dots, paths = sort_world()
        placed = [0, 0]
        for i, outcome in enumerate(FLIPS):
            dots[i].move_to(assigned_place(outcome, placed[outcome]))
            placed[outcome] += 1
        tag = scope_tag()
        coin = coin_face().move_to(xy(-3.25, 0))
        face = flip_face(FLIPS[-1])
        random_title = label("Random assignment", 0, 2.96, 40, TEAL, SEMIBOLD)
        self.add(lanes, dots, paths, coin, face, random_title, tag)
        self.at("differ by luck")
        counts = VGroup(*(plate(3.15, 1.12, 3.95, y, fill)
                          for y, fill in zip(LANES, ("#496643", "#75454A"))))
        values = VGroup(*(label(f"{n} volunteer" + ("s" if n != 1 else ""),
                                3.95, y, 32) for n, y in zip(placed, LANES)))
        self.play(LaggedStartMap(GrowFromEdge, counts, arg_creator=lambda m: (m, LEFT),
                                 lag_ratio=0.30), run_time=1.03)
        self.play(FadeIn(values), run_time=0.63)
        self.at("a clear gap")
        _, axes, markers, names = fair_ratings()
        self.play(FadeOut(VGroup(dots, paths, coin, face, random_title, counts, values)), run_time=0.51)
        self.play(FadeIn(axes), FadeIn(names), run_time=0.49)
        self.play(GrowFromCenter(markers), run_time=0.38)
        evidence = label("Evidence, not proof", 0, 2.98, 41, TEAL, SEMIBOLD)
        self.at("gives evidence")
        gap = rating_gap(markers)
        self.play(FadeIn(evidence), Create(gap), run_time=0.70)
        self.at("classmates skip")
        self.play(FadeOut(VGroup(axes, markers, names, evidence, gap)), run_time=0.60)
        card = plate(4.33, 2.91, 0, 0, BENCH, SLATE_BLUE)
        lines = VGroup(*(Line(xy(-1.2, y), xy(1.20, y), color=GREY, stroke_width=3)
                         for y in (0.45, 0, -0.45)))
        self.play(GrowFromCenter(card), run_time=0.70)
        self.at("keep names off")
        privacy = label("Optional, no names", 0, 2.98, 41)
        self.play(LaggedStartMap(Create, lines, lag_ratio=0.24),
                  FadeIn(privacy), run_time=1.48)
        self.at("Compare what groups")
        self.play(FadeOut(VGroup(card, lines, privacy)), run_time=0.53)
        _, cards, ports, _, _, _ = money_world()
        self.play(FadeIn(cards), run_time=0.71)
        self.at("totals match")
        self.play(FadeIn(matching_totals()), Create(equality_link()), run_time=0.79)
        self.at("to spot trends")
        self.play(GrowFromCenter(ports[0][0]), GrowFromCenter(ports[1][0]), run_time=0.88)
        self.play(FadeIn(VGroup(*ports[0][1:], *ports[1][1:])), run_time=0.85)
        self.at("test your prediction")
        self.play(FadeIn(label("What did each group choose?", 0, 2.98, 41, TEAL)), run_time=1.04)
        self.finish()


class S11End(EndCard):
    LINE = "Fair tests isolate wording and show group trends, not every person."
