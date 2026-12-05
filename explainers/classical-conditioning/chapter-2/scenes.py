"""Tuning, Biological Limits and Fading.

Dark-slate chapter palette: TEXT for neutral cues, BLUE for learned cues,
GOLD for learned saliva, amber for food and illness, GREY for ignored cues,
RED for the proposed brake, and GREEN for the flavor link.
"""

import importlib.util
from pathlib import Path

from bp_parts import *
from bp_style import EndCard

# Both chapters use the same dog, link ring, cue track, and gauge artwork.
_chapter_one_spec = importlib.util.spec_from_file_location(
    "classical_conditioning_chapter_one", Path(__file__).resolve().parents[1] / "scenes.py"
)
chapter_one = importlib.util.module_from_spec(_chapter_one_spec)
_chapter_one_spec.loader.exec_module(chapter_one)

AMBER = chapter_one.AUTOMATIC
SIMILAR = "#9EDAEA"
SLATE = chapter_one.PROFILE
ACTIVE_CUE = "#36667D"
INACTIVE_CUE = "#222B37"
REST_FILL = "#344659"
RECOVERED_FILL = "#4A402A"
PREDICT_FILL = "#445B74"
PANEL = chapter_one.SLATE
PALE = "#BECDD9"
TRIAL_Y = -3.28
RING_AT = np.array(chapter_one.RING)
CUE_X = -4.57
PREDICT = "0, 3, or more?"


def xy(x, y):
    return np.array([x, y, 0.0])


def silhouette(start, segments, color=SLATE, outline=GREY, width=3):
    outline_path = VMobject(fill_color=color, fill_opacity=1, stroke_color=outline, stroke_width=width)
    outline_path.start_new_path(xy(*start))
    for p1, p2, end in segments:
        outline_path.add_cubic_bezier_curve_to(xy(*p1), xy(*p2), xy(*end))
    outline_path.close_path()
    return outline_path


def dog_profile():
    return chapter_one.dog()[:-1]


def panel(w, h, at, border=GREY, fill=PANEL):
    return RoundedRectangle(width=w, height=h, corner_radius=0.16, stroke_color=border,
                            stroke_width=2.5, fill_color=fill, fill_opacity=1).move_to(at)


def wave(color=BLUE, similar=False):
    radius = (0.29, 0.54, 0.83) if similar else (0.30, 0.58, 0.91)
    arcs = [Arc(radius=r, start_angle=-0.76, angle=1.52, color=color, stroke_width=6) for r in radius]
    return VGroup(Dot(radius=0.10, color=color), *arcs).center()


def drop(color=GOLD, height=0.45):
    return silhouette(
        (0, 1),
        [((0.17, 0.68), (0.50, 0.29), (0.50, 0)),
         ((0.50, -0.62), (-0.50, -0.62), (-0.50, 0)),
         ((-0.50, 0.29), (-0.17, 0.68), (0, 1))],
        color=color, outline=color, width=0,
    ).set_height(height)


def bowl(color=AMBER):
    dish = silhouette(
        (-1.0, 0.05),
        [((-0.89, -0.39), (-0.63, -0.67), (0, -0.67)),
         ((0.63, -0.67), (0.89, -0.39), (1.0, 0.05)),
         ((0.65, 0.15), (-0.65, 0.15), (-1.0, 0.05))],
        color=color, outline=color,
    )
    rim = Ellipse(width=2, height=0.48, stroke_color=color, stroke_width=4,
                  fill_color=PANEL, fill_opacity=1).move_to(UP * 0.07)
    return VGroup(dish, rim)


def kibble():
    dish = bowl()
    pellets = VGroup(*[Dot(xy(x, y), radius=r, color=AMBER)
                      for x, y, r in [(-0.48, 0.14, .15), (-0.13, 0.21, .19),
                                       (0.24, 0.16, .16), (0.51, 0.10, .12)]])
    return VGroup(dish, pellets).center()


def metronome(at, color=BLUE, height=1.75):
    icon = chapter_one.metronome(color, angle=0).scale_to_fit_height(height).move_to(at)
    return icon, icon.arm, icon.arm[-1]


def tick(metro):
    _, arm, pivot = metro
    p = pivot.get_center()
    return Succession(
        Rotate(arm, angle=-0.37, about_point=p, run_time=0.23),
        Rotate(arm, angle=0.74, about_point=p, run_time=0.42),
        Rotate(arm, angle=-0.37, about_point=p, run_time=0.23),
    )


def cue_tile(name, color, y, icon=None):
    tile = panel(2.80, 1.68, xy(CUE_X, y), color, INACTIVE_CUE if color == GREY else PANEL)
    symbol = (wave(color, name == "Cupboard click").scale(.78) if icon is None else icon)
    symbol.move_to(xy(CUE_X, y + 0.28))
    label = T(name, 28, color).move_to(xy(CUE_X, y - 0.53))
    return VGroup(tile, symbol, label)


def dog_world(level=0, link=True):
    """Keep landmarks at the positions established in the first chapter."""
    dog = chapter_one.dog()
    ring = dog[-1]
    bridge = chapter_one.bridge()
    bridge.set_stroke(opacity=float(link))
    frame = chapter_one.gauge()
    tracker = ValueTracker(level)
    fill = always_redraw(lambda: chapter_one.level(tracker.get_value()))
    label = place_label(T("Saliva", 28, GOLD), frame, dirs=(DOWN,), buff=.15)
    gauge = VGroup(frame, fill, label)
    return VGroup(chapter_one.cue_panel(), dog, bridge, gauge), ring, bridge, gauge, tracker


def signal(cue, ring, color=BLUE, duration=0.94):
    """A cue reaches the schematic link; it does not enter an inactive gauge."""
    start = cue.get_right() + RIGHT * .08
    end = ring.get_left()
    path = CubicBezier(start, start + RIGHT * 1.55, end + LEFT * 1.1, end)
    packet = Dot(start, radius=.14, color=color).set_z_index(2)
    return Succession(FadeIn(packet, run_time=.12),
                      MoveAlongPath(packet, path, run_time=duration, rate_func=linear),
                      FadeOut(packet, run_time=.20))


def salivate():
    mouth = np.array(chapter_one.MOUTH)
    glass = np.array(chapter_one.GLASS)
    path = Line(mouth, glass + UP * .92)
    droplet = drop(height=.33).move_to(mouth).set_z_index(2)
    return Succession(FadeIn(droplet, run_time=.15),
                      MoveAlongPath(droplet, path, rate_func=linear, run_time=.8),
                      FadeOut(droplet, run_time=.20))


def trial_ribbon(colors, foods):
    """A schematic sequence of cue marks and predicted food outcomes."""
    rail = chapter_one.trial_ribbon()
    marks = VGroup()
    for i, (color, food) in enumerate(zip(colors, foods)):
        x = -4.12 + i * 1.63
        cue = RoundedRectangle(width=.48, height=.31, corner_radius=.07, stroke_width=0,
                               fill_color=color, fill_opacity=1).move_to(xy(x, TRIAL_Y))
        after = Dot(xy(x + .55, TRIAL_Y), radius=.12, color=AMBER, fill_opacity=1) if food else Line(
            xy(x + .43, TRIAL_Y), xy(x + .67, TRIAL_Y), color=GREY, stroke_width=4)
        marks.add(VGroup(cue, after))
    return rail, marks


class S00LinkAndHook(SpokenScene, TitleCard):
    LESSON = "Classical Conditioning"
    TITLE = "Tuning, Biological Limits and Fading"

    def construct(self):
        world, ring, link, _, level = dog_world(link=False)
        pantry = cue_tile("Pantry click", TEXT, 1.34)
        learned = cue_tile("Pantry click", BLUE, 1.34)
        cupboard = cue_tile("Cupboard click", SIMILAR, -.69)
        trigger = kibble().scale(.82).move_to(xy(4.84, .95))
        clock = metronome(xy(4.84, .70), GREY, height=1.60)
        rail, trials = trial_ribbon([BLUE, SIMILAR, BLUE], [True, False, False])
        q = question_card("How do learned cues change?", y=3.32, size=36, color=TEXT)
        similarity = T("?", 42, SIMILAR).move_to(xy(-2.39, -.80))
        self.add(world, q, scope_tag(size=28, color=TEXT), rail)
        self.at("neutral cue")
        self.play(FadeIn(pantry), run_time=.72)
        self.at("automatic trigger")
        self.play(GrowFromCenter(trigger), FadeIn(trials[0]), run_time=1.0)
        self.at("brains respond early")
        self.play(Transform(pantry, learned), ring.animate.set_stroke(BLUE),
                  link.animate.set_stroke(opacity=1), FadeOut(trigger), run_time=.62)
        self.play(LaggedStart(signal(pantry, ring), salivate(), lag_ratio=.6),
                  level.animate.set_value(.77), run_time=1.65)
        self.at("dog also drool")
        self.play(FadeIn(cupboard), FadeIn(trials[1]), FadeIn(similarity), run_time=.62)
        self.play(signal(cupboard, ring, SIMILAR), level.animate.set_value(.91), run_time=1.7)
        self.at("stops bringing food")
        self.play(FadeIn(clock[0]), FadeIn(trials[2]), FadeOut(similarity), run_time=.65)
        self.play(tick(clock), level.animate.set_value(.58), run_time=1.27)
        self.at("learned link vanish")
        self.play(ring.animate.set_stroke(BLUE, width=7), run_time=.61)
        self.finish()


class S01Title(TitleCard):
    LESSON = S00LinkAndHook.LESSON
    TITLE = S00LinkAndHook.TITLE

    def construct(self):
        world, ring, _, gauge, _ = dog_world(.58)
        gauge[1].clear_updaters()
        cues = VGroup(cue_tile("Pantry click", BLUE, 1.34), cue_tile("Cupboard click", SIMILAR, -.69))
        for cue in cues:
            cue.remove(cue[2])
        gauge.remove(gauge[2])
        rail, marks = trial_ribbon([BLUE, SIMILAR, BLUE], [True, False, False])
        title = T(self.TITLE, 51, font=TITLE_FONT)
        fit(title, max_w=11.5)
        lesson = T(self.LESSON.upper(), 28, PALE)
        rule = Line(LEFT * 1.3, RIGHT * 1.3, color=GOLD, stroke_width=4)
        words = VGroup(lesson, title, rule).arrange(DOWN, buff=.26)
        dimmed = VGroup(world, cues, rail, marks).set_opacity(.16)
        self.add(dimmed, words)
        self.play(signal(cues[0], ring, duration=1.25), run_time=self.narration_s)


class S02Generalization(SpokenScene):
    def construct(self):
        world, ring, link, _, level = dog_world(.18)
        pantry = cue_tile("Pantry click", BLUE, 1.34)
        cupboard = cue_tile("Cupboard click", SIMILAR, -.69)
        food = kibble().scale(.87).move_to(xy(4.89, 1.02))
        rail, trials = trial_ribbon([BLUE, SIMILAR], [True, False])
        term = caption("Stimulus generalization", 38, BLUE, y=3.26)
        self.add(world, rail, scope_tag(size=28, color=TEXT))
        self.at("dog links")
        self.play(FadeIn(pantry), run_time=.62)
        self.at("to kibble")
        self.play(GrowFromCenter(food), FadeIn(trials[0]), run_time=.72)
        self.at("similar cupboard click")
        self.play(FadeOut(food), FadeIn(cupboard), signal(pantry, ring), level.animate.set_value(.72), run_time=1.23)
        self.at("trigger drooling too")
        self.play(LaggedStart(signal(cupboard, ring, SIMILAR), salivate(), lag_ratio=.64),
                  FadeIn(trials[1]), level.animate.set_value(.91), run_time=1.7)
        self.at("that spillover")
        self.play(FadeIn(term), run_time=.8)
        self.at("similar cues draw")
        rings = VGroup(*[Circle(radius=r, stroke_color=c, stroke_width=5, fill_color=ACTIVE_CUE,
                                fill_opacity=1).move_to(xy(x, y))
                         for x, y, r, c in [(5.11, 1.55, .66, BLUE), (4.60, .30, .49, SIMILAR),
                                            (5.88, .39, .53, SIMILAR)]])
        self.play(GrowFromCenter(rings[0]), level.animate.set_value(.39), run_time=1.35)
        self.at("learned response")
        self.play(signal(cupboard, ring, SIMILAR), level.animate.set_value(.85), run_time=1.65)
        self.at("helps us recognize")
        self.play(LaggedStart(GrowFromCenter(rings[1]), GrowFromCenter(rings[2]), lag_ratio=.7), run_time=2.60)
        self.at("sound different")
        self.play(FadeOut(rings), run_time=.8)
        self.finish()


class S03Discrimination(SpokenScene):
    def construct(self):
        world, ring, _, _, level = dog_world(.85)
        pantry = cue_tile("Pantry click", BLUE, 1.34)
        cupboard = cue_tile("Cupboard click", SIMILAR, -.69)
        ignored = cue_tile("Ignored cue", GREY, -.69)
        food = kibble().scale(.87).move_to(xy(4.89, 1.02))
        rail, trials = trial_ribbon([SIMILAR, SIMILAR, GREY, BLUE, GREY], [False, False, False, True, False])
        term = caption("Stimulus discrimination", 38, BLUE, y=3.26)
        self.add(world, pantry, cupboard, rail, scope_tag(size=28, color=TEXT))
        self.at("over time")
        self.play(FadeIn(trials[0]), level.animate.set_value(.45), run_time=1.25)
        self.at("cupboard click never")
        self.play(FadeIn(trials[1]), level.animate.set_value(.22), run_time=1.55)
        self.at("drooling stops")
        self.play(FadeIn(trials[2]), level.animate.set_value(0),
                  cupboard[0].animate.set_stroke(GREY), cupboard[1].animate.set_color(GREY), run_time=1.20)
        self.at("that sharpening")
        self.play(FadeIn(term), cupboard[0].animate.set_fill(INACTIVE_CUE, 1), run_time=1.25)
        self.at("discrimination simply means")
        self.play(swap(cupboard[2], ignored[2], run_time=1.05),
                  pantry[0].animate.set_stroke(BLUE, width=6).set_fill(ACTIVE_CUE, 1),
                  cupboard[0].animate.set_stroke(GREY, width=2.5), run_time=1.42)
        self.at("brain reacts")
        self.play(FadeIn(trials[3][0]), signal(pantry, ring),
                  level.animate.set_value(.84), run_time=2.2)
        self.at("predicts food")
        self.play(GrowFromCenter(food), FadeIn(trials[3][1]), run_time=.7)
        self.at("ignoring similar cues")
        self.play(FadeOut(food), FadeIn(trials[4]), level.animate.set_value(0), run_time=1.65)
        self.finish()


def chowder():
    cup = bowl(GREEN).scale(1.32)
    steam = VGroup(*[Arc(radius=.37 + i * .31, start_angle=.56, angle=2.02,
                         stroke_color=GREEN, stroke_width=5).shift(UP * .29) for i in range(3)])
    return VGroup(cup, steam).center()


def nausea():
    stomach = silhouette(
        (-.43, 1.08),
        [((-.38, .74), (-.47, .41), (-.36, .22)),
         ((-.18, -.07), (.12, .59), (.64, .45)),
         ((1.17, .31), (1.06, -.40), (.58, -.69)),
         ((.02, -1.04), (-.48, -.70), (-.74, -.91)),
         ((-.87, -.96), (-.96, -.72), (-.91, -.59)),
         ((-.82, -.33), (-.52, -.38), (-.43, -.34)),
         ((-.78, -.11), (-.81, .61), (-.75, 1.08)),
         ((-.66, 1.11), (-.52, 1.11), (-.43, 1.08))],
        color="#78583E", outline=AMBER, width=4.0,
    )
    ache = VMobject(stroke_color=AMBER, stroke_width=5)
    ache.set_points_as_corners([xy(-.25, -.31), xy(.13, -.09), xy(.12, -.36), xy(.58, -.12)])
    return VGroup(stomach, ache).center()


def plate():
    return VGroup(Ellipse(width=1.30, height=.65, color=GREY, fill_color=PANEL, fill_opacity=1, stroke_width=3),
                  Ellipse(width=.92, height=.37, color=GREY, stroke_width=2.5))


def song():
    note = VGroup(Ellipse(width=.40, height=.27, color=GREY, fill_opacity=1).rotate(.2),
                  Line(xy(.16, 0), xy(.16, .64), color=GREY, stroke_width=5),
                  Line(xy(.16, .64), xy(.46, .50), color=GREY, stroke_width=5))
    return note.center()


def flavor_world():
    """The same delay and flavor-to-nausea path across the two flavor scenes."""
    left = panel(3.80, 3.90, xy(-4.16, .49), GREEN)
    right = panel(3.80, 3.90, xy(4.16, .49), AMBER)
    soup = chowder().scale(1.10).move_to(xy(-4.16, .79))
    sick = nausea().scale(1.12).move_to(xy(4.16, .83))
    smell = T("Chowder smell", 30, GREEN).move_to(xy(-4.16, -.85))
    illness = T("Stomach flu", 30, AMBER).move_to(xy(4.16, -.85))
    learned = T("Nausea", 30, AMBER).move_to(xy(4.16, -.85))
    bar = Arrow(xy(-3.98, -1.61), xy(3.98, -1.61), buff=0, color=GREY, stroke_width=5,
                max_tip_length_to_length_ratio=.035)
    hours = T("Hours later", 30, TEXT).move_to(xy(0, -2.03))
    arc = ArcBetweenPoints(xy(-2.14, .82), xy(2.13, .82), angle=-1.15, color=GREEN, stroke_width=16)
    return left, right, soup, sick, smell, illness, learned, bar, hours, arc


class S04BiologicalLimits(SpokenScene):
    def construct(self):
        world, _, _, _, _ = dog_world(0)
        pantry = cue_tile("Pantry click", BLUE, 1.34)
        ignored = cue_tile("Ignored cue", GREY, -.69)
        left, right, soup, sick, smell, illness, learned, bar, hours, arc = flavor_world()
        p = plate().move_to(xy(-3.45, -2.74))
        s = song().move_to(xy(-1.55, -2.74))
        plate_label = T("Plate", 28, GREY).move_to(xy(-3.45, -3.38))
        song_label = T("Song", 28, GREY).move_to(xy(-1.55, -3.38))
        schem = scope_tag(size=28, color=TEXT)
        self.add(world, pantry, ignored, schem)
        self.at("experience tunes cues")
        self.play(pantry[0].animate.set_stroke(BLUE, width=6), run_time=1.15)
        self.at("biology sets limits")
        self.play(FadeOut(ignored), FadeOut(pantry), run_time=.32)
        self.play(FadeOut(world), FadeIn(left), GrowFromCenter(soup), run_time=1.65)
        self.at("conditioning is")
        self.play(LaggedStart(GrowFromCenter(p), GrowFromCenter(s), lag_ratio=.50), run_time=1.65)
        self.at("where any cue")
        self.play(left.animate.set_fill("#355040", 1),
                  soup.animate.scale(1.12), run_time=1.70)
        self.play(FadeIn(smell), run_time=.65)
        self.at("stomach flu hits")
        self.play(FadeIn(right), GrowFromCenter(sick), run_time=.95)
        self.at("hours after")
        self.play(GrowArrow(bar), FadeIn(hours), FadeIn(illness), run_time=1.55)
        self.at("its smell")
        self.play(Create(arc), left.animate.set_fill("#355040", 1), run_time=1.14)
        self.at("nausea for months")
        self.play(swap(illness, learned, run_time=1.01), right.animate.set_fill("#4D382B", 1))
        self.at("flavor can warn")
        packet = Dot(arc.get_start(), radius=.28, color=GREEN)
        self.play(MoveAlongPath(packet, arc, rate_func=linear), run_time=1.35)
        self.play(FadeOut(packet), sick[0].animate.set_fill(AMBER, 1), run_time=.83)
        self.at("plates and songs")
        self.play(FadeIn(plate_label), FadeIn(song_label), run_time=.65)
        self.at("rarely become nausea cues")
        self.play(FadeOut(VGroup(p, s, plate_label, song_label)),
                  sick[0].animate.set_fill("#78583E", 1),
                  soup.animate.scale(1 / 1.12), run_time=1.35)
        self.finish()


def treatment_icon():
    cross = VGroup(Rectangle(width=.28, height=.91, stroke_width=0, color=AMBER, fill_opacity=1),
                   Rectangle(width=.91, height=.28, stroke_width=0, color=AMBER, fill_opacity=1))
    return VGroup(Circle(radius=.83, stroke_color=AMBER, stroke_width=4, fill_color=PANEL, fill_opacity=1), cross)


def snack():
    wrapper = Polygon(xy(-.81, -.53), xy(-1.08, .51), xy(1.08, .51), xy(.81, -.53),
                      color=GREEN, fill_color="#405B46", fill_opacity=1, stroke_width=4)
    strip = Line(xy(-.95, .25), xy(.95, .25), color=GREEN, stroke_width=3)
    morsel = Dot(xy(0, -.12), radius=.21, color=GREEN)
    return VGroup(wrapper, strip, morsel)


class S05TasteAversion(SpokenScene):
    def construct(self):
        left, right, soup, sick, smell, _, learned, bar, hours, arc = flavor_world()
        term = caption("Conditioned taste aversion", 38, GREEN, y=3.26)
        scope = scope_tag(size=28, color=TEXT)
        background = VGroup(left, right, soup, sick, smell, learned, bar, hours, arc, scope)
        left.set_fill("#355040", 1)
        right.set_fill("#4D382B", 1)
        self.add(background)
        self.at("learned flavor dislike")
        self.play(arc.animate.set_stroke(GREEN, width=23),
                  left.animate.set_fill("#3D604B", 1), right.animate.set_fill("#654732", 1), run_time=1.45)
        self.at("conditioned taste aversion")
        self.play(FadeIn(term), run_time=.83)
        check = boxed_label("Can take one pairing", GREEN, size=31).move_to(xy(0, -2.94))
        self.at("after one pairing")
        self.play(FadeIn(check, shift=UP * .10), run_time=.76)
        self.at("hours of delay")
        highlighted_delay = bar.copy().set_stroke(GREEN, width=6)
        self.play(Transform(bar, highlighted_delay), run_time=1.20)
        self.at("avoid harmful food")
        self.play(soup.animate.scale(.92).shift(LEFT * .12),
                  left.animate.set_stroke(GREEN, width=5), run_time=1.55)
        self.at("clinicians even study")
        self.play(FadeOut(background), FadeOut(check), FadeOut(term), run_time=.65)
        centers = [-4.34, 0, 4.34]
        cards = [panel(3.70, 4.25, xy(x, .30), c) for x, c in zip(centers, (GREEN, AMBER, GREY))]
        icons = (snack(), treatment_icon(), bowl(GREY))
        labels = (T("Unusual snack", 30, GREEN), T("Treatment", 30, AMBER), T("Everyday foods", 30, TEXT))
        for x, icon, label in zip(centers, icons, labels):
            icon.move_to(xy(x, .67))
            label.move_to(xy(x, -.84))
        self.at("unusual snacks")
        self.play(FadeIn(cards[0]), GrowFromCenter(icons[0]), run_time=.82)
        self.play(FadeIn(labels[0]), run_time=.40)
        self.at("nausea inducing treatments")
        self.play(FadeIn(cards[1]), GrowFromCenter(icons[1]), run_time=.85)
        self.play(FadeIn(labels[1]), run_time=.4)
        self.at("protect everyday foods")
        self.play(FadeIn(cards[2]), GrowFromCenter(icons[2]), run_time=.72)
        self.play(FadeIn(labels[2]), run_time=.38)
        question = question_card("Can this protect them?", size=32, y=-2.72)
        self.play(FadeIn(question), run_time=.55)
        self.finish()


def metronome_cue():
    metro = metronome(xy(CUE_X, .90), height=2.18)
    tile = panel(2.80, 3.36, xy(CUE_X, .48), BLUE)
    label = T("Metronome", 28, BLUE).move_to(xy(CUE_X, -.87))
    return VGroup(tile, metro[0], label), metro


class S06ExtinctionAndRule(SpokenScene):
    def construct(self):
        world, ring, _, _, level = dog_world(.95)
        cue, metro = metronome_cue()
        food = kibble().scale(.78).move_to(xy(4.96, 1.04))
        rail, trials = trial_ribbon([BLUE] * 5, [False] * 5)
        term = caption("Extinction", 41, GOLD, y=3.26)
        context = T("Cue without food", 25, TEXT).move_to(xy(CUE_X, -2.18))
        self.add(world, scope_tag(size=28, color=TEXT), rail)
        self.at("now ask")
        self.play(FadeIn(cue), run_time=.95)
        self.at("learned cue stops")
        self.play(GrowFromCenter(food), run_time=.63)
        self.at("predicting food")
        self.play(FadeOut(food), FadeIn(context), run_time=.78)
        self.at("repeating the cue alone")
        self.play(tick(metro), FadeIn(trials[0]), level.animate.set_value(.72), run_time=1.17)
        self.at("causes extinction")
        self.play(FadeIn(term), run_time=.65)
        self.at("weakening of a")
        self.play(tick(metro), FadeIn(trials[1]), level.animate.set_value(.50), run_time=1.75)
        self.at("extinction sounds like")
        self.play(tick(metro), FadeIn(trials[2]), cue[0].animate.set_fill(ACTIVE_CUE, 1),
                  signal(cue, ring, duration=1.3), level.animate.set_value(.30), run_time=1.86)
        self.at("response fades")
        self.play(tick(metro), FadeIn(trials[3]), cue[0].animate.set_fill(PANEL, 1),
                  level.animate.set_value(.17), run_time=1.65)
        self.at("shape learned reactions")
        self.play(tick(metro), FadeIn(trials[4]), cue[0].animate.set_fill(ACTIVE_CUE, 1),
                  run_time=1.30)
        self.at("which can fade")
        self.play(level.animate.set_value(.09), cue[0].animate.set_fill(PANEL, 1),
                  run_time=1.12)
        self.at("link survives")
        survival = T("Link survives", 32, BLUE).move_to(xy(4.49, 1.44))
        self.play(ring.animate.set_fill(ACTIVE_CUE, 1).set_stroke(BLUE, width=8),
                  FadeIn(survival), run_time=.9)
        self.finish()


LEFT_BAR_X, RIGHT_BAR_X = -4.91, 3.43
BAR_BOTTOM, BAR_HEIGHT = -1.73, 3.02
BEFORE_DROPS, AFTER_DROPS = 3, 6
BEFORE_WAIT, AFTER_WAIT = 13, 5


def measured_bar(x, value):
    """Both measured totals use the same zero baseline and drop-to-height scale."""
    h = max(.001, BAR_HEIGHT * value.get_value() / AFTER_DROPS)
    return Rectangle(width=1.13, height=h, stroke_width=0, color=GOLD,
                     fill_opacity=1).move_to(xy(x, BAR_BOTTOM + h / 2))


def bar_frame(x):
    return panel(1.43, BAR_HEIGHT + .18, xy(x, BAR_BOTTOM + BAR_HEIGHT / 2),
                 border=GREY, fill="#202A37")


def timer(x, value):
    center = xy(x, -.12)
    rim = Circle(radius=.72, stroke_color=GREY, stroke_width=3, fill_color=BG, fill_opacity=1).move_to(center)
    arc = always_redraw(lambda: AnnularSector(
        inner_radius=.46, outer_radius=.71, start_angle=PI / 2 - TAU * value.get_value() / BEFORE_WAIT,
        angle=TAU * value.get_value() / BEFORE_WAIT, arc_center=center,
        fill_color=BLUE, fill_opacity=1, stroke_width=0,
    ))
    read = counter("{:.0f} s", value, center, size=28, mono=False)
    label = T("First drop", 28, PALE).move_to(xy(x, -1.11))
    return VGroup(rim, arc, read, label)


def comparison(after=0):
    """Pavlov's measured trials. The post-rest bar is empty until the reveal."""
    panels = TwoPanel("Before rest", "After rest", top=2.60, bottom=-2.53,
                      gap=3.80, width=12.50, size=32, colors=(GREY, BLUE))
    panels.left_frame.set_fill(PANEL, 1)
    panels.right_frame.set_fill(PREDICT_FILL, 1)
    title = T("Measured (Pavlov, 1927)", 34).move_to(xy(0, 3.26))
    left_track = bar_frame(LEFT_BAR_X)
    right_track = bar_frame(RIGHT_BAR_X)
    right_value = ValueTracker(after)
    left_fill = measured_bar(LEFT_BAR_X, ValueTracker(BEFORE_DROPS))
    right_fill = always_redraw(lambda: measured_bar(RIGHT_BAR_X, right_value))
    left_drops = T("3 drops", 29, GOLD).move_to(xy(LEFT_BAR_X, 1.72))
    right_drops = T("6 drops", 29, GOLD).move_to(xy(RIGHT_BAR_X, 1.72))
    window_left = T("30 s of ticking", 28, PALE).move_to(xy(-4.08, -2.17))
    window_right = T("30 s of ticking", 28, PALE).move_to(xy(4.08, -2.17))
    before_wait = timer(-3.20, ValueTracker(BEFORE_WAIT))
    rest_card = panel(3.45, 2.25, xy(0, .27), border=GREY, fill=INACTIVE_CUE)
    rest = DashedLine(xy(-1.44, .31), xy(1.44, .31), color=GREY, stroke_width=5, dash_length=.15)
    rest_text = T("23 min quiet rest", 29, TEXT).move_to(xy(0, .90))
    no_cues = T("No food, no cue", 28, PALE).move_to(xy(0, -.32))
    gap = VGroup(rest_card, rest, rest_text, no_cues)
    metro = metronome(xy(5.02, -.39), height=1.50)
    prompt = question_card(PREDICT, size=46, y=-3.17)
    left = VGroup(panels.left_frame, panels.left_head, left_track, window_left)
    right = VGroup(panels.right_frame, panels.right_head, right_track, window_right)
    return (title, left, right, left_fill, right_fill, left_drops, right_drops, before_wait,
            gap, metro, prompt, right_value)


class S07Predict(SpokenScene):
    def construct(self):
        (title, left, right, left_fill, _, left_drops, _, before_wait,
         gap, metro, prompt, _) = comparison()
        world, _, _, _, _ = dog_world(.09)
        cue, old_metro = metronome_cue()
        rail, trials = trial_ribbon([BLUE] * 5, [False] * 5)
        dog = VGroup(world, cue, rail, trials, scope_tag(size=28, color=TEXT))
        self.add(dog)
        self.at("tested this live")
        self.play(cue[0].animate.set_fill(ACTIVE_CUE, 1), run_time=.84)
        self.at("metronome trained dog")
        self.play(tick(old_metro), run_time=1.21)
        self.at("repeated 30 second trials", lead=.75)
        self.play(FadeOut(dog), run_time=.55)
        self.play(FadeIn(title), FadeIn(left[0]), FadeIn(left[1]), FadeIn(left[2]), run_time=1.40)
        self.play(FadeIn(left[3]), run_time=.64)
        self.at("lowered saliva")
        self.play(GrowFromEdge(left_fill, DOWN), run_time=1.20)
        self.at("three drops")
        self.play(FadeIn(left_drops), run_time=.57)
        self.at("starting after 13")
        self.play(FadeIn(before_wait), run_time=1.4)
        rest_card, rest_line, rest_time, no_cues = gap
        self.at("then pavlov lectured")
        rest_card.set_fill(REST_FILL, 1)
        self.play(FadeIn(rest_card), Create(rest_line), run_time=1.25)
        self.at("23 quiet minutes")
        self.play(FadeIn(rest_time), run_time=.70)
        self.at("no food or metronome")
        self.play(FadeIn(no_cues), rest_card.animate.set_fill(INACTIVE_CUE, 1), run_time=1.0)
        self.at("after 30 seconds")
        right[0].set_fill(PANEL, 1)
        self.play(FadeIn(right), FadeIn(metro[0]), run_time=.84)
        self.play(tick(metro), run_time=.92)
        self.at("zero three or more")
        self.play(Write(prompt), run_time=1.18)
        self.at("or more", lead=-.56)
        self.play(right[0].animate.set_fill(PREDICT_FILL, 1), run_time=.68, rate_func=linear)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = ManimColor(BG)
        self.camera.init_background()
        (title, left, right, left_fill, _, left_drops, _, before_wait,
         gap, metro, prompt, _) = comparison()
        self.add(title, left, right, left_fill, left_drops, before_wait, gap, metro[0], prompt)
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


def equation(parts):
    return VGroup(*[T(part, 46, GOLD) for part in parts]).arrange(RIGHT, buff=.13).move_to(xy(0, .57))


class S09RevealMath(SpokenScene):
    def construct(self):
        (title, left, right, left_fill, right_fill, left_drops, right_drops, before_wait,
         gap, metro, _, value) = comparison()
        more = question_card("More", size=46, y=-3.17)
        self.add(title, left, right, left_fill, left_drops, before_wait, gap, metro[0])
        self.at("more")
        right[0].set_fill(RECOVERED_FILL, 1)
        self.add(more)
        self.at("saliva jumped")
        self.add(right_fill)
        self.play(value.animate.set_value(AFTER_DROPS), run_time=1.75)
        self.at("to 6 drops")
        self.play(FadeIn(right_drops), run_time=.65)
        ratio = equation(["6", "÷ 3", "= 2×"])
        self.at("6 divided by")
        self.remove(gap)
        self.play(FadeIn(ratio[0]), FadeOut(more), run_time=.47)
        self.at("3 is")
        self.play(FadeIn(ratio[1]), run_time=.34)
        self.at("2 so output")
        self.play(FadeIn(ratio[2]), run_time=.43)
        self.at("output doubled")
        twice = T("as many drops", 30, PALE).move_to(xy(0, -.21))
        self.play(FadeIn(twice), left[0].animate.set_fill("#423A2D", 1),
                  right[0].animate.set_fill("#65532F", 1), run_time=1.17)
        self.at("the first drop arrived")
        self.play(FadeOut(ratio), FadeOut(twice), FadeOut(metro[0]),
                  left[0].animate.set_fill(PANEL, 1), run_time=.55)
        delay = ValueTracker(BEFORE_WAIT)
        after_wait = timer(5.13, delay)
        self.play(FadeIn(after_wait), run_time=.49)
        self.at("in 5 seconds")
        self.play(delay.animate.set_value(AFTER_WAIT), right[0].animate.set_fill(ACTIVE_CUE, 1),
                  run_time=.92)
        self.at("instead of 13")
        self.play(left[0].animate.set_fill(REST_FILL, 1), run_time=.91)
        delta = equation(["13", "− 5", "= 8 s"])
        self.at("13 minus")
        self.play(FadeIn(delta[0]), run_time=.52)
        self.at("5 is 8")
        self.play(FadeIn(delta[1]), run_time=.50)
        self.at("8 seconds sooner")
        self.play(FadeIn(delta[2]), run_time=.58)
        sooner = T("sooner", 32, PALE).move_to(xy(0, -.21))
        self.play(FadeIn(sooner), right[0].animate.set_fill("#285467", 1), run_time=.77)
        self.at("that return after rest")
        self.play(FadeOut(delta), FadeOut(sooner), left[0].animate.set_fill(PANEL, 1), run_time=.75)
        self.play(FadeIn(gap), run_time=.56)
        self.at("spontaneous recovery")
        term = question_card("Spontaneous recovery", size=36, y=-3.17)
        self.play(FadeIn(term), right[0].animate.set_stroke(GOLD, width=6).set_fill(RECOVERED_FILL, 1),
                  run_time=1.3)
        self.finish()


def rat_profile():
    haunch = Ellipse(width=1.62, height=1.24, color=GREY, fill_color=SLATE, fill_opacity=1)
    head = Polygon(xy(-.39, .45), xy(-1.34, -.04), xy(-.68, -.37), xy(-.25, -.25),
                   color=GREY, stroke_width=3, fill_color=SLATE, fill_opacity=1)
    ear = Circle(radius=.22, color=GREY, stroke_width=3, fill_color=SLATE, fill_opacity=1).move_to(xy(-.58, .42))
    eye = Dot(xy(-.85, .09), radius=.067, color=TEXT)
    tail = CubicBezier(xy(.66, -.23), xy(1.26, -.74), xy(1.42, .00), xy(1.88, -.03), color=GREY, stroke_width=5)
    return VGroup(tail, head, haunch, ear, eye).center()


def pigeon_profile():
    body = Ellipse(width=1.60, height=1.13, color=GREY, fill_color=SLATE, fill_opacity=1).rotate(-.46)
    head = Circle(radius=.40, color=GREY, fill_color=SLATE, fill_opacity=1).move_to(xy(-.65, .61))
    bill = Polygon(xy(-1.00, .67), xy(-1.40, .49), xy(-.98, .45), stroke_width=0, fill_color=GREY, fill_opacity=1)
    eye = Dot(xy(-.79, .69), color=TEXT, radius=.065)
    tail = Polygon(xy(.41, -.21), xy(1.19, -.53), xy(1.05, -.77), xy(.20, -.49),
                   color=GREY, fill_color=SLATE, fill_opacity=1)
    feet = VGroup(*[Line(xy(x, -.48), xy(x - .16, -.78), color=GREY, stroke_width=4) for x in (-.21, .12)])
    return VGroup(tail, feet, body, bill, head, eye).center()


class S10InhibitionAndCaution(SpokenScene):
    def construct(self):
        (title, left, right, left_fill, right_fill, left_drops, right_drops, before_wait,
         gap, _, _, _) = comparison(AFTER_DROPS)
        right[0].set_stroke(GOLD, width=6).set_fill(RECOVERED_FILL, 1)
        recovered = question_card("Spontaneous recovery", size=36, y=-3.17)
        after_wait = timer(5.13, ValueTracker(AFTER_WAIT))
        chart = VGroup(title, left, right, left_fill, right_fill, left_drops,
                       right_drops, before_wait, gap, after_wait, recovered)
        world, ring, link, _, level = dog_world(.48)
        cue, metro = metronome_cue()
        rail, trials = trial_ribbon([BLUE] * 3, [False] * 3)
        model = caption("One proposed model", 38, TEXT, y=3.26)
        scope = scope_tag(size=28, color=TEXT)
        brake = RoundedRectangle(width=.25, height=.92, corner_radius=.07, stroke_width=0,
                                 fill_color=RED, fill_opacity=1).move_to(RING_AT)
        self.add(chart)
        self.at("no food during rest")
        self.play(gap[1].animate.set_stroke(BLUE, width=6), run_time=1.60)
        self.at("that rebound shows")
        self.play(right[0].animate.set_stroke(GOLD, width=7).set_fill("#635431", 1), run_time=1.1)
        self.at("extinction did")
        self.play(FadeOut(chart), run_time=.55)
        self.add(world, cue, scope)
        self.at("original link")
        self.play(signal(cue, ring), link.animate.set_stroke(GOLD, width=11), run_time=1.34)
        self.at("many models propose")
        self.play(FadeIn(model), FadeIn(rail), run_time=1.03)
        self.at("competing inhibitory association")
        self.play(FadeIn(brake, shift=DOWN * .50), FadeIn(trials[0]),
                  level.animate.set_value(0), run_time=1.50)
        self.at("stop message holding")
        self.play(tick(metro), signal(cue, ring), FadeIn(trials[1]), run_time=1.25)
        self.at("old response back")
        self.play(cue[0].animate.set_fill(INACTIVE_CUE, 1), run_time=.63)
        self.at("response back", lead=-.29)
        self.play(FadeIn(trials[2]), run_time=1.09)
        self.at("this was one dog")
        self.play(FadeOut(cue), FadeOut(model), FadeOut(brake), run_time=.37)
        self.play(FadeOut(scope), FadeOut(rail), FadeOut(trials), FadeOut(world[0]), run_time=.29)
        caution = T("One dog in this test", 36).move_to(xy(-3.97, 2.63))
        self.play(FadeIn(caution), run_time=.76)
        self.at("other individuals vary")
        small_dog = dog_profile().scale(.61).move_to(xy(-3.97, .24))
        self.play(Transform(world[1], small_dog), FadeOut(world[2]), FadeOut(world[3]), run_time=.72)
        self.at("other species show recovery")
        rat = rat_profile().scale(1.18).move_to(xy(.65, .21))
        pigeon = pigeon_profile().scale(1.18).move_to(xy(4.50, .21))
        species = T("Other species", 36).move_to(xy(2.60, 2.63))
        self.play(LaggedStart(FadeIn(rat), FadeIn(pigeon), lag_ratio=.5), run_time=1.28)
        self.play(FadeIn(species), run_time=.5)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        world, ring, link, _, level = dog_world(.10)
        pantry = cue_tile("Pantry click", BLUE, 1.34)
        cupboard = cue_tile("Cupboard click", SIMILAR, -.69)
        ignored = cue_tile("Ignored cue", GREY, -.69)
        soup = chowder().scale(.73).move_to(xy(5.71, 1.19))
        sick = nausea().scale(.55).move_to(xy(5.96, -.61))
        flavor_link = Arrow(xy(5.73, .27), xy(5.94, -.04), buff=0, color=GREEN,
                            stroke_width=5, max_tip_length_to_length_ratio=.31)
        metro = metronome(xy(CUE_X, -.68), height=1.33)
        metro_cue = cue_tile("Metronome", BLUE, -.69, metro[0])
        metro[0].move_to(metro_cue[0].get_center() + UP * .19)
        metro[0].scale_to_fit_height(.99)
        rail, trials = trial_ribbon([BLUE, SIMILAR, GREY, BLUE], [True, False, False, False])
        self.add(world, rail, scope_tag(size=28, color=TEXT))
        self.at("learned cues stay flexible")
        self.play(FadeIn(pantry), FadeIn(trials[0]), run_time=.8)
        self.play(signal(pantry, ring), level.animate.set_value(.55), run_time=1.64)
        self.at("generalization spreads")
        self.play(FadeIn(cupboard), run_time=.7)
        self.play(signal(cupboard, ring, SIMILAR), FadeIn(trials[1]),
                  level.animate.set_value(.82), run_time=1.83)
        self.at("discrimination trims errors")
        self.play(FadeIn(trials[2]), cupboard[0].animate.set_stroke(GREY),
                  cupboard[1].animate.set_color(GREY), level.animate.set_value(.24), run_time=.72)
        self.play(swap(cupboard[2], ignored[2], run_time=.5))
        self.at("biology speeds flavor")
        self.play(GrowFromCenter(soup), run_time=.64)
        self.play(GrowArrow(flavor_link), GrowFromCenter(sick), run_time=1.38)
        self.at("when food stops")
        self.play(FadeOut(VGroup(soup, sick, flavor_link, cupboard[0], cupboard[1], ignored[2])), run_time=.57)
        self.play(FadeIn(metro_cue), run_time=.64)
        self.at("fading quiets")
        self.play(tick(metro), FadeIn(trials[3]), level.animate.set_value(.018), run_time=1.35)
        self.at("without completely")
        self.play(signal(metro_cue, ring), ring.animate.set_fill(ACTIVE_CUE, 1),
                  link.animate.set_stroke(GOLD, width=11), run_time=2.55)
        self.finish()


class S12End(EndCard):
    LINE = "Biology and experience shape reactions that can fade without erasing learning."
