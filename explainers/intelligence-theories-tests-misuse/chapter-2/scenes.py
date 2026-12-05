"""Dark-stage teaching diagrams for Shifting Scores and the Cost of Misuse."""

from bp_parts import *

# Colour map: TEAL peer distributions, BLUE fluid tasks, GOLD crystallized tasks,
# PURPLE heritability, GREEN environment and fairness, RED confounds and misuse,
# TEXT (house white) axes, peers and neutral labels.
PURPLE = "#A888E0"
FIELD = "#252F40"
MEAN, SD = 100, 15
PEER_BOX = (-5.9, 5.9, -2.18, 2.02)
RATE, DECADES = 4.1, 2
GAIN = round(RATE * DECADES)
QUESTION = "New average on old norms?"
CHOICES = ("below 100", "at 100", "above 100")


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=34, color=TEXT):
    return T(text, size, color).move_to(point(x, y))


def panel(x, y, width, height, color=GREY, fill=FIELD):
    return RoundedRectangle(width=width, height=height, corner_radius=0.18,
                            stroke_color=color, stroke_width=2,
                            fill_color=fill, fill_opacity=1).move_to(point(x, y))


def gaussian(x, mean, sd):
    """Normal density normalized to its peak so the y-axis needs no numeric scale."""
    return np.exp(-0.5 * ((x - mean) / sd) ** 2)


def distribution(plot, mean=MEAN, sd=SD, color=TEAL, shade=0.34):
    def density(x):
        return gaussian(x, mean, sd)

    outline = plot.curve(density, color=color, width=5)
    fill = VMobject(stroke_width=0, fill_color=color, fill_opacity=shade)
    samples = [plot.pt(x, density(x)) for x in np.linspace(*plot.xr, 160)]
    fill.set_points_as_corners([plot.pt(plot.xr[0], 0), *samples,
                               plot.pt(plot.xr[1], 0), plot.pt(plot.xr[0], 0)])
    return VGroup(fill, outline)


def peer_plot(box=PEER_BOX):
    plot = Plot(box, xr=(45, 155), yr=(0, 1), color=TEXT)
    return plot, distribution(plot)


def peers(plot):
    # Illustrative peer marks sit inside the computed density, not on new axes.
    placements = [(71, .45), (80, .55), (86, .76), (91, .32), (95, .62),
                  (99, .44), (102, .82), (108, .58), (113, .36), (119, .63), (127, .5)]
    return VGroup(*[Dot(plot.pt(score, gaussian(score, MEAN, SD) * fraction),
                        radius=.145, color=BLUE if i % 2 == 0 else GOLD)
                    for i, (score, fraction) in enumerate(placements)])


def bracket(x0, x1, y, color=PURPLE):
    return VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(
        [point(x0, y + .17), point(x0, y), point(x1, y), point(x1, y + .17)])


def check_mark(x, y, color=GREEN):
    return VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(
        [point(x - .22, y), point(x - .05, y - .17), point(x + .24, y + .19)])


def heading(text, color=TEXT):
    return label(text, 0, 3.12, 43, color)


def historic_axis():
    return Line(point(-6.1, -2.18), point(6.1, -2.18), color=TEXT, stroke_width=3)


def timeline_tick(x, color):
    return Line(point(x, -2.33), point(x, -2.04), color=color, stroke_width=6)


class S00Hook(SpokenScene):
    def construct(self):
        plot, curve = peer_plot()
        dots = peers(plot)
        self.add(plot, curve, scope_tag(size=28))
        self.at("modern tests compare")
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in dots], lag_ratio=.10),
                  run_time=3.5)
        q = boxed_label("Why did scores climb?", color=GOLD, size=42, pad=.16,
                        fill_opacity=.29).move_to(point(0, 3.19))
        self.at("why did scores climb")
        self.play(FadeIn(q, shift=UP * .15), run_time=.92)

        reference = distribution(plot, color=GREY, shade=.12)
        reference[1].set_stroke(opacity=.66, width=3)
        shifted = distribution(plot, MEAN + 9)
        shifted_dots = dots.copy().shift(plot.pt(109, 0) - plot.pt(100, 0))
        self.at("test scores rose")
        self.add(reference)
        self.bring_to_front(curve, dots)
        self.play(Transform(curve, shifted), Transform(dots, shifted_dots), run_time=2.5)

        stamp = label("fixed destiny?", -3.75, 2.12, 35, RED)
        left = VMobject(stroke_color=RED, stroke_width=4).set_points_as_corners(
            [point(-4.24, 2.64), point(-5.65, 2.64), point(-5.65, 1.60), point(-3.92, 1.65)])
        right = VMobject(stroke_color=RED, stroke_width=4).set_points_as_corners(
            [point(-3.92, 2.64), point(-1.86, 2.64), point(-1.86, 1.60), point(-3.6, 1.65)])
        self.at("people treat scores")
        self.play(Create(left), Create(right), run_time=.54)
        self.at("fixed destiny")
        ink = panel(-3.75, 2.12, 3.72, .92, RED, "#472a31").set_stroke(width=0)
        self.play(FadeIn(ink), FadeIn(stamp), run_time=.45)
        self.bring_to_front(left, right, stamp)
        self.play(left.animate.shift(LEFT * .14 + DOWN * .06),
                  right.animate.shift(RIGHT * .14 + UP * .06), run_time=.52)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Shifting Scores and the Cost of Misuse"
    LESSON = "Intelligence: Theories, Testing and Misuse"

    def construct(self):
        plot, _ = peer_plot()
        reference = distribution(plot, color=GREY, shade=.12)
        reference[1].set_stroke(opacity=.66, width=3)
        shifted = distribution(plot, MEAN + 9)
        dots = peers(plot).shift(plot.pt(109, 0) - plot.pt(100, 0))
        self.add(plot, reference, shifted, dots, scope_tag(size=28))
        title = T(self.TITLE, 49, TEXT, font=TITLE_FONT).move_to(point(0, 3.12))
        lesson = label(self.LESSON, 0, 2.44, 28, GREY)
        self.play(FadeIn(title), FadeIn(lesson), run_time=.32)
        self.wait(self.narration_s - .32)


class S02Heritability(SpokenScene):
    def construct(self):
        plot, curve = peer_plot((-6.14, -1.15, -1.63, 1.63))
        outline = panel(2.75, .18, 6.05, 1.45, PURPLE)
        share_width = 2.90
        share = Rectangle(width=share_width, height=1.09, stroke_width=0,
                          fill_color=PURPLE, fill_opacity=.83).move_to(point(1.40, .18))
        genetic = bracket(-.05, 2.85, -.87)
        variation = label("Variation in one group", 2.75, 1.48)
        tracks = label("Tracks genetic differences", 2.75, -1.38, 32, PURPLE)
        tag = scope_tag(size=28)
        self.add(plot, curve, tag)
        self.at("heritability is the share")
        self.play(FadeIn(outline), run_time=1.2)
        self.at("score variation inside")
        self.play(FadeIn(variation), run_time=.6)
        self.at("tracks genetic differences")
        self.play(GrowFromEdge(share, LEFT), Create(genetic), run_time=1.05)
        self.play(FadeIn(tracks), run_time=.38)

        self.at("crucially")
        self.play(FadeOut(VGroup(outline, share, genetic, variation, tracks)), run_time=.45)
        person = Dot(plot.pt(100, .53), color=TEXT, radius=.1)
        self.add(person)
        self.play(person.animate.move_to(point(1.55, .22)).scale(10), run_time=.83)
        split = VGroup(*[Sector(radius=1, start_angle=angle, angle=PI, color=color,
                                fill_opacity=1, stroke_width=0).shift(point(1.55, .22))
                         for angle, color in [(PI / 2, PURPLE), (-PI / 2, GREEN)]])
        cross = VGroup(Line(point(.66, -.67), point(2.44, 1.11)),
                       Line(point(.66, 1.11), point(2.44, -.67))).set_stroke(RED, 9)
        self.at("splits one person")
        self.play(FadeOut(person), FadeIn(split), run_time=.26)
        self.play(Create(cross), run_time=.46)
        mistake = label("Not one person", 1.55, -1.42, 34, RED)
        self.play(FadeIn(mistake), run_time=.4)

        baseline = Line(point(-5.55, -2.08), point(5.55, -2.08), color=TEXT, stroke_width=3)
        age9 = label("Mean age 9", -2.65, -2.58)
        age12 = label("Mean age 12", 2.65, -2.58)
        study = heading("About 11,000 twin pairs")
        chart = panel(0, -.23, 11.46, 5.7, PURPLE)
        self.at("11 000 twin pairs")
        self.play(FadeOut(VGroup(plot, curve, tag, split, cross, mistake)), run_time=.38)
        self.play(FadeIn(chart), Create(baseline), FadeIn(study), run_time=1.05)
        self.at("general reasoning heritability")
        self.play(FadeIn(age9), FadeIn(age12), run_time=.72)

        for start, cue, x, percent in [("rose from 41", "41 percent", -2.65, 41),
                                      ("9 to 55", "55 percent", 2.65, 55)]:
            h = 7.35 * percent / 100
            column = Rectangle(width=3.9, height=h, stroke_color=PURPLE, stroke_width=3,
                               fill_color=PURPLE, fill_opacity=.57).move_to(point(x, -2.08 + h / 2))
            self.at(start)
            self.play(GrowFromEdge(column, DOWN), run_time=.65)
            self.at(cue)
            self.play(FadeIn(label(f"{percent}%", x, -2.08 + h / 2, 56)), run_time=.4)
        self.finish()


class S03Boundaries(SpokenScene):
    def construct(self):
        panels = TwoPanel("Boundary 1", "Boundary 2", colors=(PURPLE, PURPLE),
                          bottom=-2.51, top=2.95, size=35)
        for frame in (panels.left_frame, panels.right_frame):
            frame.set_fill(FIELD, opacity=1)
        left = Plot((-5.93, -.61, -.91, 1.36), xr=(0, 5.32), yr=(0, 1), color=TEXT)
        height = distribution(left, 1.62, .65, shade=.55)
        height_after = distribution(left, 2.91, .65, shade=.55)
        share = bracket(-5.1, -3.56, -.48)
        share_band = RoundedRectangle(width=1.54, height=.44, corner_radius=.08,
                                      stroke_width=0, fill_color=PURPLE, fill_opacity=.7).move_to(point(-4.33, -.22))
        diets = label("Better childhood diets", -3.24, -2.02, 30, GREEN)
        arrow = Arrow(point(-4.96, -1.49), point(-1.51, -1.49), color=GREEN, buff=0, stroke_width=7)

        self.at("two boundaries")
        self.play(FadeIn(panels.left_frame), FadeIn(panels.right_frame), run_time=1.0)
        self.play(FadeIn(panels.left_head), FadeIn(panels.right_head),
                  FadeIn(scope_tag(size=28)), run_time=.52)
        principle = boxed_label("High heritability", color=PURPLE, size=37, pad=.30,
                                fill_opacity=.45).move_to(point(-3.24, .43))
        principle[1].set_color(TEXT)
        self.at("high heritability")
        self.play(FadeIn(principle), run_time=.83)
        self.at("adult height")
        self.play(FadeOut(principle), run_time=.32)
        self.play(Create(left.axes), FadeIn(height), run_time=.85)
        self.play(FadeIn(label("Adult height", -3.24, 1.8, 30)), run_time=.42)
        self.at("highly heritable")
        self.play(Create(share), GrowFromEdge(share_band, LEFT), run_time=.91)
        self.at("averages climbed")
        before = distribution(left, 1.62, .65, color=GREY, shade=.08)
        before[1].set_stroke(opacity=.7, width=3)
        self.add(before)
        self.bring_to_front(height, share, share_band)
        self.play(GrowArrow(arrow), Transform(height, height_after),
                  VGroup(share, share_band).animate.shift(RIGHT * 1.29), run_time=1.13)
        self.at("better childhood diets")
        self.play(FadeIn(diets), run_time=.66)

        right = Plot((.64, 5.94, -.91, 1.36), xr=(0, 5.3), yr=(0, 1), color=TEXT)
        within = bracket(.98, 2.91, -1.43)
        barrier = DashedLine(point(3.27, -.78), point(3.27, 1.61), color=RED, stroke_width=5)
        self.at("also")
        self.play(Create(right.axes), FadeIn(distribution(right, 1.30, .62)), run_time=.74)
        self.at("within one group")
        self.play(Create(within), run_time=.83)
        self.at("whether a gap")
        self.play(FadeIn(distribution(right, 4.04, .62), shift=RIGHT * .26), run_time=.95)
        self.play(Create(barrier), run_time=.85)
        self.play(FadeIn(label("Cannot explain gap", 3.27, -2.02, 32, RED)), run_time=.62)
        self.finish()


def exam_cards():
    papers = VGroup(*[panel(-4.54 + i * .36, .35 + i * .26, 2.55, 2.85,
                            TEAL if i else GREY) for i in range(2)])
    lines = VGroup(*[Line(point(x0, y), point(x1, y), color=TEAL, stroke_width=4)
                     for x0, x1, y in [(-5.04, -3.33, 1.12), (-5.04, -3.62, .75),
                                       (-5.04, -3.33, .31), (-5.04, -3.77, -.08)]])
    return VGroup(papers, lines)


def quota_gate():
    frame = panel(4.14, .51, 3.62, 2.86, RED, "#472a31")
    posts = VGroup(*[Line(point(x, -.60), point(x, 1.62), color=RED, stroke_width=6)
                     for x in (2.65, 3.39, 4.14, 4.89, 5.63)])
    return VGroup(frame, posts)


class S04MisuseArmy(SpokenScene):
    def construct(self):
        axis = historic_axis()
        first_tick = timeline_tick(-4.66, RED)
        first_date = label("1883", -4.66, -2.71, 32)
        galton = panel(0, .37, 8.8, 3.91, RED, "#472a31")
        title = label("Galton (1883): eugenics", 0, 1.54, 43)
        discredited = boxed_label("Discredited", color=RED, size=35, pad=.32).move_to(point(0, .45))
        claim = label("Claims of inherited superiority", 0, -.79, 33)
        self.add(galton)
        self.at("ignoring context")
        self.play(Create(axis), GrowFromCenter(first_tick), run_time=1.12)
        self.play(FadeIn(first_date), FadeIn(title), run_time=.71)
        self.at("discredited movement")
        self.play(FadeIn(discredited, shift=DOWN * .32), run_time=.75)
        self.at("claims of inherited superiority")
        self.play(Write(claim), run_time=1.25)

        second_tick = timeline_tick(0, TEAL)
        army_date = label("1917–1919 · ~1.7M tested", 0, -2.71, 32)
        cards = exam_cards()
        card_label = label("Army Alpha & Beta", -4.38, -1.36, 29)
        army_plot, army_curve = peer_plot((-2.23, 1.57, -.9, 1.52))
        fixed = ValueTracker(.56)
        score_dial = dial(fixed, point(0, .07), radius=1.16, fmt="", size=29, color=TEAL)
        feed = Arrow(point(-2.85, .45), point(-2.28, .45), color=TEAL, buff=0, stroke_width=5,
                     max_tip_length_to_length_ratio=.3)
        self.at("wartime")
        self.play(FadeOut(VGroup(galton, title, discredited, claim, first_date, first_tick)),
                  run_time=.45)
        self.play(FadeIn(cards, shift=RIGHT * .4), Create(second_tick), FadeIn(army_date),
                  run_time=.75)
        self.at("army exams")
        self.play(FadeIn(card_label), GrowArrow(feed), run_time=.50)
        self.play(Create(army_plot.axes), FadeIn(army_curve), FadeIn(scope_tag(size=28)),
                  run_time=.82)

        confound = boxed_label("Poor testing conditions", color=RED, size=30,
                              pad=.31, fill_opacity=.16).move_to(point(0, -.57))
        confound[0].set_fill("#472a31", opacity=1)
        # Use the dial as a qualitative score symbol. The historical curve stays stationary.
        self.at("poor conditions")
        self.play(FadeOut(VGroup(army_plot.axes, army_curve)), run_time=.32)
        self.play(FadeIn(score_dial), run_time=.48)
        self.play(FadeIn(confound, shift=UP * .34), run_time=.85)

        argument = label("Eugenic argument", 2.23, 2.37, 32, RED)
        gate = quota_gate()
        gate_label = label("Immigration quotas", 4.14, -1.37, 30, RED)
        path = Arrow(point(1.36, .7), point(2.18, .7), color=RED, buff=0, stroke_width=7,
                     max_tip_length_to_length_ratio=.32)
        self.at("still cited the scores")
        self.play(FadeOut(VGroup(score_dial, confound)), run_time=.48)
        self.play(FadeIn(VGroup(army_plot.axes, army_curve)), run_time=.5)
        self.at("argue for inherited")
        self.play(GrowArrow(path), FadeIn(argument), run_time=.8)
        self.at("restrictive immigration")
        self.play(FadeIn(gate[0]), Create(gate[1]), run_time=.82)
        self.play(FadeIn(gate_label), run_time=.45)
        self.finish()


def courtroom_balance():
    base = Polygon(point(-.95, -1.39), point(.95, -1.39), point(.61, -1.11),
                   point(-.61, -1.11), color=TEXT, fill_color=TEXT, fill_opacity=.42)
    post = Line(point(0, -1.11), point(0, 1.32), color=TEXT, stroke_width=7)
    beam = Line(point(-1.62, .99), point(1.62, .99), color=TEXT, stroke_width=6)
    pans = VGroup()
    for x in (-1.23, 1.23):
        cords = VMobject(stroke_color=TEXT, stroke_width=3).set_points_as_corners(
            [point(x - .54, -.08), point(x, .99), point(x + .54, -.08)])
        rim = Line(point(x - .62, -.08), point(x + .62, -.08), color=TEXT, stroke_width=4)
        bowl = ArcBetweenPoints(rim.get_start(), rim.get_end(), angle=1.08,
                                color=TEXT, stroke_width=4, fill_color=TEXT, fill_opacity=.28)
        pans.add(VGroup(cords, rim, bowl))
    return VGroup(VGroup(base, post), beam, pans)


class S05MisuseSterilization(SpokenScene):
    def construct(self):
        axis = historic_axis()
        sheet = panel(-4.54, .61, 3.36, 2.62, RED, "#472a31")
        score_label = label("Stanford–Binet\nlabel", -4.54, .61, 31)
        stamp = boxed_label("Compulsory\nsterilization", color=RED, size=28,
                            pad=.21).move_to(point(-4.65, -1.35))
        stamp[0].set_fill("#7b3e3f", opacity=1)
        stamp[1].set_color(TEXT)
        self.add(axis, sheet)
        self.at("used scores")
        self.play(sheet.animate.set_fill("#5c343b"), run_time=.83)
        self.at("the american stanford")
        self.play(FadeIn(score_label), run_time=.69)
        self.at("compulsory sterilization")
        self.play(FadeIn(stamp, shift=DOWN * .29), run_time=.75)

        tick = timeline_tick(0, RED)
        case = label("1927: Buck v. Bell (8–1)", 0, -2.71, 32)
        balance = courtroom_balance()
        court = panel(0, .21, 3.84, 3.72)
        transmission = Arrow(point(-2.72, .60), point(-2.06, .60),
                             color=RED, buff=0, stroke_width=7, max_tip_length_to_length_ratio=.28)
        self.at("in buck vs bell")
        self.play(GrowArrow(transmission), FadeIn(court), Create(balance[0]), run_time=.85)
        self.play(Create(tick), FadeIn(case), run_time=.55)
        self.at("supreme court upheld")
        self.play(Create(balance[1]), Create(balance[2]), run_time=1.36)

        toll_card = panel(4.22, .53, 4.0, 3.63, RED, "#472a31")
        toll = VGroup(T("60,000", 38), T("–70,000", 38)).arrange(RIGHT, buff=.08).move_to(point(4.22, .79))
        toll_label = label("sterilized", 4.22, -.02, 34)
        self.at("state programs")
        self.play(FadeIn(toll_card), run_time=1.00)
        self.at("sterilized 60 000")
        self.play(FadeIn(toll_label), run_time=.53)
        self.at("60 000")
        self.play(FadeIn(toll[0]), run_time=.65)
        self.at("to 70 000")
        self.play(FadeIn(toll[1]), toll_card.animate.set_fill("#76373d"), run_time=.78)

        self.at("united states", lead=-.70)
        history = VGroup(sheet, stamp, score_label, transmission, court, balance, tick,
                         case, toll_card, toll, toll_label)
        fair = panel(0, .15, 9.5, 3.77, GREEN, "#2a402e")
        self.play(axis.animate.set_opacity(.22), FadeOut(history), run_time=.34)
        self.play(FadeIn(fair), run_time=.54)
        self.at("everyone a fair chance")
        self.play(FadeIn(label("Fair chance to show skills", 0, .68, 44, GREEN)), run_time=.47)
        self.play(Create(check_mark(0, -.48).scale(1.6)), run_time=.97)
        self.finish()


def pattern_grid():
    # Row rule: an upright mark rotates a quarter-turn between columns.
    cells, marks = VGroup(), VGroup()
    for row in range(3):
        for col in range(3):
            x, y = -4.96 + col * 1.27, 2.04 - row * 1.22
            cells.add(panel(x, y, 1.15, 1.1, BLUE, "#263e51"))
            if row == col == 2:
                continue
            a = point(x - .27, y - .24)
            shape = VGroup(Line(a, a + RIGHT * .54), Line(a, a + UP * .48))
            shape.set_stroke(BLUE, 6).rotate((row + col) * PI / 2, about_point=point(x, y))
            marks.add(shape)
    return cells, marks


def contributor_icons():
    school = VGroup(
        Polygon(point(-.63, .16), point(0, .62), point(.63, .16), color=GREEN,
                fill_color=GREEN, fill_opacity=.38, stroke_width=4),
        Rectangle(width=1.02, height=.65, color=GREEN,
                  fill_color=GREEN, fill_opacity=.32, stroke_width=4).shift(DOWN * .18),
        Rectangle(width=.20, height=.36, color=GREEN, fill_color=BG,
                  fill_opacity=1, stroke_width=3).shift(DOWN * .33))
    nutrition = VGroup(
        ArcBetweenPoints(point(-.73, .16), point(.73, .16), angle=1.44,
                         color=GREEN, stroke_width=5, fill_color=GREEN, fill_opacity=.38),
        Line(point(-.73, .16), point(.73, .16), color=GREEN, stroke_width=5),
        *[Dot(point(x, y), radius=.095, color=GREEN)
          for x, y in [(-.34, .39), (0, .53), (.34, .39)]])
    health = VGroup(
        RoundedRectangle(width=1.14, height=1.04, corner_radius=.16, color=GREEN,
                         stroke_width=4, fill_color=GREEN, fill_opacity=.18),
        Cross(stroke_color=GREEN, stroke_width=8).rotate(PI / 4).scale(.32))
    return [icon.move_to(point(x, -2.17))
            for x, icon in zip((-4.2, -.8, 2.6), (school, nutrition, health))]


def rate_label():
    return VGroup(label("About +4.1", 3.05, .49, 53, BLUE),
                  label("points per decade", 3.05, -.22, 32, BLUE))


class S06FlynnEffect(SpokenScene):
    def construct(self):
        plot, curve = peer_plot()
        tag = scope_tag(size=28)
        title = heading("The Flynn effect", TEAL)
        self.add(plot, curve, tag)
        self.at("the flynn effect")
        self.play(Write(title), run_time=1.12)
        prior = distribution(plot, color=GREY, shade=.10)
        prior[1].set_stroke(opacity=.7, width=3)
        self.at("rise in average")
        self.add(prior)
        self.bring_to_front(curve)
        self.play(Transform(curve, distribution(plot, MEAN + 9)), run_time=3.48)

        self.at("fluid reasoning means")
        self.play(FadeOut(VGroup(plot, curve, prior, title)), run_time=.52)
        cells, marks = pattern_grid()
        self.play(FadeIn(cells), run_time=.54)
        self.at("unfamiliar problems")
        self.play(LaggedStart(*[Create(mark) for mark in marks], lag_ratio=.13), run_time=1.25)
        missing = marks[-1].copy()
        self.add(missing)
        self.play(missing.animate.move_to(cells[-1]).rotate(PI / 2), run_time=.84)
        data_panel = panel(3.05, 1.05, 5.58, 3.5, BLUE, "#263e51")
        countries = label("31 countries", 3.05, 2.10, 35)
        rate = rate_label()
        self.at("in data from")
        self.play(FadeIn(data_panel), run_time=.52)
        self.at("31 countries")
        self.play(FadeIn(countries), run_time=.72)
        self.at("climbed about 4 1")
        self.play(Write(rate[0]), run_time=.89)
        self.at("points per decade")
        self.play(FadeIn(rate[1]), run_time=.83)

        self.at("wider schooling")
        self.play(FadeIn(label("Possible contributors", 0, -1.2, 35, GREEN)), run_time=.42)
        for cue, text, icon in zip(("schooling", "better nutrition", "improved health care"),
                                   ("Schooling", "Nutrition", "Health care"), contributor_icons()):
            self.at(cue)
            self.play(FadeIn(icon, shift=UP * .22), run_time=.48)
            self.play(FadeIn(label(text, icon.get_x(), -3.13, 30)), run_time=.30)
        self.finish()


def norm_plot(norms="Old norms"):
    plot, curve = peer_plot()
    guide = DashedLine(plot.pt(MEAN, 0), plot.pt(MEAN, 1), color=TEXT,
                       dash_length=.15, stroke_width=3)
    average = boxed_label(str(MEAN), color=TEXT, size=32, pad=.10,
                          fill_opacity=.17).move_to(point(0, -2.61))
    name = boxed_label(norms, color=TEAL, size=31, pad=.18,
                       fill_opacity=.20).move_to(point(-3.70, 1.39))
    return plot, curve, guide, average, name


def equation_terms(parts):
    tiles = VGroup()
    for word, color in parts:
        math = M(word, 34, color)
        tile = panel(0, 0, math.width + .5, .65, color)
        tiles.add(VGroup(tile, math))
    return tiles.arrange(RIGHT, buff=.15).move_to(point(0, -3.33))


def gain_equation():
    return equation_terms([(f"{RATE}", BLUE), (f"× {DECADES}", TEXT), (f"≈ {GAIN} points", TEXT)])


def predict_card():
    card = question_card(QUESTION, CHOICES, y=3.36, size=42, chip_size=29, color=GOLD)
    card.question.set_x(0)
    card.chips.move_to(point(0, 2.57))
    for choice in card.chips:
        choice[0].set_fill(FIELD, opacity=1)
    return card


class S07PredictRenorm(SpokenScene):
    def construct(self):
        plot, curve, guide, average, old_norms = norm_plot()
        rate = rate_label()
        eq = gain_equation()
        rate_panel = panel(3.05, 1.05, 5.58, 3.5, BLUE, "#263e51")
        self.add(rate_panel, rate)
        self.at("suppose that rate")
        self.play(FadeOut(VGroup(rate_panel, rate)), run_time=.32)
        self.play(FadeIn(plot), Create(curve[1]), run_time=1.14)
        self.at("two decades")
        self.play(FadeIn(curve[0]), run_time=.65)
        self.remove(curve[0], curve[1])
        self.add(curve)
        self.at("multiply 4 1")
        self.play(FadeIn(eq[0]), run_time=.62)
        self.at("by 2")
        self.play(FadeIn(eq[1]), run_time=.62)
        self.at("about 8 points")
        self.play(FadeIn(eq[2]), run_time=.87)
        self.at("old norms")
        self.play(FadeIn(old_norms), run_time=.67)
        self.at("set the average")
        self.play(Create(guide), run_time=.79)
        self.at("at 100")
        self.play(FadeIn(average), run_time=.50)
        q = predict_card()
        self.at("on that scale")
        self.play(Write(q.question), run_time=1.28)
        self.at("be below")
        self.play(FadeIn(q.chips[0]), run_time=.41)
        self.at("at or above")
        self.play(FadeIn(q.chips[1]), run_time=.42)
        self.at("above 100")
        self.play(GrowFromEdge(q.chips[2][0], LEFT), run_time=1.18)
        self.play(FadeIn(q.chips[2][1]), run_time=.44)
        self.finish()


class S08PredictPause(PredictPause):
    def construct(self):
        # The held image is identical to the question frame, with no countdown.
        self.add(*norm_plot(), gain_equation(), predict_card())
        self.wait(self.narration_s)


class S09RevealRenorm(SpokenScene):
    def construct(self):
        plot, curve, guide, average, old_norms = norm_plot()
        eq = gain_equation()
        q = predict_card()
        result = equation_terms([("100", TEXT), (f"+ {GAIN}", BLUE), (f"≈ {MEAN + GAIN}", BLUE)])
        self.add(plot, curve, guide, average, old_norms, eq, q.question, *q.chips)
        self.at("add about 8")
        self.play(FadeOut(eq), run_time=.31)
        self.play(FadeIn(result[1]), run_time=.4)
        self.at("to 100")
        self.play(FadeIn(result[0]), run_time=.46)
        self.at("the new average lands")
        self.play(FadeOut(q.chips[0]), FadeOut(q.chips[1]), run_time=.5)
        correct = boxed_label("above 100", color=GREEN, size=29,
                              fill_opacity=.36).move_to(q.chips[2])
        self.at("lands above 100")
        self.play(swap(q.chips[2], correct, run_time=.64))
        self.at("near 108")
        new_x = plot.pt(MEAN + GAIN, 0)[0]
        marker = Dot(plot.pt(MEAN, 0), radius=.17, color=BLUE)
        near_108 = boxed_label("108", color=BLUE, size=32, pad=.13,
                               fill_opacity=.15).move_to(point(new_x, -1.61))
        self.add(marker)
        self.play(FadeIn(result[2]), marker.animate.move_to(point(new_x, -2.18)), run_time=.79)
        self.play(FadeIn(near_108), run_time=.57)

        fresh, fresh_curve, fresh_guide, fresh_average, fresh_norms = norm_plot("Updated norms")
        fresh_label = heading("Updated peer benchmarks", TEAL)
        self.at("periodically update norms")
        self.play(FadeOut(VGroup(q.question, correct, result, plot, curve, guide, average,
                                 old_norms, near_108)), run_time=.78)
        self.play(Create(fresh), FadeIn(fresh_label), run_time=.78)
        self.at("so the peer average")
        self.play(FadeIn(fresh_curve), FadeIn(fresh_norms), run_time=.78)
        self.at("returns to 100")
        self.play(marker.animate.move_to(fresh.pt(MEAN, 0)), Create(fresh_guide), run_time=.95)
        self.play(FadeIn(fresh_average), run_time=.64)
        self.finish()


def schooling_world():
    axis = historic_axis()
    tray = panel(0, .20, 11.75, 4.54, GREY)
    a, b = point(-1.14, -1.22), point(1.14, -1.22)
    left, right = (Dot(pos, radius=.23, color=TEXT) for pos in (a, b))
    return tray, axis, left, right, a, b


class S10SchoolingCause(SpokenScene):
    def construct(self):
        tray, axis, left, right, a, b = schooling_world()
        title = heading("Can schooling itself raise scores?", GREEN)
        tag = scope_tag(size=28)
        self.add(tray, axis, tag)
        self.at("can schooling itself")
        self.play(FadeIn(title), FadeIn(left), FadeIn(right), run_time=.8)
        leave = label("Leave school", -2.74, 1.12, 31)
        stay = label("Stay in school", 2.74, 1.60, 31, GREEN)
        left_path = Arrow(a, point(-2.74, .46), color=GREY, buff=.23, stroke_width=6)
        right_path = Arrow(b, point(2.74, .98), color=GREEN, buff=.23, stroke_width=6)
        self.at("might choose to stay")
        self.play(GrowArrow(left_path), GrowArrow(right_path), run_time=.57)
        self.play(left.animate.move_to(point(-2.74, .46)),
                  right.animate.move_to(point(2.74, .98)), run_time=1.06)
        self.play(FadeIn(leave), FadeIn(stay), run_time=.38)
        choice = label("Self-selection", 0, -2.91, 34, GOLD)
        self.at("self selection")
        self.play(FadeIn(choice), run_time=.67)

        self.at("school leaving laws")
        self.play(FadeOut(VGroup(left_path, right_path, leave, stay, choice)), run_time=.45)
        self.play(left.animate.move_to(a), right.animate.move_to(b), run_time=.95)
        birth_dates = label("Birthdates", -4.5, -2.80, 31)
        self.play(FadeIn(birth_dates), run_time=.50)
        cutoff = Line(point(0, 1.52), point(0, -2.17), stroke_width=6, color=GREEN)
        cutoff_label = label("Birthdate cutoff", 0, -2.80, 31, GREEN)
        self.at("born after a cutoff")
        self.play(Create(cutoff), run_time=.74)
        self.play(FadeIn(cutoff_label), run_time=.42)
        required = boxed_label("Extra year required", color=GREEN, size=32,
                               pad=.27).move_to(point(2.96, 1.22))
        self.at("regardless of earlier")
        extra_year = Arrow(b, point(2.96, .40), color=GREEN, buff=.22, stroke_width=7)
        self.play(GrowArrow(extra_year), run_time=.63)
        self.play(right.copy().animate.move_to(point(2.96, .22)), run_time=.65)
        self.play(FadeIn(required), run_time=.60)
        self.at("use rules like this")
        # Mark the two nearby birthdates without moving either student across the cutoff.
        comparison = VGroup(*[Circle(radius=.78, color=GREEN, stroke_width=4, fill_color=GREEN,
                                     fill_opacity=.5).move_to(p)
                              for p in (a, b)])
        left.set_z_index(1)
        right.set_z_index(1)
        self.play(FadeIn(comparison), run_time=1.12)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        plot, curve = peer_plot((-3.54, 3.15, -2.13, 2.31))
        old = distribution(plot, color=GREY, shade=.1)
        old[1].set_stroke(opacity=.67, width=3)
        tag = scope_tag(size=28)
        environment = boxed_label("Changing\nenvironments", color=GREEN, size=29,
                                  pad=.21, fill_opacity=.19).move_to(point(4.75, 1.22))
        genes = boxed_label("Genes", color=PURPLE, size=32, pad=.31).move_to(point(-4.77, 1.22))
        share = bracket(-1.48, .81, -1.59)
        variation_band = RoundedRectangle(width=2.29, height=.52, corner_radius=.08,
                                          stroke_width=0, fill_color=PURPLE, fill_opacity=.73)
        variation_band.move_to(point(-.335, -1.28))
        self.add(plot, old, curve, tag)
        self.at("changes in schooling")
        self.play(FadeIn(environment), run_time=.85)
        self.at("generational score shifts")
        self.play(Transform(curve, distribution(plot, MEAN + 9)), run_time=1.7)
        self.at("heritability tells us")
        self.play(FadeIn(genes), run_time=.66)
        self.at("variation within a group")
        self.play(Create(share), GrowFromEdge(variation_band, LEFT), run_time=1.1)

        review = panel(4.90, -.76, 3.15, 2.52, GREEN, "#2a402e")
        fair = label("Fair chance?", 4.90, -.24, 31, GREEN)
        check_a = check_mark(4.40, -1.10)
        check_b = check_mark(5.40, -1.10)
        confound = boxed_label("Confound", color=RED, size=29, pad=.21,
                              fill_opacity=.13).move_to(point(-4.81, -.77))
        confound[0].set_stroke(opacity=.62)
        self.at("before using scores")
        self.play(FadeIn(review), run_time=.62)
        self.at("check what shaped them")
        self.play(FadeIn(confound), Create(check_a), run_time=.64)
        self.at("who had a fair chance")
        self.play(FadeIn(fair), Create(check_b), run_time=.97)
        self.finish()


class S12End(EndCard):
    LINE = "Test scores depend on context. Ignoring it can cause harm."
