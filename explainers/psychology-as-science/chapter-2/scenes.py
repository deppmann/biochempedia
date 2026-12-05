"""One Mind, Many Lenses — Chapter 2 of Psychology as an Empirical Science.

Evidence Bench colour map: AMBER = public beliefs and hunches, RED = errors
and false reports, TEAL = testing and the psychological lens, BLUE = data and
the biological lens, PURPLE = the social-cultural lens, GOLD = tested understanding.
"""

from bp_parts import *
from bp_style import EndCard

AMBER = "#E99B46"
PURPLE = "#A888E0"
SLATE = "#2D3E4A"
DEEP_TEAL = "#233A41"
LENS_COLORS = (BLUE, TEAL, PURPLE)
GROUPS = ("smashed", "hit", "no speed question")
GROUP_X = (-4.1, 0, 4.1)
REPORT_RATES = (32, 14, 12)
QUESTION = "Did wording change reports?"


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, x=0, y=0, fill=SLATE, outline=None, opacity=1, radius=0.18):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_width=2.5 if outline else 0,
        stroke_color=outline or fill, fill_color=fill, fill_opacity=opacity,
    ).move_to(point(x, y))


def label(text, x, y, color=TEXT, size=30):
    return T(text, size, color).move_to(point(x, y))


def bench():
    """The same working surface as Chapter 1."""
    return plate(12.7, 5.45, y=-0.03, fill="#1B2330", outline="#1B2330",
                 opacity=0.78, radius=0.24).set_stroke(width=5).set_z_index(-5)


def schematic_tag():
    return scope_tag(size=26, color=TEXT)


def gate(x=0, y=0, height=4.4, closed=False):
    """The two sliding measurement doors carried forward from Chapter 1."""
    scale = height / 4.4
    offset = (0.68 if closed else 1.20) * scale
    return VGroup(*(plate(0.93 * scale, height, x + dx, y, TEAL, TEAL, opacity=0.42, radius=0.24)
                    .set_stroke(width=4) for dx in (-offset, offset)))


def belief(x, y=0, width=1.72):
    cloud = VMobject(color=AMBER, stroke_width=4, fill_color=AMBER, fill_opacity=0.33)
    cloud.set_points_smoothly([point(*p) for p in (
        (-1.85, -0.25), (-1.58, 0.63), (-0.9, 0.85), (-0.37, 1.49),
        (0.60, 1.4), (1.02, 0.92), (1.72, 0.69), (1.95, -0.03),
        (1.67, -0.74), (0.88, -1.06), (0.28, -1.36), (-1.29, -1.22), (-1.85, -0.25),
    )])
    return cloud.scale_to_fit_width(width).move_to(point(x, y))


def checked_claim(x, y=0):
    card = plate(2.05, 1.64, x, y, GOLD, opacity=0.50, outline=GOLD, radius=0.24)
    tick = VMobject(stroke_color=TEXT, stroke_width=7)
    tick.set_points_as_corners([point(x - 0.22, y - 0.14), point(x - 0.04, y - 0.32),
                               point(x + 0.32, y + 0.24)])
    return VGroup(card, tick.scale(1.45))


def person(x=0, y=0.10, size=1.64, color=TEXT):
    head = Dot(UP * 0.9, radius=0.26, color=color)
    body = VGroup(
        Line(UP * 0.58, DOWN * 0.18, color=color, stroke_width=15),
        Line(point(-0.38, -0.03), point(0.28, 0.05), color=color, stroke_width=10),
        Line(DOWN * 0.14, point(-0.40, -0.82), color=color, stroke_width=11),
        Line(DOWN * 0.14, point(0.28, -0.82), color=color, stroke_width=11),
    )
    return VGroup(head, body).scale(size).move_to(point(x, y))


def handoff_lenses():
    return VGroup(*(Circle(radius=0.99, color=c, fill_color=c, fill_opacity=0.14,
                           stroke_width=5).move_to(point(x, y))
                    for c, x, y in ((BLUE, 3.03, 0.58), (TEAL, 4.11, 0.58), (PURPLE, 3.57, -0.34))))


def lenses(state="open"):
    """Identical rim positions at the hook, title, and three-lens handoff."""
    x, y, radius, opacity = {
        "open": ((-2.57, 0, 2.57), 0.57, 2.12, 0.23),
        "overlap": ((-1.84, 0, 1.84), 0.57, 2.12, 0.26),
    }[state]
    return VGroup(*(Circle(radius=radius, color=color, stroke_width=4,
                           fill_color=color, fill_opacity=opacity).move_to(point(cx, y))
                    for cx, color in zip(x, LENS_COLORS)))


def halo():
    return Ellipse(width=8.72, height=4.18, color=GOLD, stroke_width=5).move_to(point(0, 0.54))


def literacy_icon(color):
    return VGroup(
        Circle(radius=0.88, color=color, stroke_width=7, fill_color=color, fill_opacity=0.23),
        Line(point(0.62, -0.64), point(1.20, -1.25), color=color, stroke_width=15),
    )


def credential(text, detail):
    card = plate(10.2, 4.76, y=0.04, fill=DEEP_TEAL, outline=TEAL)
    seal = Circle(radius=0.72, color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.18)
    seal.move_to(point(0, 1.03))
    mark = checked_claim(0, 1.03)[1].scale(0.85)
    return VGroup(card, seal, mark, label(detail, 0, -0.17, TEXT, 31), label(text, 0, -1.05, GOLD, 46))


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        rings = handoff_lenses()
        figure = person(3.57, 0.10, 0.95)
        question = question_card("Which lens explains it?", y=3.17, size=42).move_to(point(0, 3.17))
        measure = gate(x=-0.80, y=0.32, height=3.56)
        claim = checked_claim(-4.39, 0.23)
        self.add(bench(), schematic_tag(), rings, figure, question, measure, claim)

        self.at("turned hunches", lead=0.05)
        self.play(FadeOut(question), FadeOut(figure), FadeOut(rings), FadeOut(claim), run_time=0.44)
        token = belief(-4.39, 0.23, width=2.45)
        self.play(FadeIn(token), Transform(measure, gate(x=-0.80, y=0.32, height=3.56, closed=True)),
                  run_time=0.48)
        self.at("measurements could", lead=0.7)
        self.play(token.animate.move_to(point(-0.80, 0.32)).scale(0.67),
                  Transform(measure, gate(x=-0.80, y=0.32, height=3.56)), run_time=1.0)
        measured = checked_claim(3.7)
        self.play(token.animate.move_to(point(3.25, 0)), run_time=0.57)
        self.play(FadeOut(token), FadeIn(measured[0]), run_time=0.29)
        self.play(Create(measured[1]), run_time=0.27)
        self.at("when one behavior", lead=0.5)
        self.play(FadeOut(measure), FadeOut(measured), run_time=0.48)
        self.play(FadeIn(rings), FadeIn(figure), run_time=0.54)
        expanded = lenses()
        self.at("body mind and culture", lead=0.22)
        for i, (ring, target) in enumerate(zip(rings, expanded)):
            moving_figure = [Transform(figure, person())] if i == 0 else []
            self.play(Transform(ring, target), *moving_figure, run_time=1.08)
        query = label("?", 0, 3.13, GOLD, 54)
        self.at("real story", lead=0)
        self.play(FadeIn(query, scale=0.86), run_time=0.55)
        self.at("confident memory beliefs", lead=0.3)
        hunch = belief(-5.55, 0, width=1.42)
        data = literacy_station()[2].scale(0.72).move_to(point(5.56, 0))
        self.play(FadeIn(hunch), FadeIn(data), Indicate(query, color=GOLD, scale_factor=1.12), run_time=1.45)
        self.at("mind needs multiple", lead=0.8)
        self.play(FadeOut(hunch), FadeOut(data), FadeOut(query), run_time=0.6)
        self.play(*(ring.animate.set_stroke(width=5.5) for ring in rings), run_time=1.12)
        self.play(*(ring.animate.set_stroke(width=4) for ring in rings), run_time=0.45)
        self.finish()


class S01Title(TitleCard):
    TITLE = "One Mind, Many Lenses"
    LESSON = "Psychology as an Empirical Science"

    def construct(self):
        self.add(bench(), schematic_tag(), lenses(), person())
        title = T(self.TITLE, 55, TEXT, font=TITLE_FONT).move_to(point(0, 3.18))
        self.play(FadeIn(title, shift=UP * 0.08), run_time=0.40)
        self.wait(self.narration_s - self.elapsed())


class S02ThreeLenses(SpokenScene):
    def construct(self):
        rings, figure = lenses(), person()
        self.add(bench(), schematic_tag(), rings, figure)
        self.at("from several angles", lead=1.05)
        self.play(Transform(rings, lenses("overlap")), run_time=3.15)
        top_line = ("Biological", "Psychological", "Social-cultural")
        detail = ("body systems", "thoughts and memory", "people and habits")
        for i, (x, name, description, color, cue, detail_cue) in enumerate(zip(
            GROUP_X, top_line, detail, LENS_COLORS,
            ("biological lenses", "and psychological", "social cultural"),
            ("body systems", "thoughts and memory", "other people"),
        )):
            self.at(cue, lead=0.25)
            self.play(rings[i].animate.set_stroke(width=7).set_fill(color, opacity=0.47),
                      FadeIn(label(name, x, -1.90, color, 34)), run_time=0.7)
            self.at(detail_cue, lead=0.28)
            self.play(FadeIn(label(description, x, -2.42, TEXT, 28)),
                      rings[i].animate.set_stroke(width=4).set_fill(color, opacity=0.26),
                      run_time=1.15 if i < 2 else 2.65)
        self.at("these interacting lenses", lead=0.64)
        self.play(Create(halo()), run_time=2.08)
        self.at("cultural approach", lead=0.51)
        self.play(FadeIn(label("Biopsychosocial-cultural approach", 0, 3.16, GOLD, 35)), run_time=0.62)
        self.finish()


def hub():
    rim = VGroup(*(Circle(radius=r, color=c, stroke_width=5, fill_color=c, fill_opacity=0.24)
                   for r, c in zip((0.98, 0.77, 0.56), LENS_COLORS)))
    rim.move_to(point(0, 0.15))
    rim.add(Circle(radius=1.13, color=GOLD, stroke_width=4).move_to(point(0, 0.15)))
    return rim


def spoke(text, x, y, color):
    card = boxed_label(text, color, size=30, pad=0.23).move_to(point(x, y))
    center = point(0, 0.15)
    direction = normalize(card.get_center() - center)
    distances = [half / abs(component) for half, component in
                 zip((card.width / 2, card.height / 2), direction[:2]) if abs(component) > 0.001]
    endpoint = card.get_center() - direction * (min(distances) + 0.15)
    connector = Line(center + direction * 1.13, endpoint, color=color, stroke_width=5)
    return connector, card


def tool_dial(dense=True):
    """An unnumbered tool interface for the human-factors example."""
    center = point(0, -1.01)
    dial_face = plate(7.0, 4.6, y=0.04, fill=DEEP_TEAL, outline=TEAL)
    arc = Arc(radius=2.37, start_angle=0, angle=PI, arc_center=center, color=TEAL, stroke_width=9)
    angles = np.linspace(0.09, PI - 0.09, 23 if dense else 7)
    ticks = VGroup()
    for i, theta in enumerate(angles):
        radial = point(np.cos(theta), np.sin(theta))
        length = (0.46 if i % 3 else 0.70) if dense else 0.26
        ticks.add(Line(center + radial * 2.18, center + radial * (2.18 - length),
                       color=GREY if dense else TEAL, stroke_width=3 if dense else 6))
    theta = 0.94
    needle = Line(center, center + point(np.cos(theta), np.sin(theta)) * 1.48, color=TEXT, stroke_width=9)
    pin = Dot(center, radius=0.15, color=TEAL)
    return VGroup(dial_face, arc, ticks, needle, pin)


class S03SubfieldsCareers(SpokenScene):
    def construct(self):
        rings, figure, band = lenses("overlap"), person(), halo()
        names = VGroup(*(label(t, x, -1.90, c, 34) for t, x, c in zip(
            ("Biological", "Psychological", "Social-cultural"), GROUP_X, LENS_COLORS)))
        details = VGroup(*(label(t, x, -2.42, TEXT, 28) for t, x in zip(
            ("body systems", "thoughts and memory", "people and habits"), GROUP_X)))
        approach = label("Biopsychosocial-cultural approach", 0, 3.16, GOLD, 35)
        self.add(bench(), schematic_tag(), rings, figure, band, names, details, approach)
        self.at("those lenses")
        self.play(FadeOut(figure), FadeOut(names), FadeOut(details), FadeOut(approach), run_time=0.53)
        core = hub()
        self.play(Transform(rings, core[:3]), Transform(band, core[3]), run_time=2.1)
        sites = [
            ("clinical and counseling", 0, 2.11, TEAL),
            ("cognitive and brain", -4.2, 1.10, BLUE),
            ("developmental and school", -3.35, -1.48, TEAL),
            ("social and forensic", 4.15, 1.10, PURPLE),
        ]
        spokes = []
        for site, cue in zip(sites, ("clinical and counseling", "fields include", "developmental school",
                                     "forensic and social")):
            self.at(cue, lead=0.43)
            line, card = spoke(*site)
            self.play(Create(line), run_time=0.35)
            self.play(FadeIn(card), run_time=0.44)
            spokes.extend((line, card))
            if len(spokes) == 2:
                self.at("support mental health", lead=0.08)
                self.play(Indicate(card, color=TEAL, scale_factor=1.035), run_time=1.25)
        self.at("human factors specialists", lead=0.90)
        line, card = spoke("human factors", 4.11, -1.23, TEAL)
        self.play(Create(line), FadeIn(card), run_time=0.45)
        spokes.extend((line, card))
        self.at("design tools to fit", lead=0.05)
        self.play(*(FadeOut(s) for s in (*spokes, rings, band)), run_time=0.48)
        dial_start, dial_end = tool_dial(), tool_dial(dense=False)
        self.play(FadeIn(dial_start), run_time=0.45)
        self.play(Transform(dial_start[2], dial_end[2]), run_time=1.79)
        self.at("clinical psychologists", lead=0.58)
        self.play(FadeOut(dial_start), run_time=0.38)
        doctorate = credential("Typically a doctorate", "Independent clinical practice")
        masters = credential("Master’s degrees", "Many school, counseling, and workplace roles")
        self.play(FadeIn(doctorate[:3]), run_time=0.48)
        self.at("typically need a doctorate", lead=0.24)
        self.play(FadeIn(doctorate[4]), run_time=0.6)
        self.at("practice independently", lead=0.30)
        self.play(FadeIn(doctorate[3]), run_time=0.52)
        self.at("many school", lead=0.09)
        self.play(FadeOut(doctorate), run_time=0.42)
        self.play(FadeIn(masters[:3]), FadeIn(masters[3]), run_time=0.6)
        self.at("use master's degrees", lead=0.29)
        self.play(FadeIn(masters[4]), run_time=0.64)
        self.finish()


def literacy_station():
    check = checked_claim(-3.8, 0.1)
    check.set_color(TEAL)
    shield = Polygon(point(-0.77, 0.81), point(0.77, 0.81), point(0.62, -0.24), point(0, -0.94),
                     point(-0.62, -0.24), color=RED, stroke_width=5, fill_color=RED, fill_opacity=0.34)
    inside = VGroup(Line(point(-0.29, 0.30), point(0.28, -0.23), color=RED, stroke_width=7),
                    Line(point(-0.29, -0.23), point(0.28, 0.30), color=RED, stroke_width=7))
    data = VGroup(plate(2.26, 1.67, 3.8, 0.12, DEEP_TEAL, BLUE),
                  *(plate(0.32, h, x, -0.48 + h / 2, BLUE, opacity=0.60, radius=0.08)
                    for h, x in zip((0.39, 0.70, 1.12), (3.28, 3.8, 4.32))))
    return check, VGroup(shield, inside), data


def test_picture(tested):
    measure = gate()
    cluster = lenses("overlap").scale(0.43).move_to(point(-4.13, 0.60))
    token = checked_claim(3.83) if tested else belief(-2.52)
    return measure, cluster, token


class S04PsychLiteracyAndIdea(SpokenScene):
    def construct(self):
        masters = credential("Master’s degrees", "Many school, counseling, and workplace roles")
        self.add(bench(), schematic_tag(), masters)
        self.at("even outside")
        self.play(FadeOut(masters), run_time=0.52)
        claim = belief(-3.3, 0.44).scale(1.52)
        glass = literacy_icon(GOLD).scale(1.27).move_to(point(-0.22, 0.20))
        self.play(FadeIn(claim), FadeIn(glass), run_time=0.91)
        self.at("psychological literacy", lead=0.42)
        literacy = label("Psychological literacy", 0, 2.31, GOLD, 38)
        self.play(FadeIn(literacy), glass.animate.shift(LEFT * 1.72), run_time=2.65)
        self.at("checking claims", lead=0.5)
        check, shield, data = literacy_station()
        self.play(FadeOut(glass), FadeOut(claim), run_time=0.34)
        evidence_label = label("Check evidence", -3.8, -1.54, TEAL, 32)
        self.play(FadeIn(check), FadeIn(evidence_label), run_time=0.75)
        self.at("spotting bias")
        bias_label = label("Spot bias", 0, -1.54, RED, 32)
        self.play(FadeIn(shield), FadeIn(bias_label), run_time=0.48)
        self.play(shield.animate.shift(RIGHT * 0.50), run_time=0.56)
        self.at("reading behavioral data", lead=0.05)
        data_label = label("Read data", 3.8, -1.54, BLUE, 32)
        self.play(FadeIn(data[0]), run_time=0.35)
        self.play(LaggedStart(*(GrowFromEdge(bar, DOWN) for bar in data[1:]), lag_ratio=0.28),
                  FadeIn(data_label), run_time=1.87)
        self.at("psychological science", lead=0.82)
        self.play(*(FadeOut(s) for s in (shield, data, literacy, evidence_label, bias_label, data_label)),
                  run_time=0.46)
        measure, cluster, token = test_picture(tested=False)
        self.play(FadeOut(check), FadeIn(measure), FadeIn(cluster), run_time=0.66)
        self.at("interacting lenses", lead=0.21)
        self.play(cluster.animate.set_stroke(width=5), run_time=0.89)
        self.play(cluster.animate.set_stroke(width=4), run_time=0.52)
        self.at("everyday beliefs", lead=0.56)
        self.play(FadeIn(token), run_time=0.5)
        self.play(token.animate.move_to(point(0, 0)), run_time=0.84)
        self.at("surveys and controlled", lead=0.15)
        surveys = label("Surveys", -3.68, -2.42, TEAL, 31)
        experiments = label("Controlled experiments", 3.78, -2.42, TEAL, 28)
        measured = checked_claim(3.83)
        self.play(FadeIn(surveys), token.animate.move_to(point(3.38, 0)), run_time=0.43)
        self.play(FadeOut(token), FadeIn(measured), run_time=0.45)
        self.at("controlled experiments", lead=0.04)
        self.play(FadeIn(experiments), run_time=0.66)
        self.finish()


def survey_population(weighted=False):
    dots = VGroup()
    for row in range(4):
        for column in range(6):
            x, y = -3.28 + (column - 2.5) * 0.65, 0.54 - row * 0.55
            radius = (0.12, 0.20, 0.15, 0.23)[(row + 2 * column) % 4] if weighted else 0.16
            dots.add(Dot(point(x, y), radius=radius, color=AMBER))
    return dots


def survey_experts():
    return VGroup(*(Dot(point(3.28 + (i % 4 - 1.5) * 0.66, 0.84 - (i // 4) * 0.66),
                        radius=0.18, color=GOLD) for i in range(16)))


def phone_network():
    cradle = plate(0.66, 0.86, -3.28, 1.32, fill=DEEP_TEAL, outline=TEAL, radius=0.10)
    screen = plate(0.40, 0.46, -3.28, 1.39, fill=TEAL, radius=0.05, opacity=0.8)
    button = Dot(point(-3.28, 1.03), radius=0.042, color=TEAL)
    links = VGroup(*(Line(point(-3.28, 0.88), d.get_center(), color=AMBER, stroke_width=1.45)
                     .set_opacity(0.48) for d in survey_population()))
    return VGroup(cradle, screen, button), links


def census_slider():
    rail = plate(2.6, 0.10, -3.28, -1.53, fill=TEAL, radius=0.035)
    thumb = Circle(radius=0.16, stroke_width=0, fill_color=TEAL, fill_opacity=1).move_to(rail)
    return VGroup(rail, thumb)


def survey_stage():
    panel = TwoPanel("1,838 U.S. adults", "16 memory experts", colors=(AMBER, GOLD),
                     top=2.61, bottom=-2.63, gap=0.45, width=12.65, size=36)
    for frame in (panel.left_frame, panel.right_frame):
        frame.set_fill(DEEP_TEAL, opacity=1)
    tracks = VGroup(*(plate(4.9, 0.25, x, -2.26, fill=BG, radius=0.09) for x in (-3.28, 3.28)))
    return panel, tracks


def prepared_survey():
    panel, tracks = survey_stage()
    return VGroup(panel, survey_population(weighted=True), survey_experts(),
                  label("Weighted to Census", -3.28, -1.58, TEAL, 29), tracks)


class S05SurveySetup(SpokenScene):
    def construct(self):
        measure, cluster, token = test_picture(tested=True)
        tests = VGroup(label("Surveys", -3.68, -2.42, TEAL, 31),
                       label("Controlled experiments", 3.78, -2.42, TEAL, 28))
        self.add(bench(), schematic_tag(), measure, cluster, token, tests)
        self.at("memory beliefs on", lead=0.68)
        self.play(FadeOut(cluster), FadeOut(tests), FadeOut(token), run_time=0.44)
        panel, tracks = survey_stage()
        public_belief = belief(-3.28, -0.06, width=2.25)
        self.play(ReplacementTransform(measure, panel.left_frame), FadeIn(panel.right_frame),
                  FadeIn(public_belief), run_time=1.9)
        handset, network = phone_network()
        adults = survey_population()
        self.at("published a phone", lead=0.48)
        self.play(FadeIn(handset), FadeOut(public_belief), run_time=0.68)
        self.play(Create(network), FadeIn(adults), run_time=1.85)
        self.at("united states adults", lead=0.65)
        self.play(FadeIn(panel.left_head), run_time=0.63)
        self.at("adults in 2011", lead=0.05)
        year = label("2011 phone survey", 0, 3.17, TEXT, 35)
        self.play(FadeIn(year), run_time=0.62)
        self.at("weighted answers", lead=0.48)
        slider = census_slider()
        self.play(FadeOut(network), FadeOut(handset), FadeOut(year), run_time=0.52)
        self.play(FadeIn(slider), run_time=0.43)
        self.at("counting some groups", lead=0.27)
        self.play(Transform(adults, survey_population(weighted=True)),
                  slider[1].animate.shift(RIGHT * 0.74), run_time=2.2)
        self.at("reflect the census", lead=0.29)
        census = label("Weighted to Census", -3.28, -1.58, TEAL, 29)
        self.play(swap(slider, census), run_time=0.67)
        self.at("compared answers", lead=0.75)
        experts = survey_experts()
        self.play(LaggedStart(*(FadeIn(dot, scale=0.68) for dot in experts), lag_ratio=0.11), run_time=2.04)
        self.at("memory researchers", lead=0.42)
        self.play(FadeIn(panel.right_head), FadeIn(tracks), run_time=0.73)
        self.finish()


SURVEY_ROWS = (
    ("Memories never change", 47.6, "15 disagreed, 1 unsure"),
    ("Hypnosis aids crime recall", 55.4, "14 disagreed, 2 unsure"),
)


def survey_plot():
    return Plot(box=(-2.23, 5.92, -2.38, 2.39), xr=(0, 60), yr=(-2.38, 2.39),
                xticks=[(p, f"{p}%") for p in (0, 20, 40, 60)], color=GREY, size=28)


def survey_tracks(plot):
    return VGroup(*(plate(plot.x1 - plot.x0 - 0.11, 0.52, (plot.x0 + plot.x1 + 0.11) / 2,
                          y, fill=SLATE, radius=0.09) for y in (1.68, 0.82, -0.39, -1.25)))


def survey_bar(plot, rate, y):
    left = plot.pt(0, y)
    right = plot.pt(rate, y)
    bar = plate(right[0] - left[0], 0.52, (left[0] + right[0]) / 2, y, fill=AMBER, radius=0.09)
    value = M(f"{rate:.1f}%", 32, BG).move_to(right + LEFT * 0.80)
    return bar, value


def replication():
    frame = plate(8.8, 4.45, y=0.06, fill=DEEP_TEAL, outline=TEAL)
    tick = checked_claim(0, 0.93)[1].scale(1.70).set_color(TEAL)
    title = label("2012 online replication", 0, -0.43, TEXT, 42)
    return frame, tick, title


class S06SurveyGap(SpokenScene):
    def construct(self):
        base = bench()
        schematic = schematic_tag()
        setup = prepared_survey()
        self.add(base, schematic, setup)
        plot = survey_plot()
        tracks = survey_tracks(plot)
        heading = label("Agreement with each statement", 0, 3.14, TEXT, 38)
        key = VGroup(label("U.S. adults", 0.07, 2.60, AMBER, 29),
                     label("Memory experts", 3.21, 2.60, GOLD, 29))
        source = scope_tag("computed (Simons and Chabris 2011)", size=26)
        chart = VGroup()
        self.at("differed widely", lead=0.54)
        left_panel = plate(3.72, 4.49, -4.48, -0.11, fill=DEEP_TEAL)
        right_panel = plate(8.51, 4.79, 1.90, -0.03, fill=DEEP_TEAL)
        chart.add(left_panel, right_panel, tracks, plot, heading, key, source)
        self.remove(setup, schematic, base)
        self.add(left_panel, right_panel, tracks)
        self.play(FadeIn(plot), FadeIn(heading), FadeIn(key), FadeIn(source), run_time=1.28)
        for (claim, rate, _), y, cue, statement_cue in zip(
            SURVEY_ROWS, (1.68, -0.39), ("47 .6", "55 .4"),
            ("memories stay permanent", "accurately recall crime"),
        ):
            self.at(cue, lead=0.85)
            bar, value = survey_bar(plot, rate, y)
            self.play(GrowFromEdge(bar, LEFT), run_time=0.60, rate_func=linear)
            self.play(FadeIn(value), run_time=0.20)
            lines = claim.replace(" never ", "\nnever ").replace(" crime ", "\ncrime ")
            statement = label(lines, -4.49, y - 0.41, TEXT, 33)
            self.at(statement_cue, lead=0.3)
            row = plate(3.43, 1.20, -4.48, y - 0.41, fill="#304951")
            self.play(FadeIn(row), FadeIn(statement), run_time=1.28)
            chart.add(bar, value, row, statement)
        self.at("zero out of 16", lead=0.42)
        for (_, _, note), y in zip(SURVEY_ROWS, (0.82, -1.25)):
            mark = Line(point(plot.x0 + 0.10, y - 0.23), point(plot.x0 + 0.10, y + 0.23),
                        color=GOLD, stroke_width=6)
            number = M("0.0%", 28, GOLD).move_to(point(-1.48, y))
            caveat = label(note, 1.22, y, TEXT, 28)
            self.play(Create(mark), FadeIn(number), FadeIn(caveat), run_time=0.46)
            chart.add(mark, number, caveat)
        equation = M("0 ÷ 16 = 0%", 34, GOLD).move_to(point(0.90, -1.96))
        self.at("experts agreed with", lead=0.24)
        self.play(FadeIn(equation), run_time=0.60)
        chart.add(equation)
        self.at("2012 online survey", lead=0.40)
        self.play(FadeOut(chart), run_time=0.51)
        card, tick, title = replication()
        self.add(bench(), schematic_tag())
        self.play(FadeIn(card), run_time=0.48)
        self.play(Create(tick), run_time=0.75)
        self.play(FadeIn(title), run_time=0.50)
        self.finish()


def car(color, flipped=False):
    body = Polygon(point(-0.90, 0.03), point(-0.80, 0.23), point(-0.39, 0.31),
                   point(-0.12, 0.64), point(0.49, 0.64), point(0.74, 0.29),
                   point(0.88, 0.23), point(0.90, 0.03), point(0.90, -0.15), point(-0.90, -0.15),
                   color=color, stroke_width=4, fill_color=color, fill_opacity=0.61)
    glass = Polygon(point(-0.27, 0.34), point(-0.06, 0.55), point(0.43, 0.55), point(0.57, 0.34),
                    stroke_width=0, fill_color=BG, fill_opacity=1)
    wheels = VGroup(*(Circle(radius=0.15, color=color, stroke_width=3, fill_color=BG, fill_opacity=1)
                      .move_to(point(x, -0.15)) for x in (-0.49, 0.48)))
    visual = VGroup(body, glass, wheels).center()
    if flipped:
        visual.flip(UP)
    return visual


def crash_film(parked=True):
    frame = plate(7.54, 1.86, 0, 1.31, fill=DEEP_TEAL, outline=TEAL)
    perforations = VGroup(*(plate(0.28, 0.095, x, y, fill=TEAL, opacity=0.60, radius=0.026)
                            for x in np.linspace(-3.43, 3.43, 15) for y in (0.54, 2.08)))
    close_x = 0.91 if parked else 2.56
    cars = VGroup(car(BLUE, flipped=True).move_to(point(-close_x, 1.28)),
                  car(TEAL).move_to(point(close_x, 1.28)))
    return VGroup(frame, perforations), cars


def calendar():
    card = plate(1.63, 1.28, 5.23, 1.45, fill=DEEP_TEAL, outline=TEAL)
    header = Line(point(4.57, 1.71), point(5.89, 1.71), color=TEAL, stroke_width=3)
    tabs = VGroup(*(Line(point(x, 2.26), point(x, 1.93), color=TEAL, stroke_width=7)
                    for x in (4.88, 5.58)))
    days = VGroup(*(plate(0.18, 0.16, x, y, fill=GOLD if (x, y) == (5.6, 1.16) else TEAL, radius=0.045)
                    for x in (4.86, 5.23, 5.6) for y in (1.45, 1.16)))
    return VGroup(card, header, tabs), days


def empty_lanes():
    tracks, names, branches = VGroup(), VGroup(), VGroup()
    for x, name in zip(GROUP_X, GROUPS):
        tracks.add(plate(2.55, 0.47, x, -1.87, fill=DEEP_TEAL, outline=TEAL))
        names.add(label(name, x, -2.43, TEXT, 33))
        route = VMobject(stroke_color=TEAL, stroke_width=4)
        points = [point(0, -0.48), point(0, -0.84)]
        if x:
            points.append(point(x, -0.84))
        route.set_points_as_corners([*points, point(x, -1.56)])
        branches.add(route)
    return tracks, names, branches


def predict_question():
    return question_card(QUESTION, y=3.10, size=40).move_to(point(0, 3.10))


def predict_picture():
    strip, cars = crash_film()
    date, days = calendar()
    tracks, names, branches = empty_lanes()
    return VGroup(bench(), schematic_tag(), strip, cars, date, days, tracks, names, branches,
                  label("150 students, no glass", 0, 0.01, TEXT, 31),
                  label("1 week later", 5.10, 0.35, GOLD, 29))


class S07PredictLoftus(SpokenScene):
    def construct(self):
        previous = VGroup(*replication())
        tag = schematic_tag()
        self.add(bench(), tag, previous)
        self.at("doubt memories stay", lead=0.45)
        self.play(FadeOut(previous), run_time=0.48)
        strip, cars = crash_film(parked=False)
        self.play(FadeIn(strip), run_time=0.91)
        self.at("1974 150 students", lead=0.43)
        self.play(FadeIn(cars), run_time=0.8)
        self.at("150 students", lead=0.5)
        count = label("150 students", 0, 0.01, TEXT, 31)
        self.play(FadeIn(count), run_time=0.67)
        self.at("watched a car", lead=0.31)
        self.play(cars[0].animate.move_to(point(-0.91, 1.28)),
                  cars[1].animate.move_to(point(0.91, 1.28)), run_time=1.42)
        no_glass = label("150 students, no glass", 0, 0.01, TEXT, 31)
        self.at("speed question used", lead=0.48)
        self.play(swap(count, no_glass), run_time=0.42)
        tracks, names, branches = empty_lanes()
        for i, cue in enumerate(("smashed or hit", "or hit", "no speed question")):
            self.at(cue, lead=0.32)
            self.play(Create(branches[i]), run_time=0.28)
            self.play(FadeIn(tracks[i]), FadeIn(names[i]), run_time=0.27)
        self.at("a week later", lead=0.49)
        date, days = calendar()
        self.play(FadeIn(date), run_time=0.45)
        self.play(LaggedStart(*(FadeIn(d) for d in days), lag_ratio=0.12),
                  FadeIn(label("1 week later", 5.10, 0.35, GOLD, 29)), run_time=0.91)
        self.at("did that word change", lead=0.04)
        self.play(FadeIn(predict_question()), run_time=0.65)
        self.at("false reports of", lead=0.08)
        self.play(*(track.animate.set_fill(TEAL, opacity=0.73) for track in tracks), run_time=1.35)
        self.at("broken glass", lead=-1.02)
        self.play(*(track.animate.set_fill(DEEP_TEAL, opacity=1) for track in tracks),
                  run_time=0.54, rate_func=linear)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_picture(), predict_question())
        self.wait(4.5)


def report_plot():
    plot = Plot(box=(-5.82, 5.55, -2.10, 2.53), xr=(-5.82, 5.55), yr=(0, 40),
                yticks=[(i, f"{i}%") for i in (0, 10, 20, 30, 40)], size=28)
    plot.set_z_index(5)
    return plot


def report_tracks(plot):
    bottom, top = plot.pt(0, 0)[1], plot.pt(0, 40)[1]
    return VGroup(*(plate(2.55, top - bottom, x, (top + bottom) / 2, fill=SLATE)
                    for x in GROUP_X))


def report_bars(plot):
    bottom = plot.pt(0, 0)[1]
    bars, values = VGroup(), VGroup()
    for x, rate in zip(GROUP_X, REPORT_RATES):
        top = plot.pt(x, rate)[1]
        bars.add(plate(2.55, top - bottom, x, (top + bottom) / 2, fill=RED))
        values.add(M(f"{rate}%", 42, BG).move_to(point(x, top - 0.44)))
    return bars.set_z_index(3), values.set_z_index(4)


def report_names():
    return empty_lanes()[1]


def report_source():
    return scope_tag("computed (Loftus and Palmer 1974)", size=26)


def report_gap(plot):
    x = 5.86
    lower = plot.pt(0, REPORT_RATES[2])[1]
    upper = plot.pt(0, REPORT_RATES[0])[1]
    outline = VMobject(stroke_color=GOLD, stroke_width=6)
    outline.set_points_as_corners([point(x - 0.22, lower), point(x, lower),
                                  point(x, upper), point(x - 0.22, upper)])
    band = plate(11.55, upper - lower, 0.08, (lower + upper) / 2, fill=GOLD, opacity=0.21, radius=0.02)
    return band.set_z_index(2), outline.set_z_index(4)


def report_equation():
    high, _, low = REPORT_RATES
    formula = VGroup(M(f"{high}% − {low}%", 37, GOLD), M(f"= {high - low} pts", 37, GOLD))
    return formula.arrange(RIGHT, buff=0.22).move_to(point(0, 3.10))


class S09RevealLoftusMath(SpokenScene):
    def construct(self):
        strip, cars = crash_film()
        date, days = calendar()
        lanes, names, branches = empty_lanes()
        setup = VGroup(strip, cars, date, days, branches,
                       label("150 students, no glass", 0, 0.01, TEXT, 31),
                       label("1 week later", 5.10, 0.35, GOLD, 29))
        table, tag, question = bench(), schematic_tag(), predict_question()
        self.add(table, tag, setup, lanes, names, question)
        self.at("yes")
        self.play(FadeOut(setup), FadeOut(table), FadeOut(tag), run_time=0.54)
        plot = report_plot()
        heading = label("False reports of broken glass", 0, 3.10, TEXT, 39)
        self.play(Transform(lanes, report_tracks(plot)), FadeIn(plot),
                  swap(question, heading), FadeIn(report_source()), run_time=1.24)
        bars, values = report_bars(plot)
        for bar, value, cue, movement in zip(
            bars, values, ("32 %", "14 % did", "12 % with"), (0.60, 0.55, 0.55),
        ):
            self.at(cue, lead=0.95)
            self.play(GrowFromEdge(bar, DOWN), run_time=movement)
            self.play(FadeIn(value), run_time=0.16)
        self.at("subtracting 12", lead=0.19)
        band, bracket = report_gap(plot)
        equation = report_equation()
        self.play(FadeOut(heading), run_time=0.28)
        self.play(GrowFromEdge(band, DOWN), Create(bracket), FadeIn(equation[0]), run_time=1.90)
        self.at("20 percentage point", lead=0.35)
        self.play(FadeIn(equation[1]), run_time=0.59)
        self.finish()


def attention_task():
    field = plate(12.0, 5.25, y=0.05, fill=SLATE)
    lamp = Dot(point(-3.50, 2.09), radius=0.23, color=TEAL)
    beam = Polygon(point(-3.50, 2.09), point(-5.55, -1.97), point(-1.45, -1.97),
                   stroke_width=0, fill_color=TEAL, fill_opacity=0.26)
    task = VGroup(*(Circle(radius=0.16, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.6)
                    .move_to(point(x, -1.21)) for x in (-4.2, -3.5, -2.8)))
    visitor = Square(side_length=0.74, color=GREY, stroke_width=4, fill_color=GREY, fill_opacity=0.67)
    visitor.rotate(PI / 4).move_to(point(5.12, 0.16))
    return field, VGroup(beam, lamp, task), visitor


class S10ReturnHandoff(SpokenScene):
    def construct(self):
        plot = report_plot()
        bars, values = report_bars(plot)
        chart = VGroup(report_tracks(plot), plot, bars, values, report_names(), report_source())
        equation = report_equation()
        band, bracket = report_gap(plot)
        self.add(chart, equation, band, bracket)
        self.at("research shows", lead=0.3)
        self.play(FadeOut(equation), FadeOut(band), FadeOut(bracket), run_time=0.54)
        scope = label("Wording can shape memory reports", 0, 3.10, GOLD, 35)
        self.at("misleading details", lead=0.42)
        self.play(FadeIn(scope), run_time=0.52)
        self.at("can shape memory", lead=0.37)
        self.play(*(bar.animate.set_fill(RED, opacity=0.7) for bar in bars), run_time=1.3)
        self.play(*(bar.animate.set_fill(RED, opacity=1) for bar in bars), run_time=0.46)
        self.at("cannot establish", lead=0.12)
        boundary = label("Original memory change remains unknown", 0, 3.10, TEXT, 33)
        self.play(swap(scope, boundary), run_time=0.68)
        self.at("original memory changed", lead=0.34)
        self.play(FadeOut(chart), run_time=0.61)
        self.add(bench(), schematic_tag())
        lingering = car(BLUE).scale(1.68).move_to(point(0, -0.13))
        unknown = label("?", 0, 1.58, GOLD, 66)
        self.play(FadeIn(lingering), FadeIn(unknown), run_time=0.77)
        self.at("missing something", lead=0.77)
        self.play(FadeOut(boundary), FadeOut(lingering), FadeOut(unknown), run_time=0.43)
        field, spotlight, visitor = attention_task()
        self.play(FadeIn(field), FadeIn(spotlight), run_time=0.57)
        self.play(FadeIn(visitor), run_time=0.51)
        self.at("while focused elsewhere", lead=0.41)
        self.play(visitor.animate.move_to(point(-0.40, 0.16)), run_time=2.2, rate_func=linear)
        self.at("inattentional blindness", lead=0.23)
        attention = label("Inattentional blindness", 0, 3.10, TEAL, 39)
        self.play(FadeIn(attention), run_time=0.65)
        self.at("together those lenses", lead=0.55)
        self.play(*(FadeOut(obj) for obj in (field, spotlight, visitor, attention)), run_time=0.48)
        measure, cluster, _ = test_picture(tested=True)
        model = person().scale(0.93).set_color(GOLD).move_to(point(3.98, 0.27))
        hunch = belief(3.98, 0.24).scale(1.65)
        self.play(FadeIn(measure), FadeIn(cluster), FadeIn(hunch), run_time=0.68)
        self.at("and measured evidence", lead=0.25)
        self.play(cluster.animate.shift(RIGHT * 0.40), run_time=0.8)
        self.at("help us check", lead=0.30)
        self.play(ReplacementTransform(hunch, model), run_time=1.32)
        self.finish()


class S11End(EndCard):
    LINE = "Psychology combines interacting lenses\nand checks intuition against measured evidence."
