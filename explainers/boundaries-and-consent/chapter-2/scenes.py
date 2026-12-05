"""Chapter 2. The hallway track becomes the survey ruler and then the two test desks.

White: people and divider. Light grey: floor, paper scale, and equipment.
Blue: spoken words. Gold: nonverbal cues and the two measured averages.
Teal: checking, calm refusal, and the measured gap. Green: personal limits and alternatives.
Red: pressure and vague replies.
"""
import importlib.util

from bp_parts import *
from bp_style import EndCard


_chapter_path = Path(__file__).resolve().parent.parent / "scenes.py"
_chapter_spec = importlib.util.spec_from_file_location("boundaries_chapter_one", _chapter_path)
chapter_one = importlib.util.module_from_spec(_chapter_spec)
_chapter_spec.loader.exec_module(chapter_one)

FLOOR_Y = -1.94
HALL_Y = chapter_one.FLOOR
LEFT_X, RIGHT_X = chapter_one.LEFT_PERSON, chapter_one.RIGHT_PERSON
SCALE_LEFT, SCALE_RIGHT = -5.45, 5.65
ARGENTINA_CM, SAUDI_ARABIA_CM = 76.5, 126.9
GAP_CM = round(SAUDI_ARABIA_CM - ARGENTINA_CM, 1)
TRACK = "#BBBFC9"
FLOOR = chapter_one.FLOOR_FILL
PAPER = "#343F50"
PAPER_INK = "#A9BBCD"
QUESTION = "Can the survey prove cause?"


def point(x, y):
    return np.array([x, y, 0.])


def title(text, color=TEXT, size=38, y=3.23):
    return fit_text(text, max_w=11, size=size, min_size=28, color=color).move_to(point(0, y))


def tag(text="schematic"):
    return scope_tag(text, size=28, color=TEXT).shift(LEFT * .18)


def person(x, base=FLOOR_Y + 0.06, height=4.74, color=WHITE, facing=1, outline=False):
    """The same cut-paper figure represents a person in the hall, on paper, and at a desk."""
    if not outline:
        figure = chapter_one.figure(0, facing, square=facing < 0)
        factor = height / 5.14
        figure.scale(factor, about_point=point(0, HALL_Y)).shift(point(x, base - HALL_Y))
        for part in figure.family_members_with_points():
            part.set_stroke(width=part.get_stroke_width() * factor)
        return figure

    def p(u, v):
        return point(x + facing * u * height, base + v * height)

    body = Polygon(*[p(u, v) for u, v in (
        (-.068, .765), (.07, .765), (.12, .698), (.155, .43),
        (.108, .408), (.067, .587), (.064, .432), (.094, .0),
        (.025, .0), (.002, .34), (-.027, .0), (-.096, .0),
        (-.068, .432), (-.077, .593), (-.117, .414), (-.161, .43),
        (-.119, .695),
    )])
    head = Circle(radius=height * .099).move_to(p(.012, .897))
    figure = VGroup(body, head)
    return figure.set_fill(color, opacity=.32).set_stroke(color, width=3.5, opacity=.84)


def floor_slab():
    corners = (point(6.38, FLOOR_Y + .18), point(-5.92, FLOOR_Y + .18),
               point(-6.64, -3.53), point(6.80, -3.53))
    # Keep a segment at each corner for the paper card's rounded corners to morph into.
    return Polygon(*(corner for corner in corners for _ in range(2)),
                   fill_color=FLOOR, fill_opacity=1, stroke_width=0).set_z_index(-2)


def boundary(x, width=3.53):
    return chapter_one.boundary(x, width)


def hallway():
    """Carry chapter one's original figures, block, floor landmarks and boundary geometry."""
    world = chapter_one.hallway(b_ring=True)
    world.remove(world.tag)
    world.ground, world.ra, world.rb = world.stage, world.ring, world.other_ring
    return world


def pressure(tip_x=-1.86, y=-2.08, start_x=2.70):
    return Arrow(point(start_x, y), point(tip_x, y), buff=0, color=RED, stroke_width=15,
                 tip_length=.43, max_stroke_width_to_length_ratio=12)


def refusal_arc():
    # The broad face and curved rim turn the request down, beside the limit.
    shield = VMobject(fill_color=TEAL, fill_opacity=.40, stroke_width=0)
    shield.start_new_path(point(-2.10, .86))
    shield.add_cubic_bezier_curve_to(point(-1.05, .53), point(-1.08, -1.25), point(-2.02, -2.28))
    shield.add_cubic_bezier_curve_to(point(-1.54, -1.1), point(-1.58, .22), point(-2.10, .86))
    rim = CubicBezier(point(-2.10, .86), point(-1.05, .53), point(-1.08, -1.25),
                      point(-2.02, -2.28), color=TEAL, stroke_width=8)
    return VGroup(shield, rim)


def check_arc():
    return CurvedArrow(point(-2.28, .55), point(2.28, .55), angle=-.78,
                       color=TEAL, stroke_width=7, tip_length=.28)


def limit_bar():
    return Line(point(-2.05, 1.35), point(.9, 1.35), color=BLUE, stroke_width=12)


def survey_ruler():
    """Use Plot's data mapping for this one-dimensional axis."""
    ticks = [(0, "0 cm"), (50, "50"), (100, "100"), (150, "150"), (200, "200")]
    axis = Plot(box=(SCALE_LEFT, SCALE_RIGHT, FLOOR_Y, FLOOR_Y + 1),
                xr=(0, 220), yr=(0, 1), xticks=ticks, size=28, color=TRACK, stroke=4)
    # A distance ruler has no vertical axis. Its lower band allows extra tick-label padding.
    axis.remove(axis.axes)
    axis.main = axis.axes[0]
    axis.add_to_back(axis.main)
    axis.tick_labels.shift(DOWN * .16)
    # The endpoint needs a small right offset to clear the nearby 200 label.
    endpoint = axis.pt(220, 0)
    axis.ticks.add(Line(endpoint, endpoint + DOWN * .10, color=TRACK, stroke_width=4))
    axis.tick_labels.add(T("220 cm", 28, TRACK).next_to(endpoint, DOWN, buff=.30).shift(RIGHT * .09))
    return axis


def survey_hall():
    slab, axis = floor_slab(), survey_ruler()
    anchor = person(SCALE_LEFT, height=4.44)
    world = VGroup(slab, axis, anchor)
    world.slab, world.axis, world.anchor = slab, axis, anchor
    return world


def ruler_x(axis, distance):
    return axis.pt(distance, 0)[0]


def average_marker(axis, distance):
    x = ruler_x(axis, distance)
    shaft = Rectangle(width=.50, height=1.18, stroke_width=0, fill_color=GOLD, fill_opacity=.77)
    shaft.move_to(point(x, FLOOR_Y + .76))
    pin = Triangle(fill_color=GOLD, fill_opacity=1, stroke_width=0).scale(.27).rotate(PI)
    pin.move_to(point(x, FLOOR_Y + .23))
    return VGroup(shaft, pin)


def marker_label(axis, distance, text, y):
    x = ruler_x(axis, distance)
    return chip(text, GOLD, 30, pad=.14, fill_opacity=.31).move_to(point(x, y))


def measure_bar(x0, x1, y, color=TEAL, opacity=.64, height=.28):
    bar = Rectangle(width=x1-x0, height=height, stroke_width=0, fill_color=color, fill_opacity=opacity)
    return bar.move_to(point((x0+x1)/2, y))


def known_gap(axis):
    a, b = (ruler_x(axis, distance) for distance in (ARGENTINA_CM, SAUDI_ARABIA_CM))
    beam = measure_bar(a, b, -.54)
    label = M(f"{GAP_CM:.1f} cm", 30, TEAL).move_to(point((a + b) / 2, -.02))
    return beam, label


def prediction_world():
    world = survey_hall()
    axis = world.axis
    return VGroup(world, average_marker(axis, ARGENTINA_CM), average_marker(axis, SAUDI_ARABIA_CM),
                  *known_gap(axis), tag("computed"))


def prediction_card():
    card = question_card(QUESTION, ("○  yes", "○  no"), y=2.02, size=43, chip_size=34, color=TEXT)
    card.question.set_x(.42)
    for choice, x in zip(card.chips, (-.88, 2.20)):
        choice[0].stretch_to_fit_width(2.52)
        choice[0].stretch_to_fit_height(.93)
        choice[0].set_fill(TRACK, .52)
        choice.move_to(point(x, 3.02))
    return card


def survey_sheet():
    """A paper version of the same instrument, with no numeric value on its example mark."""
    paper = RoundedRectangle(width=10.85, height=4.84, corner_radius=.19, color=PAPER_INK,
                             stroke_width=3, fill_color=PAPER, fill_opacity=1).move_to(point(0, -.03))
    paper.set_z_index(-2)
    left, right, y = -4.38, 4.38, -1.58
    rule = Line(point(left, y), point(right, y), color=PAPER_INK, stroke_width=5)
    figures = VGroup(person(left, y + .07, height=2.7), person(right-.23, y + .07, height=2.7, facing=-1))
    return paper, rule, figures


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        hall = hallway()
        question = title("What if friends keep asking?", GREEN)
        words = chapter_one.word_tile(at=(.52, 1.80))
        check = check_arc()
        permission = ArcBetweenPoints(point(-2.24, -.38), point(2.24, -.38),
                                      angle=.75, color=TEAL, stroke_width=6)
        hall.ra.set_fill(GREEN, .29)
        hall.rb.set_fill(GREEN, .29)
        self.add(hall, tag(), question)
        self.at("clear words")
        self.play(FadeIn(words, shift=LEFT * .42), run_time=.8)
        self.at("checking meaning")
        self.play(Create(check), run_time=.96)
        self.at("asking permission")
        self.play(Create(permission), run_time=1.55)
        self.at("yet why")
        request = pressure(.25)
        self.play(FadeOut(words), FadeOut(check), FadeOut(permission), GrowArrow(request), run_time=1.05)
        self.play(Transform(request, pressure()), run_time=.73)
        self.at("friends keep asking")
        self.play(Transform(request, pressure(-.27), rate_func=there_and_back), run_time=1.43)
        self.at("and why did")
        span = measure_bar(LEFT_X, RIGHT_X, -3.18)
        guides = VGroup(*[Line(point(x, HALL_Y + .10), point(x, -3.28), color=TEAL, stroke_width=5)
                          for x in (LEFT_X, RIGHT_X)])
        unknown = chip("?", TEAL, 45, fill_opacity=.43).move_to(point(0, -1.20))
        self.play(FadeOut(question), GrowFromEdge(guides, UP), run_time=1.28)
        self.at("about half a meter")
        self.play(GrowFromCenter(span), FadeIn(unknown), run_time=1.8)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Holding Boundaries and Measuring Personal Space"
    LESSON = "Communication, Boundaries and Consent"

    def construct(self):
        hall = hallway()
        title_lines = self.TITLE.replace(" Boundaries", "\nBoundaries").replace(" Measuring", "\nMeasuring").replace(" Personal", "\nPersonal")
        heading = T(title_lines, 43, font=TITLE_FONT, line_spacing=.79).move_to(point(0, 1.40))
        lesson = fit_text(self.LESSON, max_w=4.3, size=28, min_size=28,
                          max_lines=2, color=TRACK).move_to(point(0, -.58))
        request = pressure()
        self.add(hall, tag(), request, heading, lesson)
        self.play(Transform(request, pressure(-1.97), rate_func=there_and_back),
                  hall.ra.animate(rate_func=there_and_back).set_stroke(width=8),
                  run_time=self.narration_s)


class S02PressureAndRefusal(SpokenScene):
    def construct(self):
        hall = hallway()
        request = pressure()
        peers = VGroup(person(2.31, HALL_Y + .38, 3.92, TRACK, -1, outline=True),
                       person(5.19, HALL_Y + .38, 3.92, TRACK, -1, outline=True))
        shield = refusal_arc()
        skill = T("refusal skill", 34, TEAL).move_to(point(-.27, .83))
        no = chip("No", TEAL, 38).move_to(point(-.60, .70))
        peers.set_z_index(-1)
        hall.ground.set_z_index(-2)
        self.add(hall, tag(), request)
        self.at("peer pressure")
        self.play(LaggedStart(*[FadeIn(p, shift=LEFT * .21) for p in peers], lag_ratio=.34), run_time=2.35)
        self.at("friends expect")
        self.play(Transform(request, pressure(-1.15), rate_func=there_and_back), run_time=1.64)
        self.at("a refusal skill", lead=.63)
        self.play(DrawBorderThenFill(shield), run_time=1.3)
        self.play(FadeIn(skill), run_time=.62)
        self.at("to decline")
        self.play(shield[0].animate.set_fill(TEAL, .68), request.animate.shift(RIGHT * .68), run_time=1.35)
        self.at("holding your limit")
        self.play(hall.ra.animate.set_fill(GREEN, .43), run_time=1.35)
        self.at("saying no")
        self.play(swap(skill, no, run_time=1.18))
        self.at("a calm no")
        self.play(request.animate.rotate(.35, about_point=request.get_center()).scale(.58).shift(DOWN * .36),
                  run_time=1.15)
        path = CubicBezier(request.get_center(), point(.05, -2.61), point(.48, -2.92), point(1.09, -3.04))
        self.play(MoveAlongPath(request, path), run_time=1.06)
        self.play(FadeOut(request), run_time=.52)
        self.finish()


class S03HabitsWordsAndTone(SpokenScene):
    def construct(self):
        hall = hallway()
        shield = refusal_arc()
        count = title("Four habits for calm refusal", TEAL)
        reaction = boxed_label("?", TRACK, size=61, box=(1.58, 1.52),
                               fill_opacity=.39).move_to(point(5.62, 1.43))
        bar = limit_bar()
        plain = T("state limit plainly", 34, BLUE).move_to(point(-.72, 1.92))
        vague = DashedVMobject(CubicBezier(point(-2.26, 1.35), point(-1.32, 1.93),
                                         point(-.65, .79), point(.90, 1.35),
                                         color=RED, stroke_width=8), num_dashes=11)
        delay = T("“maybe later”", 34, RED).move_to(plain)
        request = pressure(-.51, y=.52)
        tone = VGroup(*[Arc(radius=r, start_angle=-.56, angle=1.12, arc_center=point(-2.9, 1.18),
                            color=GOLD, stroke_width=4) for r in (.27, .47, .67)])
        posture = Arrow(point(-5.35, -.48), point(-5.35, 2.40), color=GOLD,
                        buff=0, stroke_width=6, tip_length=.32)
        self.add(hall, shield, tag())
        self.at("calm refusal")
        self.play(Create(count), run_time=1.55)
        self.at("no words can guarantee")
        self.play(GrowFromCenter(reaction.box), run_time=.76)
        self.play(FadeIn(reaction.label), run_time=.55)
        self.at("first")
        self.play(FadeOut(count), FadeOut(shield), GrowFromPoint(bar, bar.get_start()), run_time=.80)
        self.play(FadeIn(plain), run_time=.64)
        self.at("skipping vague delays")
        self.play(FadeOut(bar), Create(vague), swap(plain, delay, run_time=1.27))
        self.at("invite repeat asking")
        self.play(GrowArrow(request), run_time=.71)
        self.play(Transform(request, pressure(-1.86, y=.52), rate_func=there_and_back), run_time=1.0)
        self.at("second")
        self.play(FadeOut(request), FadeOut(vague), GrowFromPoint(bar, bar.get_start()),
                  swap(delay, plain, run_time=.75))
        self.at("an even voice", lead=.05)
        self.play(LaggedStart(*[Create(ring) for ring in tone], lag_ratio=.22), run_time=.88)
        self.at("steady posture", lead=.02)
        self.play(GrowArrow(posture), run_time=.85)
        self.at("reinforce your words")
        self.play(bar.animate.set_stroke(width=16), tone.animate.set_stroke(width=6),
                  posture.animate.set_color(GOLD).set_stroke(width=8), run_time=1.1)
        self.finish()


class S04HabitsShiftAndGuiding(SpokenScene):
    def construct(self):
        hall = hallway()
        shield = refusal_arc()
        branch = CurvedArrow(point(-2.13, .16), point(.45, 1.38), angle=-.67,
                             color=TEAL, stroke_width=7, tip_length=.29)
        option = RoundedRectangle(width=1.40, height=1.08, corner_radius=.20, color=GREEN,
                                  stroke_width=5, fill_color=GREEN, fill_opacity=.22).move_to(point(1.41, 1.40))
        label = T("shift or alternative", 33, GREEN).move_to(point(.49, 2.37))
        request = pressure()
        step = VGroup(hall.a, hall.ra, shield)
        adult = person(.10, HALL_Y, height=5.70, facing=-1)
        adult_label = T("trusted adult", 32, WHITE).move_to(point(.1, 3.54))
        checking = check_arc()
        guide = title("Comfortable limits vary widely", GREEN)
        self.add(hall, shield, tag())
        self.at("third")
        self.play(Create(branch), run_time=1.32)
        self.at("suggest an alternative")
        self.play(DrawBorderThenFill(option), run_time=.89)
        self.play(FadeIn(label), run_time=.67)
        self.at("fourth")
        self.play(FadeOut(branch), FadeOut(option), FadeOut(label), GrowArrow(request), run_time=1.07)
        self.at("repeat the limit")
        self.play(shield[0].animate(rate_func=there_and_back).set_fill(TEAL, .86), run_time=.94)
        self.at("step away")
        self.play(step.animate.shift(LEFT * .66), FadeOut(request), run_time=1.11)
        self.at("tell a trusted adult")
        self.play(FadeOut(shield), FadeOut(hall.ra), FadeIn(adult, shift=UP * .12), run_time=1.14)
        self.play(FadeIn(adult_label), run_time=.62)
        self.at("feel unsafe")
        self.play(hall.a.animate.shift(RIGHT * 1.80), run_time=1.15)
        self.at("here is the rule")
        self.play(FadeOut(adult_label), FadeOut(adult),
                  hall.a.animate.move_to(chapter_one.figure(LEFT_X, 1)), FadeIn(hall.ra.shift(RIGHT * .66)), run_time=1.18)
        self.at("limits vary widely")
        self.play(Transform(hall.rb, boundary(RIGHT_X, 2.45)), FadeIn(guide), run_time=1.27)
        self.at("hold yours calmly")
        self.play(DrawBorderThenFill(shield.shift(RIGHT * .66)), run_time=.94)
        self.at("check others directly")
        self.play(Create(checking), run_time=1.21)
        self.finish()


class S05GlobalScale(SpokenScene):
    def construct(self):
        hall, survey = hallway(), survey_hall()
        hall.rb.become(boundary(RIGHT_X, 2.45))
        schematic, computed = tag(), tag("computed")
        ruler = survey.axis
        badge = [chip(label, TEXT, 38).move_to(point(0, 2.93))
                 for label in ("Nearly 9,000 people", "53 sites", "42 countries")]
        sheet, paper_rule, figures = survey_sheet()
        ends = VGroup(T("0 cm", 28, TRACK).move_to(point(-4.39, -2.05)),
                      T("220 cm", 28, TRACK).move_to(point(4.35, -2.05)))
        proof_mark = Line(point(1.41, -1.66), point(1.41, -1.17), color=TEAL, stroke_width=7)
        shared_picture = title("A shared picture", TEXT, 33, y=1.86)
        prior_cues = VGroup(refusal_arc(), check_arc())
        self.add(hall, schematic, prior_cues)
        self.at("just how widely")
        self.play(FadeOut(prior_cues), FadeOut(hall.ra), FadeOut(hall.rb),
                  FadeOut(hall.b), Transform(hall.a, survey.anchor),
                  Transform(hall.ground[0], survey.slab),
                  Transform(hall.ground[1], ruler.main), run_time=1.22)
        self.play(LaggedStart(*[Create(tick) for tick in ruler.ticks], lag_ratio=.14),
                  FadeIn(ruler.tick_labels), swap(schematic, computed, run_time=1.25), run_time=1.33)
        self.at("researchers surveyed")
        self.play(FadeIn(badge[0], shift=UP * .12), run_time=.85)
        self.at("53 sites")
        self.play(swap(badge[0], badge[1], run_time=.81))
        self.at("42 countries")
        self.play(swap(badge[1], badge[2], run_time=.81))
        self.at("each marked", lead=.34)
        self.play(FadeOut(badge[2]), FadeOut(ruler.ticks), FadeOut(ruler.tick_labels),
                  FadeOut(computed), run_time=.34)
        hall.ground[1].set_z_index(-1)
        VGroup(sheet, paper_rule, figures).rotate(.07, about_point=ORIGIN)
        self.play(ReplacementTransform(hall.ground[0], sheet),
                  Transform(hall.ground[1], paper_rule),
                  Transform(hall.a, figures[0]), FadeIn(figures[1]), run_time=.91)
        self.at("figure should stop", lead=.29)
        self.play(VGroup(sheet, hall.ground[1], hall.a, figures[1]).animate.rotate(-.07, about_point=ORIGIN),
                  run_time=.46)
        self.play(figures[1].animate.shift(LEFT * 2.74), FadeIn(schematic), run_time=1.05)
        self.at("scale from zero")
        scale_highlight = measure_bar(-4.40, 4.40, -1.58, PAPER_INK, .67).set(z_index=-1)
        self.play(GrowFromEdge(scale_highlight, LEFT), GrowFromEdge(proof_mark, DOWN),
                  LaggedStart(*[FadeIn(end) for end in ends], lag_ratio=.52), run_time=1.54)
        self.at("the shared picture")
        self.play(FadeIn(shared_picture),
                  sheet.animate.set_stroke(color=TRACK, width=5), run_time=1.0)
        self.at("less dependent on words")
        self.play(FadeOut(shared_picture), FadeOut(proof_mark), FadeOut(ends),
                  FadeOut(figures[1]), FadeOut(scale_highlight), FadeOut(schematic), run_time=.37)
        self.play(ReplacementTransform(sheet, survey.slab), Transform(hall.ground[1], ruler.main),
                  Transform(hall.a, survey.anchor), run_time=1.28)
        self.play(FadeIn(ruler.ticks), FadeIn(ruler.tick_labels), FadeIn(computed), run_time=.53)
        self.finish()


class S06CompareMath(SpokenScene):
    def construct(self):
        world = survey_hall()
        axis = world.axis
        head = title("Surveyed groups: stranger averages", size=34)
        first = average_marker(axis, ARGENTINA_CM)
        second = average_marker(axis, SAUDI_ARABIA_CM)
        first_label = marker_label(axis, ARGENTINA_CM, "Argentina: 76.5 cm", -.18)
        second_label = marker_label(axis, SAUDI_ARABIA_CM, "Saudi Arabia: 126.9 cm", .63)
        formula = M("gap = larger − smaller", 36, TEXT).move_to(point(.95, 1.94))
        calculation = RoundedRectangle(width=8.25, height=1.04, corner_radius=.17, stroke_width=0,
                                       fill_color=PAPER, fill_opacity=1).move_to(point(.95, 1.94))
        terms = VGroup(M("126.9", 38, GOLD), M("− 76.5", 38, GOLD), M("= 50.4 cm", 38, TEAL))
        terms.arrange(RIGHT, buff=.25).move_to(point(.89, 1.94))
        beam, value = known_gap(axis)
        self.add(world, tag("computed"))
        self.at("for talking with strangers")
        self.play(FadeIn(head), run_time=1.07)
        self.at("argentina", lead=.55)
        self.play(GrowFromEdge(first, DOWN), run_time=1.45)
        self.at("76 5")
        self.play(FadeIn(first_label), run_time=.88)
        self.at("saudi arabia", lead=.45)
        self.play(GrowFromEdge(second, DOWN), run_time=1.53)
        self.at("126 9")
        self.play(FadeIn(second_label), run_time=1.0)
        self.at("subtract smaller")
        self.play(GrowFromCenter(calculation), FadeIn(formula), run_time=1.12)
        self.at("to find the gap")
        self.play(first[0].animate.set_fill(GOLD, 1), second[0].animate.set_fill(GOLD, 1), run_time=1.10)
        self.at("126 9 minus")
        self.play(swap(formula, terms[0], run_time=.75), calculation.animate.set_fill("#405166", 1))
        self.at("minus 76 5", lead=.06)
        self.play(FadeIn(terms[1]), run_time=.72)
        self.at("equals 50 4")
        self.play(FadeOut(first_label), FadeOut(second_label), run_time=.35)
        self.play(FadeIn(terms[2]), GrowFromEdge(beam, LEFT), run_time=.94)
        self.play(FadeIn(value), run_time=.52)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        backdrop = prediction_world()
        axis = backdrop[0].axis
        left = ruler_x(axis, ARGENTINA_CM)
        right = ruler_x(axis, ARGENTINA_CM + 50)
        reference = measure_bar(left, right, 1.27, TRACK, .84, height=.54)
        label = T("50 cm · half a meter", 32, TEXT).move_to(point((left + right) / 2, 1.92))
        card = prediction_card()
        head = title("Surveyed groups: stranger averages", size=34)
        result = VGroup(M("126.9", 38, GOLD), M("− 76.5", 38, GOLD), M("= 50.4 cm", 38, TEAL))
        result.arrange(RIGHT, buff=.25).move_to(point(.89, 1.94))
        calculation = RoundedRectangle(width=8.25, height=1.04, corner_radius=.17, stroke_width=0,
                                       fill_color="#405166", fill_opacity=1).move_to(point(.95, 1.94))
        self.add(backdrop, head, calculation, result)
        self.at("half a meter")
        self.play(FadeOut(head), FadeOut(result), FadeOut(calculation), GrowFromEdge(reference, LEFT), run_time=.85)
        self.at("50 centimeters", lead=.14)
        self.play(FadeIn(label), run_time=.67)
        self.at("our gap")
        overlay = measure_bar(left, ruler_x(axis, SAUDI_ARABIA_CM), .53, TEAL, 1, height=.54)
        self.play(GrowFromEdge(overlay, LEFT), run_time=1.38)
        self.at("just over")
        self.play(overlay.animate.set_fill(TEAL, .64), reference.animate.set_fill(TRACK, .55), run_time=1.16)
        self.at("does this survey prove")
        self.play(FadeOut(reference), FadeOut(label), FadeOut(overlay), run_time=.51)
        self.play(FadeIn(card.question), run_time=.71)
        self.at("national culture")
        self.play(FadeIn(card.chips[0], shift=RIGHT * .50), run_time=.93)
        self.at("caused that difference", lead=.09)
        self.play(FadeIn(card.chips[1], shift=LEFT * 1.99, rate_func=linear), run_time=2.08)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(prediction_world(), prediction_card())
        self.wait(4.5)


class S09RevealAndLimits(SpokenScene):
    def construct(self):
        backdrop, question = prediction_world(), prediction_card()
        world, first, second, beam, gap_label, computed = backdrop
        axis = world.axis
        no = question.chips[1]
        sheet, paper_rule, figures = survey_sheet()
        paper_label = T("stated preferences", 35, TEXT).move_to(point(0, 1.82))
        surveyed = title("Surveyed groups", size=38)
        schematic = tag()
        mark = Line(point(.42, -1.60), point(.42, -1.05), color=TEAL, stroke_width=7)
        first_label = marker_label(axis, ARGENTINA_CM, "Argentina: 76.5 cm", -.18)
        second_label = marker_label(axis, SAUDI_ARABIA_CM, "Saudi Arabia: 126.9 cm", .63)
        self.at("now")
        no[0].set_stroke(TEAL, width=6).set_fill(TEAL, opacity=.77)
        neutral_label = no[1]
        no.remove(neutral_label)
        no.add(T("●  no", 34, WHITE).move_to(neutral_label))
        self.add(backdrop, question)
        self.at("survey compared groups")
        self.play(FadeOut(question), FadeOut(gap_label), FadeOut(beam), run_time=.80)
        self.play(first[0].animate.set_fill(GOLD, 1), second[0].animate.set_fill(GOLD, 1), run_time=.61)
        self.at("without testing")
        self.play(FadeIn(first_label), FadeIn(second_label), run_time=1.04)
        self.at("paper drawings", lead=.98)
        self.play(FadeOut(first_label), FadeOut(second_label), FadeOut(first), FadeOut(second),
                  FadeOut(axis.ticks), FadeOut(axis.tick_labels), run_time=.38)
        self.play(ReplacementTransform(world.slab, sheet), Transform(axis.main, paper_rule),
                  Transform(world.anchor, figures[0]),
                  FadeIn(figures[1]), swap(computed, schematic, run_time=1.14), run_time=1.14)
        self.at("recorded stated preferences")
        self.play(figures[1].animate.shift(LEFT * 3.73), run_time=.96)
        self.play(FadeIn(paper_label), GrowFromEdge(mark, DOWN), run_time=.67)
        self.at("real hallway spacing")
        self.play(sheet.animate.set_stroke(width=5), run_time=1.14)
        self.at("each average", lead=.48)
        base = survey_hall()
        self.play(FadeOut(paper_label), FadeOut(mark), FadeOut(figures[1]), run_time=.38)
        self.play(ReplacementTransform(sheet, base.slab), Transform(axis.main, base.axis.main),
                  Transform(world.anchor, base.anchor), swap(schematic, computed, run_time=.94), run_time=.94)
        self.play(FadeIn(axis.ticks), FadeIn(axis.tick_labels), run_time=.31)
        self.play(FadeIn(surveyed), run_time=.68)
        self.at("preferences marked")
        self.play(LaggedStart(GrowFromEdge(first, DOWN), GrowFromEdge(second, DOWN), lag_ratio=.47), run_time=1.36)
        self.at("people surveyed")
        self.play(LaggedStart(FadeIn(first_label), FadeIn(second_label), lag_ratio=.28), run_time=1.1)
        self.finish()


def desk(x):
    table = Polygon(point(x+2.51, -.36), point(x-2.51, -.36),
                    point(x-2.66, -1.52), point(x+2.66, -1.52),
                    fill_color=FLOOR, fill_opacity=1, stroke_width=0)
    rail = Line(point(x-2.51, -.36), point(x+2.51, -.36), color=TRACK, stroke_width=4)
    return VGroup(table, rail)


def block_kit(x, filled=False):
    origin = point(x-.57, -1.17)
    return VGroup(*[Square(side_length=.32, stroke_color=TRACK, stroke_width=2,
                            fill_color=TRACK, fill_opacity=.64 if filled else 0)
                    .move_to(origin + point(col*.37, row*.37))
                    for col, row in ((0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1))])


def test_stations():
    panels = TwoPanel("Group 1", "Group 2", colors=(TRACK, TRACK),
                      width=12.40, gap=.56, top=2.75, bottom=-2.67, size=32)
    xs = [getattr(panels, f"{side}_frame").get_x() for side in ("left", "right")]
    desks = VGroup(*[desk(x) for x in xs])
    partners = VGroup(*[person(x + offset, -.34, 2.43, facing=facing)
                        for x in xs for offset, facing in ((-1.44, 1), (1.44, -1))])
    dividers = VGroup(*[Polygon(point(x-.18, -.34), point(x+.18, -.19),
                                point(x+.18, 1.24), point(x-.18, 1.08),
                                fill_color=WHITE, fill_opacity=.84, stroke_width=0) for x in xs])
    kits = VGroup(*[block_kit(x) for x in xs])
    return panels, xs, desks, partners, dividers, kits


def talk_arcs(x, color=BLUE, y=1.30):
    return VGroup(CurvedArrow(point(x-1.03, y+.28), point(x+1.03, y+.28),
                              angle=-.50, color=color, stroke_width=7.5, tip_length=.26),
                  CurvedArrow(point(x+1.03, y), point(x-1.03, y),
                              angle=-.41, color=color, stroke_width=7.5, tip_length=.26))


def error_fields(xs):
    fields = VGroup()
    # The right field leaves room under the desk for the checking group's badge.
    for x in (xs[0], xs[1] + 1.53):
        box = RoundedRectangle(width=2.47, height=.86, corner_radius=.16, color=TRACK,
                               stroke_width=3, fill_color=PAPER, fill_opacity=1).move_to(point(x, -2.07))
        label = T("Errors:", 30, TEXT).move_to(point(x-.46, -2.07))
        blank = Line(point(x+.28, -2.21), point(x+.96, -2.21), color=TRACK, stroke_width=3)
        fields.add(VGroup(box, label, blank))
    return fields


def restatement_badge(x):
    return chip("restate + check", TEAL, 28, pad=.12).move_to(point(x-1.30, -2.07))


class S10FairTest(SpokenScene):
    def construct(self):
        survey = survey_hall()
        axis = survey.axis
        old = VGroup(survey.anchor, average_marker(axis, ARGENTINA_CM), average_marker(axis, SAUDI_ARABIA_CM),
                     title("Surveyed groups"), marker_label(axis, ARGENTINA_CM, "Argentina: 76.5 cm", -.18),
                     marker_label(axis, SAUDI_ARABIA_CM, "Saudi Arabia: 126.9 cm", .63),
                     axis.ticks, axis.tick_labels)
        panels, xs, desks, partners, dividers, outlines = test_stations()
        fair = title("A fair test", size=36)
        timers = VGroup(*[chip("2 min", TEXT, 30).move_to(point(x, -2.01)) for x in xs])
        talks = VGroup(*[talk_arcs(x) for x in xs])
        blocks = [block_kit(x, filled=True) for x in xs]
        check = talk_arcs(xs[1], TEAL, y=1.29)
        errors = error_fields(xs)
        restatement = restatement_badge(xs[1])
        computed, schematic = tag("computed"), tag()
        self.add(survey.slab, axis.main, old, computed)
        self.at("a fair test")
        self.play(FadeOut(old), ReplacementTransform(survey.slab, VGroup(*[d[0] for d in desks])),
                  ReplacementTransform(axis.main, VGroup(*[d[1] for d in desks])),
                  swap(computed, schematic, run_time=1.38), run_time=1.38)
        self.play(FadeIn(panels), FadeIn(fair), run_time=.86)
        self.at("across a divider", lead=.48)
        self.play(GrowFromEdge(dividers, DOWN), run_time=1.06)
        self.at("separate pairs", lead=.09)
        self.play(FadeIn(partners), run_time=.74)
        self.at("six block shapes", lead=.12)
        self.play(LaggedStart(*[Create(VGroup(outlines[0][i], outlines[1][i])) for i in range(6)],
                              lag_ratio=.15), run_time=1.28)
        self.at("ask questions", lead=.02)
        self.play(Create(talks), run_time=1.07)
        self.at("match blocks")
        self.play(LaggedStart(*[FadeIn(VGroup(blocks[0][i], blocks[1][i])) for i in range(6)],
                              lag_ratio=.19), run_time=1.42)
        self.at("two minute limit")
        self.play(FadeIn(timers), run_time=.89)
        self.at("only one group")
        self.play(FadeOut(timers), FadeOut(talks[1]), run_time=.62)
        self.at("restate directions")
        self.play(Create(check[0]), FadeIn(restatement), run_time=1.12)
        self.at("check they understood")
        self.play(Create(check[1]), run_time=1.01)
        self.at("fewer errors there")
        self.play(FadeIn(errors), run_time=1.46)
        self.finish()


def table_preview():
    """Four lesson rows, with numbers exposed only where this film has already shown them."""
    left, right = -5.46, 5.46
    xs = [-3.92, -1.09, 1.74, 4.24]
    top, row_height = 2.36, .81
    bottom = top - 5*row_height
    frame = RoundedRectangle(width=right-left, height=top-bottom, corner_radius=.18,
                             fill_color=PAPER, fill_opacity=1, stroke_color=TRACK, stroke_width=3)
    frame.move_to(point(0, (top+bottom)/2))
    grid = VGroup(*[Line(point(left+.06, top-i*row_height), point(right-.06, top-i*row_height),
                         color=TRACK, stroke_width=1.5, stroke_opacity=.47) for i in range(1, 5)],
                  *[Line(point(x, bottom+.07), point(x, top-.07), color=TRACK, stroke_width=1.5,
                         stroke_opacity=.47) for x in (-2.42, .26, 3.02)])
    headings = VGroup(*[T(v, 28, TEXT, weight=BOLD).move_to(point(x, top-.40))
                        for x, v in zip(xs, ("Country", "Stranger", "Know a little", "Close"))])
    values = VGroup()
    for i, (country, stranger) in enumerate((("Argentina", "76.5 cm"), ("United States", "?"),
                                              ("Saudi Arabia", "126.9 cm"), ("Romania", "?")), start=1):
        y = top - (i+.5)*row_height
        values.add(VGroup(T(country, 28, TEXT).move_to(point(xs[0], y)),
                          *[T(v, 28, TRACK if v == "?" else GOLD).move_to(point(x, y))
                            for x, v in zip(xs[1:], (stranger, "?", "?"))]))
    return frame, grid, headings, values


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        hall = hallway()
        shield, check = refusal_arc(), check_arc()
        panels, xs, desks, partners, dividers, outlines = test_stations()
        fair = title("A fair test", size=36)
        talking, checking = talk_arcs(xs[0]), talk_arcs(xs[1], TEAL, y=1.29)
        blocks = VGroup(*[block_kit(x, filled=True) for x in xs])
        errors = error_fields(xs)
        restatement = restatement_badge(xs[1])
        frame, grid, heads, entries = table_preview()
        self.add(panels, desks, partners, dividers, outlines, blocks, fair, talking, checking, errors, restatement, tag())
        self.at("calm refusal")
        self.play(FadeOut(VGroup(panels, partners, dividers, outlines, blocks, fair, talking, checking, errors, restatement)),
                  run_time=.49)
        self.play(ReplacementTransform(desks, hall.ground), FadeIn(hall.a), FadeIn(hall.b),
                  FadeIn(hall.ra), FadeIn(hall.rb), run_time=.86)
        self.play(DrawBorderThenFill(shield), run_time=.92)
        self.at("direct checking")
        self.play(Create(check), run_time=1.28)
        self.at("limits vary")
        self.play(Transform(hall.rb, boundary(RIGHT_X, 2.45)), run_time=1.1)
        self.at("next")
        self.play(FadeOut(hall.a), FadeOut(hall.b), FadeOut(hall.ra), FadeOut(hall.rb),
                  FadeOut(shield), FadeOut(check), FadeIn(frame), Create(grid), run_time=1.05)
        self.at("compare space", lead=-.35)
        self.play(LaggedStart(*[FadeIn(h) for h in heads], lag_ratio=.32), run_time=1.37)
        self.at("people you know", lead=-.24)
        self.play(LaggedStart(*[FadeIn(row) for row in entries], lag_ratio=.30), run_time=1.40)
        self.at("then plan your")
        self.finish()


class S12End(EndCard):
    LINE = "Comfortable limits vary widely, so hold boundaries calmly and check directly."
