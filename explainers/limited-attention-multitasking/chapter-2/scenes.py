"""Chapter 2 of Limited Attention and the Myth of Multitasking."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from bp_parts import *
from bp_style import EndCard


# Load the preceding chapter's fixed stage, landmarks, and icon artwork.
_chapter_spec = spec_from_file_location(
    "limited_attention_chapter_one", Path(__file__).resolve().parents[1] / "scenes.py"
)
chapter_one = module_from_spec(_chapter_spec)
_chapter_spec.loader.exec_module(chapter_one)

# GOLD goal and filter, TEAL detected signals, SLATE awareness, QUIET dimmed
# signals, RED missed sights and phone alerts, GREEN noticed sights, BLUE comparison.
p = chapter_one.p
label = chapter_one.label
panel = chapter_one.panel
stage = chapter_one.stage
stroke = chapter_one.stroke
SLATE = chapter_one.SLATE
QUIET = chapter_one.QUIET
COURT = "#39526B"
COURT_LINES = "#829AB0"
DARK_SHIRT = "#10151C"
TOP = chapter_one.TOP
PREDICTION = "Trained experts: spot or miss?"
OPTIONS = ("Most spot it", "Most miss it")
OBSERVERS = 192
NOTICED = 54
MISSED = 100 - NOTICED
RADIOLOGISTS = 24
MISSED_SCAN = 20
SCAN_TOP_LEFT = (-5.20, 0.94)
SCAN_MIDDLE_LEFT = (-5.04, 0.23)
SCAN_LOW_LEFT = (-4.90, -0.57)
SCAN_TOP_RIGHT = (-3.73, 1.02)
SCAN_MIDDLE_RIGHT = (-3.81, 0.20)
SCAN_LOW_RIGHT = (-3.47, -0.30)


def schematic():
    return scope_tag(size=28)


def cue_label(text, color=GOLD, x=-0.35, size=37):
    return label(text, x, TOP, color, size)


def attention_parts():
    return chapter_one.sensory_arc(), chapter_one.aperture(), chapter_one.brain()


def player(color):
    return VGroup(
        Dot(p(0, 0.20), radius=0.105, color="#BB9E86"),
        RoundedRectangle(width=0.36, height=0.31, corner_radius=0.075,
                         fill_color=color, fill_opacity=1, stroke_color=COURT_LINES, stroke_width=2),
        Line(p(-0.23, 0.09), p(0.23, 0.09), color=color, stroke_width=5),
        Line(p(-0.09, -0.12), p(-0.15, -0.27), color=color, stroke_width=5),
        Line(p(0.09, -0.12), p(0.15, -0.27), color=color, stroke_width=5),
    )


def walker(kind):
    """The person in each alternate clip, drawn as a small overhead schematic."""
    if kind == "umbrella":
        canopy = AnnularSector(inner_radius=0, outer_radius=0.46, angle=PI,
                               start_angle=0, color=chapter_one.CORAL, fill_opacity=1,
                               stroke_color=TEXT, stroke_width=1.5).shift(UP * 0.26)
        return VGroup(player(SLATE), Line(p(0.08, 0.26), p(0.08, -0.11), color=TEXT, stroke_width=2), canopy)
    silhouette = Polygon(
        p(-0.12, 0.43), p(-0.23, 0.36), p(-0.25, 0.21), p(-0.46, 0.13),
        p(-0.54, -0.25), p(-0.48, -0.35), p(-0.36, -0.34), p(-0.29, -0.12),
        p(-0.27, -0.42), p(-0.08, -0.42), p(-0.04, -0.23), p(0.08, -0.41),
        p(0.27, -0.38), p(0.29, -0.10), p(0.38, -0.32), p(0.53, -0.27),
        p(0.45, 0.11), p(0.23, 0.23), p(0.20, 0.37), p(0.09, 0.44),
        fill_color=DARK_SHIRT, fill_opacity=1, stroke_color="#667786", stroke_width=1.7,
    )
    muzzle = Ellipse(width=0.24, height=0.14, color="#343E49", stroke_width=0,
                     fill_opacity=1).move_to(p(0.01, 0.24))
    return VGroup(silhouette, muzzle)


def court(compact=False, gorilla_at_edge=False):
    """The playing floor stays fixed across the basketball scenes."""
    w = 3.25 if compact else 3.76
    x = -4.60 if compact else -4.37
    floor = panel(w, 4.56, x, 0, COURT, chapter_one.SLATE_EDGE)
    marks = VGroup(
        Line(p(x - w / 2 + 0.10, 0), p(x + w / 2 - 0.10, 0)),
        Circle(radius=0.53).move_to(p(x, 0)),
        *[Arc(radius=0.86, start_angle=PI if side > 0 else 0, angle=PI,
              arc_center=p(x, side * 2.04)) for side in (1, -1)],
    ).set_stroke(COURT_LINES, width=2, opacity=0.56)
    teams = VGroup(*[
        VGroup(*[player(color).move_to(p(x + dx, dy)) for dx, dy in places])
        for color, places in (
            (TEXT, ((-0.97, 1.57), (0.83, 0.67), (-0.85, -0.64))),
            (DARK_SHIRT, ((0.92, -1.52), (-0.90, -1.65), (0.92, 1.58))),
        )
    ])
    balls = VGroup(*[
        Dot(team[0].get_center() + p(0.24, 0), radius=0.13, color=chapter_one.CORAL,
            stroke_color="#633529", stroke_width=1.8) for team in teams
    ])
    edge = walker("gorilla").scale(0.82).move_to(p(x - 1.06, 0.27))
    edge.set_opacity(0.72).set_z_index(2)
    image = VGroup(floor, marks, teams, balls)
    if gorilla_at_edge:
        image.add(edge)
    return image, teams, balls, edge


def pass_balls(teams, balls, seconds, receivers=(1, 1), bounce=False):
    """Travel between players. The hard rule distinguishes a contact with the floor."""
    passes = []
    for team, ball, receiver, color in zip(teams, balls, receivers, (TEXT, GOLD)):
        start = ball.get_center()
        end = team[receiver].get_center() + p(0.24, 0)
        if bounce:
            contact = (start + end) / 2 + DOWN * 0.38
            path = stroke([start, contact, end], color, 16)
            motion = Succession(
                MoveAlongPath(ball, Line(start, contact), rate_func=linear),
                MoveAlongPath(ball, Line(contact, end), rate_func=linear),
            )
        else:
            path = ArcBetweenPoints(start, end, angle=0.34, color=color, stroke_width=16)
            motion = MoveAlongPath(ball, path, rate_func=linear)
        passes.append(AnimationGroup(motion, ShowPassingFlash(path, time_width=0.68, rate_func=linear)))
    return AnimationGroup(*passes, run_time=seconds)


def focus_beam(y=0.67, edge_x=-2.73, strength=0.15):
    return chapter_one.spotlight(y, left=edge_x).set_fill(opacity=strength)


def trace(scene, source, y, seconds=2, selected=False):
    """Follow a signal to the receptors and then to the narrow filter."""
    start_x, start_y = source
    packets = chapter_one.stream((start_y,), (start_x, start_x - 0.37))
    scene.add(packets)
    chapter_one.transmit(scene, packets, -1.48 - start_x, y - start_y, seconds * 0.48)
    target = 3.94 if selected else 0.11
    chapter_one.transmit(scene, packets, target + 1.48, -y if selected else 0,
                         seconds * 0.52, GOLD if selected else QUIET)
    scene.play(FadeOut(packets), run_time=0.30)


def court_world(compact=False, gorilla_at_edge=False):
    arc, gate, brain = attention_parts()
    picture, teams, balls, edge = court(compact, gorilla_at_edge)
    return VGroup(stage(), picture, focus_beam(), arc, gate, brain, schematic()), picture, teams, balls, edge


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        world, picture, teams, balls, edge = court_world(compact=True, gorilla_at_edge=True)
        question = cue_label("How many would notice?", size=43)
        self.add(world, question)
        self.at("limited filter")
        chosen = chapter_one.stream((0.51,), (-2.34, -2.71))
        other = chapter_one.stream((-0.94,), (-2.34, -2.71))
        self.add(chosen, other)
        self.play(chosen.animate.shift(p(2.5, -0.51)).set_color(GOLD),
                  other.animate.shift(RIGHT * 1.43), run_time=1.54, rate_func=linear)
        self.at("dimming outside")
        self.play(chosen.animate.shift(RIGHT * 3.45),
                  other.animate.shift(RIGHT * 0.78).set_color(QUIET), run_time=2.85, rate_func=linear)
        self.play(FadeOut(chosen), FadeOut(other), run_time=0.30)
        self.at("picture someone")
        self.play(edge.animate.set_opacity(1), pass_balls(teams, balls, 2.08), run_time=2.08)
        self.at("walking right across")
        self.play(edge.animate.move_to(p(-3.51, -0.35)), pass_balls(teams, balls, 2.95, (2, 2)),
                  run_time=2.95, rate_func=linear)
        self.at("how many people")
        trace(self, (-2.89, -0.35), -0.64, seconds=1.65)
        self.at("how do scientists test")
        self.play(FadeOut(edge), Transform(world[2], focus_beam(-0.64, strength=0.39)),
                  pass_balls(teams, balls, 2.27, (0, 0)), run_time=2.27)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Limited Attention and the Myth of Multitasking"
    TITLE = "Inside the Invisible Gorilla Test"

    def construct(self):
        world, _, teams, balls, _ = court_world(compact=True, gorilla_at_edge=True)
        title = fit_text(self.TITLE, max_w=11.7, size=50, min_size=38, font=TITLE_FONT).move_to(p(-0.4, TOP))
        lesson = caption(self.LESSON, size=28, y=-3.03)
        packets = chapter_one.stream((0.59,), (-2.58, -2.93))
        self.add(world, title, lesson, packets)
        self.play(pass_balls(teams, balls, 2.0), packets.animate.shift(p(2.64, -0.59)),
                  run_time=2.0, rate_func=linear)


class S02BasketballSetup(SpokenScene):
    def construct(self):
        world, _, teams, balls, _ = court_world()
        self.add(world)
        self.at("in 1999")
        study = cue_label("Simons and Chabris · 1999")
        self.play(FadeIn(study), pass_balls(teams, balls, 2.65), run_time=2.65)
        self.play(pass_balls(teams, balls, 2.98, (2, 2)))
        self.at("228 observers")
        watched = cue_label("228 watched", BLUE)
        rail = panel(4.75, 1.53, 3.55, -0.30, chapter_one.PANEL, chapter_one.SLATE_EDGE, 0.08)
        left = rail.get_left()[0] + 0.05

        def fill_bar(fraction, color):
            width = 4.65 * fraction
            return Rectangle(width=width, height=1.43, stroke_width=0,
                             fill_color=color, fill_opacity=0.78).move_to(p(left + width / 2, -0.30))

        all_observers = fill_bar(1, BLUE)
        self.play(FadeOut(world[5]), FadeIn(rail), swap(study, watched), run_time=0.75)
        self.play(GrowFromEdge(all_observers, LEFT), pass_balls(teams, balls, 2.98, (0, 0)), run_time=2.98)
        self.at("75 second video")
        duration = cue_label("75 s", GOLD)
        running = fill_bar(0.48, GOLD)
        self.play(swap(watched, duration), FadeOut(all_observers), run_time=0.57)
        self.play(GrowFromEdge(running, LEFT), pass_balls(teams, balls, 1.85), run_time=1.85)
        self.at("teams passing basketballs")
        self.play(Transform(running, fill_bar(1, GOLD)), pass_balls(teams, balls, 2.83, (2, 2)),
                  run_time=2.83)
        self.at("researchers analyzed")
        self.play(FadeOut(duration), FadeOut(running), pass_balls(teams, balls, 1.57, (0, 0)),
                  run_time=1.57)
        self.at("192 observers")
        analyzed = cue_label(f"{OBSERVERS} analyzed", BLUE)
        eligible = fill_bar(OBSERVERS / 228, BLUE)
        self.play(FadeIn(analyzed), GrowFromEdge(eligible, LEFT), pass_balls(teams, balls, 1.98),
                  run_time=1.98)
        self.at("one team wore")
        white = label("White shirts", 3.76, 0.70, TEXT, 33)
        black = label("Black shirts", 3.76, -0.26, TEXT, 33)
        self.play(FadeOut(analyzed), FadeOut(eligible), FadeOut(rail), run_time=0.40)
        self.play(FadeIn(chapter_one.brain()), FadeIn(white), pass_balls(teams, balls, 1.33, (2, 2)),
                  run_time=1.33)
        self.at("other wore black")
        self.play(FadeIn(black), run_time=0.58)
        self.finish()


class S03RulesAndWalker(SpokenScene):
    def construct(self):
        world, _, teams, balls, _ = court_world()
        self.add(world)
        self.at("observer tracked one team")
        self.play(pass_balls(teams, balls, 2.95))
        self.at("easy task watchers")
        easy = boxed_label("Easy: total passes", GOLD, size=30).move_to(p(-2.55, TOP))
        self.play(FadeIn(easy), pass_balls(teams, balls, 3.13, (2, 2)))
        self.at("hard task watchers")
        hard = boxed_label("Hard: bounce + air", GOLD, size=30).move_to(p(2.13, TOP))
        self.play(FadeIn(hard), pass_balls(teams, balls, 2.03, (0, 0), bounce=True))
        self.at("air passes separately")
        self.play(pass_balls(teams, balls, 1.83, (1, 1)))
        self.play(FadeOut(easy), FadeOut(hard), run_time=0.34)

        self.at("about 45 seconds")
        clock = Plot(box=(1.62, 5.74, 0.47, 0.75), xr=(0, 75), yr=(0, 1), color=COURT_LINES)
        time = ValueTracker(0)
        marker = clock.dot(time.get_value, lambda: 0, color=GOLD, ring=GOLD)
        time_label = label("about 45 s", 3.68, 1.29, GOLD, 32)
        self.add(clock.axes[0], marker)
        self.play(time.animate.set_value(45), run_time=1.32, rate_func=linear)
        self.play(FadeIn(time_label), run_time=0.30)

        self.at("woman with an open")
        entrance, exit = p(-5.55, 0.22), p(-3.13, -0.04)
        umbrella = walker("umbrella").scale(0.85).move_to(entrance).set_z_index(2)
        gorilla = walker("gorilla").scale(0.92).move_to(entrance).set_z_index(2)
        self.add(umbrella)
        self.play(umbrella.animate.move_to(exit), pass_balls(teams, balls, 2.01, (2, 2)),
                  run_time=2.01, rate_func=linear)
        self.remove(umbrella)
        self.at("gorilla suited walker")
        self.add(gorilla)
        teal = chapter_one.stream((-0.25,), (-3.13, -3.50))
        self.play(gorilla.animate.move_to(exit), FadeIn(teal), pass_balls(teams, balls, 2.02, (0, 0)),
                  run_time=2.02, rate_func=linear)
        self.at("each stayed visible")
        window = label("about 5 s each", 3.68, -0.24, GOLD, 32)
        self.play(FadeOut(gorilla), FadeIn(window), teal.animate.shift(p(1.64, -0.10)),
                  pass_balls(teams, balls, 1.63, (2, 2)), run_time=1.63)
        self.play(teal.animate.shift(RIGHT * 1.48).set_color(QUIET), run_time=0.75)
        self.finish()


def result_bar():
    """Complementary areas use the percentages reported in the lesson."""
    x, width, y, height = 3.38, 5.25, -0.45, 1.72
    left = x - width / 2
    outline = panel(width + 0.08, height + 0.08, x, y, chapter_one.PANEL, chapter_one.SLATE_EDGE, 0.07)
    green_width = width * NOTICED / 100
    red_width = width * MISSED / 100
    green = Rectangle(width=green_width, height=height, fill_color=GREEN, fill_opacity=1,
                      stroke_width=0).move_to(p(left + green_width / 2, y))
    red = Rectangle(width=red_width, height=height, fill_color=RED, fill_opacity=1,
                    stroke_width=0).move_to(p(left + green_width + red_width / 2, y))
    return outline, green, red


class S04OverallMath(SpokenScene):
    def construct(self):
        world, _, _, _, _ = court_world()
        brain = world[5]
        sample = label(f"Computed: {OBSERVERS} observers", 3.38, 1.78, TEXT, 30)
        outline, green, red = result_bar()
        self.add(world)
        self.at("asked who noticed")
        self.play(FadeOut(brain), FadeIn(outline), run_time=2.58)
        self.at("among the observers")
        self.play(FadeIn(sample), run_time=1.00)
        self.at("54 percent noticed")
        self.play(GrowFromEdge(green, LEFT), run_time=1.80)
        noticed = label(f"{NOTICED}% noticed", green.get_x(), -1.66, GREEN, 31)
        self.play(FadeIn(noticed), run_time=0.75)

        self.at("percent missed equals")
        rule = cue_label("Missed = 100% − Noticed", size=38)
        self.play(FadeIn(rule), run_time=0.52)
        self.at("100 percent minus")
        hundred = M("100%", 35).move_to(p(1.68, 0.85))
        self.play(FadeIn(hundred), run_time=0.49)
        self.at("minus 54 percent")
        subtract = M(f"− {NOTICED}%", 35, GREEN).move_to(p(3.28, 0.85))
        self.play(FadeIn(subtract), run_time=0.64)
        self.at("or 46 percent")
        equals = M(f"= {MISSED}%", 35, RED).move_to(p(5.03, 0.85))
        self.play(FadeIn(equals), GrowFromEdge(red, LEFT), run_time=1.13)
        missed = label(f"{MISSED}% missed", red.get_x(), -1.66, RED, 31)
        self.play(FadeIn(missed), run_time=0.68)
        self.at("fair tests measure")
        self.play(FadeOut(rule), FadeOut(hundred), FadeOut(subtract), FadeOut(equals), run_time=0.48)
        trace(self, (-2.89, -0.82), -0.65, seconds=2.34)
        self.at("distractions hurt performance")
        fair = cue_label("Effects of distractions", size=38)
        self.play(FadeIn(fair), run_time=1.35)
        self.finish()


def scan_slice():
    """An illustrative chest slice with a matched search target in each lung."""
    plate = Ellipse(width=3.60, height=4.23, color="#ABB2BA", stroke_width=3,
                    fill_color="#7C858E", fill_opacity=1).move_to(p(-4.37, 0))
    lungs = VGroup(*[
        Ellipse(width=1.24, height=2.93, color="#9AA4AC", stroke_width=2,
                fill_color="#303845", fill_opacity=1).rotate(side * 0.16)
        .move_to(p(-4.37 + side * 0.71, 0.19)) for side in (-1, 1)
    ])
    spine = Circle(radius=0.21, fill_color="#BFC2C6", fill_opacity=1, stroke_width=0).move_to(p(-4.36, -1.35))
    nodules = VGroup(*[Dot(p(x, y), radius=0.075, color=WHITE) for x, y in (
        SCAN_TOP_LEFT, SCAN_MIDDLE_LEFT, SCAN_LOW_LEFT, SCAN_TOP_RIGHT, SCAN_MIDDLE_RIGHT, SCAN_LOW_RIGHT,
    )]).set_z_index(2)
    surprise = walker("gorilla").scale(0.63).move_to(p(-3.57, -0.81)).set_z_index(2)
    return VGroup(plate, lungs, spine, nodules), nodules, surprise


def scan_beam(target):
    x, y = target
    region = Ellipse(width=0.91, height=0.80, stroke_color=GOLD, stroke_width=4,
                     fill_color=GOLD, fill_opacity=0.61).move_to(p(x, y))
    return VGroup(focus_beam(y, x, strength=0.29), region)


def scan_world(target=SCAN_MIDDLE_RIGHT):
    arc, gate, brain = attention_parts()
    scan, nodules, surprise = scan_slice()
    picture = VGroup(stage(), scan, scan_beam(target), arc, gate, brain, schematic(), surprise)
    return picture, scan, nodules, surprise


def prediction_card():
    return question_card(PREDICTION, OPTIONS, y=TOP, size=40, chip_size=30, chips_at=p(3.75, 0.59))


def scan_search(beam, first, second, seconds):
    """Move the search between specific nodule positions, leaving the scan fixed."""
    return Succession(
        Transform(beam, scan_beam(first), run_time=seconds * 0.45, rate_func=linear),
        Transform(beam, scan_beam(second), run_time=seconds * 0.55, rate_func=linear),
    )


class S05PredictRadiologists(SpokenScene):
    def construct(self):
        world, court_picture, _, _, _ = court_world()
        outline, green, red = result_bar()
        stats = VGroup(outline, green, red,
                       label(f"{NOTICED}% noticed", green.get_x(), -1.66, GREEN, 31),
                       label(f"{MISSED}% missed", red.get_x(), -1.66, RED, 31))
        world.remove(world[5])
        self.add(world, stats)
        self.at("mostly university students")
        group = cue_label("Mostly university students", BLUE)
        self.play(FadeIn(group), run_time=0.80)
        self.at("could expert training")
        self.play(FadeOut(stats), FadeOut(group), FadeIn(chapter_one.brain()), run_time=0.39)
        scan, _, surprise = scan_slice()
        beam = scan_beam(SCAN_TOP_RIGHT)
        self.play(FadeOut(court_picture, scale=0.89), FadeIn(scan, scale=1.10),
                  FadeOut(world[2]), FadeIn(beam), run_time=2.79)

        self.at("24 radiologists")
        experts = cue_label(f"{RADIOLOGISTS} radiologists", BLUE)
        self.play(FadeIn(experts), run_time=0.90)
        self.at("doctors who read scans")
        self.play(scan_search(beam, SCAN_TOP_LEFT, SCAN_MIDDLE_RIGHT, 1.83))
        self.at("checked chest scans")
        self.play(scan_search(beam, SCAN_LOW_LEFT, SCAN_TOP_RIGHT, 2.07))
        self.at("lung nodules")
        nodule_label = label("Lung nodules", 3.72, 0.63, TEXT, 35)
        self.play(FadeIn(nodule_label), run_time=0.56)
        self.play(scan_search(beam, SCAN_MIDDLE_LEFT, SCAN_MIDDLE_RIGHT, 1.52))
        self.at("researchers inserted")
        self.play(FadeOut(nodule_label), FadeIn(surprise), run_time=1.04)
        self.play(scan_search(beam, SCAN_LOW_LEFT, SCAN_TOP_LEFT, 2.56))
        self.at("will most experts")
        self.play(FadeOut(experts), run_time=0.33)
        question = prediction_card()
        final_scan_time = self.narration_s + 0.4 - self.elapsed()
        final_search = Succession(
            Transform(beam, scan_beam(SCAN_LOW_LEFT), run_time=final_scan_time - 0.87, rate_func=linear),
            Transform(beam, scan_beam(SCAN_MIDDLE_RIGHT), run_time=0.87, rate_func=linear),
        )
        self.play(FadeIn(question.question), FadeIn(question.chips),
                  final_search)
        self.finish()


class S06PredictPause(NarratedScene):
    def construct(self):
        picture, _, _, _ = scan_world()
        self.add(picture, prediction_card())
        self.wait(4.5)


def observer_grid():
    return VGroup(*[
        RoundedRectangle(width=0.62, height=0.62, corner_radius=0.09,
                         fill_color=SLATE, fill_opacity=1, stroke_color=chapter_one.SLATE_EDGE,
                         stroke_width=2).move_to(p(1.22 + (i % 6) * 0.89, 1.93 - (i // 6) * 0.90))
        for i in range(RADIOLOGISTS)
    ])


def missed_signal():
    return chapter_one.stream((-0.67,), (-0.55, -0.85), QUIET)


class S07RevealRadiologists(SpokenScene):
    def construct(self):
        picture, _, _, surprise = scan_world()
        brain = picture[5]
        question = prediction_card()
        self.add(picture, question)
        self.at("most missed it")
        answer = question.chips[1]
        self.play(answer[0].animate.set_fill(RED, opacity=0.85).set_stroke(RED),
                  answer[1].animate.set_color(BG), run_time=0.55)
        self.wait(0.95)
        self.play(FadeOut(question), FadeOut(brain), run_time=0.72)
        grid = observer_grid()
        sample = cue_label(f"{RADIOLOGISTS} radiologists", BLUE)
        self.at("24 radiologists", lead=0.58)
        self.play(LaggedStart(*[FadeIn(slot) for slot in grid], lag_ratio=0.052), FadeIn(sample), run_time=1.35)
        self.at("20 did not report")
        self.play(LaggedStart(*[slot.animate.set_fill(RED).set_stroke(RED)
                               for slot in grid[:MISSED_SCAN]], lag_ratio=0.082), run_time=2.28)
        self.at("divide missed by total")
        formula = label("Missed ÷ Total", 3.56, -1.60, TEXT, 35)
        self.play(FadeIn(formula), run_time=0.56)
        self.at("20 over 24")
        numerator = M(f"{MISSED_SCAN}", 35, RED).move_to(p(1.31, -2.20))
        denominator = M(f"÷ {RADIOLOGISTS}", 35).move_to(p(2.62, -2.20))
        decimal = M(f"≈ {MISSED_SCAN / RADIOLOGISTS:.2f}", 35).move_to(p(4.44, -2.20))
        self.play(FadeIn(numerator), run_time=0.30)
        self.at("over 24 is about")
        self.play(FadeIn(denominator), run_time=0.58)
        self.at("is about 0 83")
        self.play(FadeIn(decimal), run_time=0.72)
        self.at("or 83")
        result = cue_label(f"{MISSED_SCAN / RADIOLOGISTS:.0%} missed", RED, size=44)
        self.play(swap(sample, result), run_time=0.83)
        self.at("missing a visible surprise")
        self.play(FadeOut(formula), FadeOut(numerator), FadeOut(denominator), FadeOut(decimal),
                  FadeOut(grid), run_time=0.37)
        self.play(FadeIn(brain), run_time=0.45)
        self.play(swap(result, cue_label("Inattentional blindness", GOLD, size=41)), run_time=1.13)
        blocked_signal = missed_signal()
        signal = blocked_signal.copy().set_color(TEAL).move_to(surprise.get_center() + RIGHT * 0.17)
        self.add(signal)
        self.at("while focused elsewhere")
        chapter_one.transmit(self, signal, 1.89, 0.11, 1.64)
        self.at("inattentional blindness")
        dx, dy, _ = blocked_signal.get_center() - signal.get_center()
        chapter_one.transmit(self, signal, dx, dy, 1.62, QUIET)
        self.at("focus can hide clear sights")
        self.play(scan_search(picture[2], SCAN_TOP_LEFT, SCAN_TOP_RIGHT, 2.72))
        self.finish()


def comparison_frame(left_title, right_title, colors=(BLUE, GOLD)):
    frame = TwoPanel(left_title, right_title, top=2.28, bottom=-2.30, width=12.40,
                     gap=0.34, size=31, colors=colors)
    for boundary in (frame.left_frame, frame.right_frame):
        boundary.set_fill(chapter_one.TABLE, opacity=1)
    return frame


def comparison_gate():
    return chapter_one.aperture().rotate(PI / 2).scale(0.64).move_to(p(-0.35, 3.12))


def plant(position):
    pot = Polygon(p(-0.57, 0.12), p(0.57, 0.12), p(0.39, -0.77), p(-0.39, -0.77),
                  fill_color="#806050", fill_opacity=1, stroke_color="#AC8670", stroke_width=3)
    rim = panel(1.24, 0.18, 0, 0.14, "#674B40", "#AC8670", 0.07)
    stalk = Line(p(0, 0.22), p(0, 1.57), color=GREEN, stroke_width=7)
    foliage = VGroup(*[
        Ellipse(width=0.79, height=0.35, fill_color=GREEN, fill_opacity=1,
                stroke_width=0).rotate(a).move_to(p(x, y))
        for a, x, y in ((-0.49, -0.37, 1.18), (0.49, 0.38, 1.32), (-0.55, -0.36, 0.71), (0.56, 0.34, 0.87))
    ])
    return VGroup(pot, rim, stalk, foliage).scale(1.24).move_to(position)


def water_drop():
    return VMobject(fill_color=BLUE, fill_opacity=1, stroke_width=0).set_points_smoothly([
        p(0, 0.34), p(-0.17, 0.02), p(-0.14, -0.14), p(0, -0.19),
        p(0.14, -0.14), p(0.17, 0.02), p(0, 0.34)
    ])


def plant_world():
    return (
        VGroup(stage(), comparison_gate(), schematic()),
        comparison_frame("Plain water: control group", "Tested change"),
        plant(p(-3.19, -0.28)),
        plant(p(3.19, -0.28)),
    )


def baseline_line():
    line = DashedLine(p(-5.63, -1.85), p(5.63, -1.85), color=BLUE, dash_length=0.18, stroke_width=7)
    return VGroup(line, label("Baseline", -3.19, -2.91, BLUE, 34))


def fertilizer_tag():
    return boxed_label("Fertilizer", GOLD, 28, pad=0.16, fill_opacity=0.24).move_to(p(5.02, -0.84))


class S08ControlGroup(SpokenScene):
    def construct(self):
        old, _, _, _ = scan_world(target=SCAN_TOP_RIGHT)
        _, picture, beam, arc, gate, brain, _, surprise = old
        signal = missed_signal()
        heading = cue_label("Inattentional blindness", GOLD, size=41)
        self.add(old, signal, heading)
        self.at("testing everyday distractions")
        _, tracks, control, treatment = plant_world()
        self.play(FadeOut(heading), run_time=0.34)
        self.play(FadeOut(picture), FadeOut(beam), FadeOut(arc), FadeOut(brain), FadeOut(surprise),
                  FadeOut(signal), Transform(gate, comparison_gate()), run_time=0.90)
        self.play(FadeIn(tracks.left_frame), FadeIn(tracks.right_frame),
                  Create(control), Create(treatment), run_time=2.63)
        self.at("control group skips")
        self.play(FadeIn(tracks.left_head), FadeIn(tracks.right_head), run_time=1.06)
        self.at("something to compare with")
        self.play(tracks.left_frame.animate.set_stroke(width=7),
                  tracks.right_frame.animate.set_stroke(width=7), run_time=1.02)
        self.at("plants given plain water")
        drops = VGroup(*[water_drop().scale(0.75).move_to(p(-5.13 + i * 0.34, 1.10 - i * 0.28))
                         for i in range(3)])
        self.play(FadeIn(drops), run_time=0.43)
        self.play(drops.animate.shift(p(0.14, -0.58)), run_time=0.97, rate_func=linear)
        self.at("fertilizer test")
        fertilizer = fertilizer_tag()
        self.play(FadeOut(drops), FadeIn(fertilizer, shift=LEFT * 0.08), run_time=1.21)
        self.at("result is the baseline")
        baseline = baseline_line()
        self.play(Create(baseline[0]), tracks.left_frame.animate.set_fill(SLATE, opacity=1), run_time=1.34)
        self.play(FadeIn(baseline[1]), run_time=0.72)
        self.finish()


def timer():
    circle = Circle(radius=0.37, color=GOLD, stroke_width=3.5)
    stem = Line(p(0, 0), p(0, 0.22), color=GOLD, stroke_width=4)
    hand = Line(p(0, 0), p(0.18, -0.07), color=GOLD, stroke_width=4)
    return VGroup(circle, stem, hand)


def blank_alert():
    return VGroup(
        RoundedRectangle(width=0.77, height=0.52, corner_radius=0.10,
                         stroke_color=RED, fill_color=RED, fill_opacity=0.24, stroke_width=3),
        *[Line(p(a, 0.37), p(a * 1.45, 0.59), color=RED, stroke_width=3) for a in (-0.23, 0, 0.23)]
    )


def desk(x, after_reading=False):
    surface = panel(5.34, 2.01, x, -0.43, SLATE, chapter_one.SLATE_EDGE, 0.16)
    page = panel(0.78, 0.78, 0, 0, "#5B4B2F", GOLD, 0.08)
    lines = VGroup(*[
        Line(p(-0.23, y), p(end, y), color=GOLD, stroke_width=2.6)
        for y, end in ((0.16, 0.23), (0, 0.23), (-0.16, 0.11))
    ])
    article = VGroup(page, lines).move_to(p(x + (-0.34 if after_reading else -1.78), -0.45))
    divider = VGroup(
        Line(p(x - 0.88, -1.20), p(x - 0.88, -0.89), stroke_width=6, color=GOLD),
        Line(p(x - 0.88, -0.01), p(x - 0.88, 0.31), stroke_width=6, color=GOLD),
    )
    clock = timer().move_to(p(x + 0.63, -0.45))
    if after_reading:
        clock[2].rotate(-PI, about_point=clock.get_center())
    phone_status = chapter_one.phone()
    mobile = VGroup(phone_status[0], phone_status[3]).move_to(p(x + 1.77, -0.45))
    question = label("?", x + 1.77, -0.38, BLUE, 29)
    return VGroup(surface, article, divider, clock, mobile, question)


def reading_world(after_reading=False):
    return (
        VGroup(stage(), comparison_gate(), schematic()),
        comparison_frame("Group A", "Group B", colors=(BLUE, BLUE)),
        VGroup(*[desk(x, after_reading) for x in (-3.19, 3.19)]),
    )


def name_draw():
    cup = Polygon(p(-0.48, 0.08), p(0.48, 0.08), p(0.37, -0.49), p(-0.37, -0.49),
                  stroke_color=BLUE, stroke_width=3, fill_color=SLATE, fill_opacity=1)
    slips = VGroup(*[
        Rectangle(width=0.33, height=0.49, stroke_color=BLUE, stroke_width=2,
                  fill_color=TEXT, fill_opacity=1).rotate(angle).move_to(p(x, 0.16))
        for angle, x in ((0.21, -0.22), (-0.18, 0.04), (-0.35, 0.27))
    ])
    VGroup(cup, slips).scale(0.85, about_point=ORIGIN).shift(p(0, 3.05))
    return cup, slips


def balance_caption():
    return caption("Kept identical", color=GOLD, size=34, y=-2.91)


class S09FairPhoneTest(SpokenScene):
    def construct(self):
        common, plants, control, treatment = plant_world()
        fertilizer = fertilizer_tag()
        baseline = baseline_line()
        _, tracks, desks = reading_world()
        for boundary in (plants.left_frame, plants.right_frame):
            boundary.set_stroke(width=7)
        plants.left_frame.set_fill(SLATE, opacity=1)
        self.add(common, plants, control, treatment, fertilizer, baseline)
        self.at("now test whether")
        self.play(FadeOut(plants.left_head), FadeOut(plants.right_head),
                  FadeOut(fertilizer), FadeOut(baseline), run_time=0.44)
        self.play(FadeOut(control), FadeOut(treatment), Transform(plants.left_frame, tracks.left_frame),
                  Transform(plants.right_frame, tracks.right_frame), FadeIn(desks), FadeIn(tracks.left_head),
                  FadeIn(tracks.right_head), run_time=1.44)
        icon = blank_alert().scale(0.85).move_to(p(0.15, -3.12))
        schedule = label("Every 2 minutes", -2.08, -3.12, RED, 32)
        self.at("lower reading comprehension")
        self.play(Create(icon), FadeIn(schedule), run_time=1.12)

        self.at("drawing names")
        self.play(FadeOut(icon), FadeOut(schedule), FadeOut(common[1]), run_time=0.42)
        cup, slips = name_draw()
        draw_label = cue_label("Random assignment", BLUE, x=-3.60)
        self.play(FadeIn(slips), FadeIn(cup), FadeIn(draw_label), run_time=0.62)
        self.play(slips[1].animate.shift(UP * 0.28), run_time=0.68)
        self.play(*[
            MoveAlongPath(slip, CubicBezier(slip.get_center(), p(side * 1.30, 3.45),
                                           p(side * 0.68, 1.04), p(side * 3.19, 1.18)))
            for slip, side in zip(slips[1:], (-1, 1))
        ], run_time=1.72)
        self.play(FadeOut(slips), FadeOut(cup), FadeOut(draw_label), run_time=0.33)
        self.play(FadeIn(common[1]), run_time=0.30)

        self.at("keep the article")
        same = balance_caption()
        self.play(FadeIn(same), *[desk[1].animate.shift(RIGHT * 1.44) for desk in desks], run_time=1.06)
        self.at("time limit")
        self.play(*[Rotate(desk[3][2], angle=-PI, about_point=desk[3].get_center()) for desk in desks],
                  run_time=0.73)
        self.at("quiz quiet rooms")
        shared = cue_label("Same quiz · Quiet rooms", TEXT, size=32)
        self.play(FadeOut(common[1]), run_time=0.28)
        self.play(FadeIn(shared), run_time=0.78)
        self.at("phone spot identical")
        holders = VGroup(*[SurroundingRectangle(desk[4], buff=0.12, color=BLUE, corner_radius=0.15)
                           for desk in desks])
        self.play(Create(holders), run_time=1.18)

        self.at("vary only the alert")
        self.play(FadeOut(holders), FadeOut(shared), FadeOut(same), run_time=0.42)
        preview = blank_alert().move_to(p(2.40, 3.20))
        interval = label("Every 2 minutes", -0.45, TOP, RED, 35)
        self.play(FadeIn(preview), FadeIn(interval), run_time=1.40)
        self.at("blank test alerts")
        privacy = caption("Blank test alerts", color=RED, size=35, y=-2.91)
        self.play(FadeIn(privacy), run_time=1.00)
        self.play(preview.animate.set_color(RED).scale(1.10), run_time=0.85)
        self.finish()


def score_bands():
    """Schematic example with no empirical scores or numeric scale."""
    plot = Plot(box=(-3.86, 5.64, -2.0, 2.20), xr=(0, 1), yr=(0, 1))
    examples = (
        ("No alerts", 0.72, 0.12, BLUE, 0.74),
        ("Alerts", 0.32, 0.12, RED, 0.28),
    )
    names, bands, dots, averages, spreads, ranges = (VGroup() for _ in range(6))
    for name, center, width, color, y in examples:
        scores = center + width * np.array([-1, -0.61, -0.34, -0.12, 0.12, 0.34, 0.61, 1])
        mean = np.mean(scores)
        start, end = plot.pt(scores.min(), y), plot.pt(scores.max(), y)
        axis = plot.pt(mean, y)
        bands.add(panel(9.70, 1.36, 0.91, axis[1], SLATE, chapter_one.SLATE_EDGE, 0.16))
        names.add(label(name, -5.17, axis[1], color, 33))
        dots.add(VGroup(*[Dot(plot.pt(score, y) + p(0, 0.19 * (-1) ** i), radius=0.091, color=color)
                          for i, score in enumerate(scores)]))
        mark = Line(axis + DOWN * 0.40, axis + UP * 0.40, color=TEXT, stroke_width=4.7)
        averages.add(mark)
        ranges.add(RoundedRectangle(width=end[0] - start[0] + 0.37, height=0.97, corner_radius=0.12,
                                    fill_color=color, fill_opacity=0.32, stroke_width=0).move_to(axis))
        spreads.add(BraceBetweenPoints(start + DOWN * 0.25, end + DOWN * 0.25,
                                      direction=DOWN, color=color).stretch(0.80, dim=1, about_point=axis))
    gap = VGroup(DoubleArrow(p(averages[1].get_x(), -2.02), p(averages[0].get_x(), -2.02),
                             buff=0, color=GOLD, stroke_width=4, tip_length=0.18),
                 label("Gap between averages", 1.08, -2.94, GOLD, 34))
    return names, bands, dots, averages, spreads, ranges, gap


class S10AveragesAndHandoff(SpokenScene):
    def construct(self):
        base, tracks, desks = reading_world(after_reading=True)
        self.add(base[0], base[2], tracks, desks)
        self.at("compare average quiz scores")
        names, bands, dots, means, spreads, ranges, gap = score_bands()
        mean_label = cue_label("Group averages", TEXT, size=38)
        self.play(FadeOut(desks), FadeOut(tracks), run_time=0.27)
        self.play(FadeIn(bands), FadeIn(names), run_time=0.27)
        self.play(
            FadeIn(mean_label, run_time=0.23),
            LaggedStart(*[GrowFromCenter(dot) for row in dots for dot in row], lag_ratio=0.063, run_time=0.55),
        )
        self.play(Create(means), run_time=0.62)
        self.at("how much scores vary")
        spread_label = cue_label("Within-group spread", TEXT, size=38)
        ranges.set_z_index(1).set_fill(opacity=0.48)
        for content in (dots, means, spreads):
            content.set_z_index(2)
        self.play(swap(mean_label, spread_label), Create(spreads),
                  *[GrowFromCenter(band) for band in ranges], run_time=1.58)
        self.at("much lower alert average")
        self.play(ranges[1].animate.set_fill(opacity=0.72),
                  means[1].animate.set_color(RED).set_stroke(width=7), run_time=1.34)
        self.at("if the gap is large")
        condition = cue_label("If the gap is large", GOLD, size=38)
        self.play(swap(spread_label, condition, run_time=0.44),
                  GrowFromCenter(gap[0], run_time=1.64), FadeIn(gap[1], run_time=1.64))
        self.at("holding everything else steady")
        steady = cue_label("Hold everything else steady", GOLD, size=38)
        self.play(swap(condition, steady, run_time=0.44),
                  ranges[0].animate(run_time=1.24).set_fill(opacity=0.65))
        self.at("effect of interruptions")
        self.play(gap[0].animate.set_stroke(width=8), run_time=0.93)

        self.at("next predict the basketball", lead=0.90)
        self.play(FadeOut(VGroup(names, bands, dots, means, spreads, ranges, gap, steady)), run_time=0.49)
        court_picture, teams, balls, _ = court()
        prompt_space = panel(5.44, 4.56, 3.35, 0, SLATE, chapter_one.SLATE_EDGE)
        self.add(court_picture, prompt_space)
        offers = [
            label("Easy or Hard?", 3.35, 1.09, GOLD, 38),
            label("Black or White team?", 3.35, 0.04, TEXT, 33),
            label("Which control group?", 3.35, -1.01, BLUE, 33),
        ]
        self.play(FadeIn(offers[0]), pass_balls(teams, balls, 0.87), run_time=0.87)
        self.at("basketball results")
        self.play(FadeIn(offers[1]), pass_balls(teams, balls, 1.06, (2, 2)), run_time=1.06)
        self.at("and control group")
        self.play(FadeIn(offers[2]), run_time=0.72)
        self.finish()


class S11End(EndCard):
    LINE = "Fair tests reveal what focus hides and whether interruptions hurt performance."
