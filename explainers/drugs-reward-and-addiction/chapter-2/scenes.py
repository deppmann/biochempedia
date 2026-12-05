"""Word-timed schematic animation for Drug Tolerance and Recovery."""

from bp_parts import *
from bp_style import EndCard

# COLOR MAP
# GREY: room, anatomy, membrane, receptors and reference marks
# WHITE: unchanged dose and drug arrival
# BLUE: drug effect, receptor activation and impulse-control pathway
# CORAL: opposing response and rebound
# GOLD: dopamine and the reward pathway
# VIOLET: environmental cues and learned rewards
CORAL = RED
VIOLET = "#A888E0"
WHITE_TILE = "#F7F6F2"
ANATOMY_FILL = "#343D4D"
STRONG_EFFECT_FILL = "#2D7595"
NEUTRAL_EFFECT_FILL = "#31576C"
WEAK_EFFECT_FILL = "#304552"
REBOUND_FILL = "#873C48"
VTA = np.array([-.35, -.83, 0])
ACCUMBENS = np.array([2.87, .32, 0])
DOSE_OUTSIDE = (-5.03, -2.30, 0)
DOSE_INSIDE = (-2.47, -2.30, 0)
MORPHINE_DOSE = (-2.88, -2.30, 0)
BRAIN_X = 0.52
QUESTION = "Which case fits faster clearance?"
CASE_FILL = "#1D2532"
CASE_FOCUS = "#344256"
BLUNTED_RESPONSE_LENGTH = .75


def ink_path(start, segments, color=GREY, fill=0, width=3.1):
    """Make an anatomical contour or a schematic route from Bézier control points."""
    shape = VMobject(stroke_color=color, stroke_width=width, fill_color=color, fill_opacity=fill)
    shape.start_new_path([*start, 0])
    for a, b, c in segments:
        shape.add_cubic_bezier_curve_to([*a, 0], [*b, 0], [*c, 0])
    if fill:
        shape.close_path()
    return shape


def point(x, y):
    return np.array([x, y, 0.0])


def contour(start, segments, color=GREY, width=3, fill=None):
    shape = ink_path(start, segments, color=color, fill=1 if fill else 0, width=width)
    if fill:
        shape.set_fill(fill, 1)
    return shape


def room():
    return RoundedRectangle(width=12.8, height=5.85, corner_radius=.30,
                            stroke_color=GREY, stroke_opacity=.45, stroke_width=2,
                            fill_color="#161C26", fill_opacity=1).set_z_index(-8)


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT)


def opening(color=VIOLET, opened=False):
    """Use the same doorway geometry and familiar colors as the reward film."""
    familiar = color == VIOLET
    frame = RoundedRectangle(width=1.57, height=3.49, corner_radius=.16,
                             stroke_color=color, stroke_width=4, fill_opacity=1,
                             fill_color="#211B34" if familiar else "#212A36").move_to(point(-5.20, -.45))
    bounds = [(-5.87, 1.17), (-5.36, .85) if opened else (-4.53, 1.17),
              (-5.36, -1.67) if opened else (-4.53, -2.08), (-5.87, -2.08)]
    leaf = Polygon(*[point(*xy) for xy in bounds], color=color, stroke_width=2.5, fill_opacity=1,
                   fill_color="#4D3A6C" if familiar else "#596578")
    handle = Dot(point(-5.48 if opened else -4.74, -.47), radius=.05, color=color)
    return VGroup(frame, leaf, handle).shift(UP * .53)


def access_label():
    return boxed_label("Access", VIOLET, size=30).move_to([-5.20, 2.35, 0])


def brain_outline():
    """The companion film's brain contour, preserved in the wide view."""
    shell = contour((-3.18, 0.28), [
        ((-3.58, 1.34), (-2.22, 2.51), (-0.81, 2.48)),
        ((0.27, 2.95), (1.77, 2.7), (2.75, 2.41)),
        ((4.23, 2.32), (5.48, 1.24), (5.43, 0.18)),
        ((5.53, -0.87), (4.48, -1.31), (3.42, -1.32)),
        ((2.5, -1.29), (2.0, -1.61), (1.13, -1.54)),
        ((0.72, -1.97), (0.79, -2.44), (0.24, -2.53)),
        ((-0.35, -2.69), (-0.79, -2.1), (-0.84, -1.59)),
        ((-2.12, -1.84), (-3.17, -1.35), (-3.18, 0.28)),
    ], fill=ANATOMY_FILL)
    folds = VGroup(
        contour((-2.7, 0.66), [((-2.43, 1.38), (-1.58, 1.14), (-1.09, 1.67)),
                               ((-0.61, 2.18), (0.19, 2.14), (0.76, 1.94))]),
        contour((1.42, 2.13), [((1.32, 1.51), (2.19, 1.52), (2.56, 1.8)),
                              ((3.2, 2.1), (4.18, 1.62), (4.44, 1.19))]),
        contour((4.67, 0.69), [((4.92, 0.29), (4.34, -0.26), (3.89, -0.35)),
                              ((3.29, -0.63), (2.84, -0.56), (2.43, -0.8))]),
        contour((-2.67, -0.33), [((-2.34, -0.88), (-1.54, -0.96), (-1.21, -0.52))]),
    ).set_stroke(GREY, width=2.6, opacity=0.58)
    return VGroup(shell, folds)


def rat_outline():
    shell = contour((-3.03, -1.8), [
        ((-3.42, -0.87), (-2.2, -0.15), (-1.8, 0.72)),
        ((-1.52, 1.55), (-0.5, 2.25), (0.74, 2.16)),
        ((0.39, 2.71), (0.88, 3.04), (1.32, 2.81)),
        ((1.7, 2.59), (1.87, 2.27), (1.82, 1.96)),
        ((2.74, 1.83), (3.55, 1.59), (4.21, 0.96)),
        ((4.78, 0.51), (5.66, 0.27), (5.56, -0.18)),
        ((5.48, -0.61), (4.45, -0.74), (3.97, -0.83)),
        ((2.59, -1.04), (2.25, -1.98), (1.03, -2.23)),
        ((-0.74, -2.63), (-2.54, -2.37), (-3.03, -1.8)),
    ], fill=ANATOMY_FILL)
    features = VGroup(
        contour((0.86, 2.33), [((0.68, 2.66), (1.16, 2.82), (1.49, 2.31))]),
        Dot(point(3.63, 0.94), radius=0.105, color=TEXT),
        Dot(point(5.33, -0.03), radius=0.105, color=GREY),
        contour((4.38, -0.06), [((4.7, 0.04), (5.04, 0.02), (5.48, 0.19))], width=2),
        contour((4.42, -0.14), [((4.8, -0.14), (5.03, -0.34), (5.61, -0.38))], width=2),
    )
    return VGroup(shell, features)


def reward_path(color=GOLD):
    return contour(VTA[:2], [((0.31, -0.97), (0.71, -0.57), (1.25, -0.19)),
                             ((1.76, 0.19), (2.19, 0.43), ACCUMBENS[:2])], color, width=8)


def focus_anatomy(shape, x=BRAIN_X):
    return shape.scale(.83, about_point=ORIGIN).stretch(.72, 0, about_point=ORIGIN).shift(RIGHT * (x - 1.08))


def brain(x=BRAIN_X, fill=ANATOMY_FILL):
    profile = focus_anatomy(brain_outline(), x)
    profile[0].set_fill(fill, 1)
    return profile


def rat():
    return focus_anatomy(rat_outline())


def reward_route(wide=False):
    route = reward_path()
    origin = Circle(radius=.22, color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=.38).move_to(VTA)
    target = origin.copy().move_to(ACCUMBENS)
    nodes = VGroup(origin, target)
    if not wide:
        focus_anatomy(VGroup(route, nodes))
    return route, nodes


def liver(x=-2.18, y=-.22, width=4.45):
    shape = ink_path((-2.04, .53), [
        ((-1.95, 1.37), (-.79, 1.40), (.20, 1.11)),
        ((.80, .93), (1.39, .94), (2.04, 1.13)),
        ((2.12, .57), (1.62, .18), (.89, -.06)),
        ((.35, -.17), (-.20, -.39), (-.81, -.77)),
        ((-1.56, -1.16), (-2.25, -.31), (-2.04, .53)),
    ], fill=.49)
    seam = ink_path((.20, 1.07), [((.30, .77), (.14, .31), (-.12, -.10))], width=2.2)
    return VGroup(shape, seam).scale_to_fit_width(width).move_to([x, y, 0])


def dose(label="Same dose", at=DOSE_OUTSIDE):
    return boxed_label(label, WHITE_TILE, size=31, min_size=28, pad=.21, fill_opacity=.15).move_to(at)


def drug_marker(x, y):
    return RoundedRectangle(width=.32, height=.19, corner_radius=.08, stroke_width=0,
                            fill_color=WHITE_TILE, fill_opacity=1).move_to([x, y, 0])


def arrow(x0, x1, y, color, height=.43):
    direction = 1 if x1 > x0 else -1
    head = x1 - direction * min(.38, abs(x1 - x0) * .53)
    return Polygon(
        [x0, y - height * .29, 0], [head, y - height * .29, 0],
        [head, y - height / 2, 0], [x1, y, 0],
        [head, y + height / 2, 0], [head, y + height * .29, 0],
        [x0, y + height * .29, 0], stroke_width=0, fill_color=color, fill_opacity=1,
    )


def effect(length=1.35, y=.20):
    return arrow(3.02, 3.02 + length, y, BLUE, .85)


def opposing(length=1.29, y=-.73):
    return arrow(5.93, 5.93 - length, y, CORAL, .78)


def pain_relief_label():
    return place_label(T("Pain relief", 30, BLUE), effect(1.19), dirs=(UP,), buff=.26)


def junction(scale=1, x=0, y=0, receptors=(-2.00, -.75, .50, 1.75)):
    """Two cell endings, with receptor tabs that can withdraw behind the receiving cell."""
    upper = ink_path((-4.13, 1.96), [
        ((-3.55, 2.51), (-2.47, 2.54), (-1.57, 2.48)),
        ((-.50, 2.37), (.74, 2.53), (2.10, 2.48)),
        ((3.11, 2.45), (4.13, 2.23), (4.20, 1.61)),
        ((4.34, 1.04), (3.25, .91), (1.84, .96)),
        ((.18, .99), (-.78, .91), (-2.30, .96)),
        ((-3.42, .97), (-4.39, 1.16), (-4.13, 1.96)),
    ], fill=.34)
    lower = ink_path((-4.22, -1.30), [
        ((-4.10, -.77), (-3.29, -.45), (-1.98, -.47)),
        ((-.73, -.50), (.42, -.47), (1.97, -.47)),
        ((3.31, -.41), (4.16, -.85), (4.23, -1.41)),
        ((4.44, -2.23), (3.44, -2.48), (2.04, -2.49)),
        ((.56, -2.47), (-.56, -2.47), (-2.09, -2.50)),
        ((-3.42, -2.51), (-4.36, -2.20), (-4.22, -1.30)),
    ], fill=.37)
    tabs = VGroup(*[
        RoundedRectangle(width=.34, height=.69, corner_radius=.11, stroke_color=GREY,
                         stroke_width=2.1, fill_color=GREY, fill_opacity=.84).move_to([rx, -.37, 0])
        for rx in receptors
    ])
    membrane = VGroup(upper, lower).set_fill(ANATOMY_FILL, 1)
    VGroup(membrane, tabs).scale(scale, about_point=ORIGIN).shift([x, y, 0])
    return membrane, tabs


def retract(tabs, distance=.68):
    return [FadeOut(tab, shift=DOWN * distance) for tab in tabs]


def arrival_strip(x, fraction):
    y, width, height = 1.35, 3.69, .45
    frame = RoundedRectangle(width=width, height=height, corner_radius=.11,
                             stroke_color=WHITE, stroke_opacity=.59, stroke_width=2.3).move_to([x, y, 0])
    fill_width = (width - .16) * fraction
    fill = RoundedRectangle(width=fill_width, height=.32, corner_radius=.10,
                            stroke_width=0, fill_color=WHITE_TILE, fill_opacity=1)
    fill.move_to([x - width / 2 + .08 + fill_width / 2, y, 0])
    return frame, fill


def cases(arrivals=True, highlighted=False, left_response_length=1.82):
    panel = TwoPanel("Less drug arrives", "Same amount arrives", colors=(TEXT, TEXT),
                     top=2.57, bottom=-2.56, gap=.36, width=12.23, size=32)
    result = []
    for side, fraction, length in (("left", .46, left_response_length), ("right", 1.0, 1.82)):
        x = panel.area(side)[0][0]
        cells, tabs = junction(.51, x, -.20)
        response = arrow(x - 1.20, x - 1.20 + length, -1.98, BLUE, .64)
        track, fill = arrival_strip(x, fraction)
        frame = getattr(panel, side + "_frame")
        frame.set_stroke(GREY, 2).set_fill(CASE_FOCUS if highlighted else CASE_FILL, 1).set_z_index(-4)
        group = VGroup(frame, cells, tabs, response, track)
        if arrivals:
            group.add(getattr(panel, side + "_head"), fill)
        result.append((group, cells, tabs, response, fill, getattr(panel, side + "_head")))
    return result


def predict_question():
    return question_card(QUESTION, y=-3.25, color=TEXT, size=36, max_w=8.2)


def medication_junction(settled=False):
    cells, tabs = junction(.86, .79, -.19, receptors=(0,))
    cells[0].shift(UP * .19)
    cells[1].shift(DOWN * .16)
    receptor = tabs[0].shift(DOWN * .16)
    if settled:
        receptor.rotate(.58, about_point=receptor.get_bottom())
        cells[1].set_fill("#294D62", 1)
    return cells, tabs


def steady_signal(length=1.27):
    return arrow(.81, .81 + length, -1.55, BLUE, .69)


def add_wide(scene, doorway, anatomy, *details):
    scene.add(room(), doorway, anatomy, *details, schematic())


class S00LinkAndHook(SpokenScene):
    def construct(self):
        tile = dose()
        question = T("Why a stronger effect?", 44).move_to([-.30, 3.40, 0])
        profile = brain_outline()
        add_wide(self, opening(), profile, tile, question)
        route, nodes = reward_route(wide=True)
        self.at("Repeated drug use")
        self.play(FadeIn(nodes), Create(route), run_time=1.65)
        self.at("reward learning")
        pulses = [Dot(route.get_start(), radius=.17, color=GOLD) for _ in range(3)]
        self.play(LaggedStart(*[Succession(FadeIn(p, run_time=.15), MoveAlongPath(p, route, run_time=.85),
                                          FadeOut(p, run_time=.18)) for p in pulses],
                              lag_ratio=.47, run_time=2.16))
        self.at("same dose")
        self.play(FadeOut(route), FadeOut(nodes), Transform(profile, brain()),
                  Indicate(tile.box, scale_factor=1.10, color=WHITE_TILE), run_time=1.28)
        response = effect(2.75)
        self.play(GrowFromEdge(response, LEFT), profile[0].animate.set_fill(STRONG_EFFECT_FILL, 1), run_time=1.10)
        self.at("can lose some", lead=.42)
        self.play(Transform(response, effect(.58)), profile[0].animate.set_fill(WEAK_EFFECT_FILL, 1), run_time=2.21)
        self.at("come back stronger", lead=.34)
        self.play(Transform(response, effect(2.72)), profile[0].animate.set_fill(STRONG_EFFECT_FILL, 1), run_time=2.68)
        self.at("the answer starts", lead=.40)
        self.play(FadeOut(question), run_time=.57)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Psychoactive Drugs, Reward Circuits and Addiction"
    TITLE = "Drug Tolerance and Recovery"

    def construct(self):
        response = effect(2.72)
        profile = brain(fill=STRONG_EFFECT_FILL)
        add_wide(self, opening(), profile, dose(), response)
        title = T(self.TITLE, 52, font=TITLE_FONT).move_to([-.20, 3.40, 0])
        self.add(title)
        self.play(Transform(response, effect(1.80)), profile[0].animate.set_fill(NEUTRAL_EFFECT_FILL, 1), run_time=1.63)
        self.wait(max(.067, self.narration_s - self.elapsed()))


class S02Tolerance(SpokenScene):
    def construct(self):
        profile, door, tile, response = brain(fill=NEUTRAL_EFFECT_FILL), opening(), dose(), effect(1.80)
        add_wide(self, door, profile, tile, response)
        counterforce = opposing(2.1)
        self.at("the body can")
        self.play(FadeOut(tile, shift=LEFT * .25), run_time=.40)
        self.play(FadeIn(tile, shift=RIGHT * .25), run_time=.48)
        self.at("push back against", lead=.24)
        self.play(GrowFromEdge(counterforce, RIGHT), Transform(response, effect(.83)),
                  profile[0].animate.set_fill(WEAK_EFFECT_FILL, 1), run_time=2.28)
        self.at("after repeated use", lead=.65)
        self.play(FadeOut(tile, shift=LEFT * .28), run_time=.36)
        self.play(FadeIn(tile, shift=RIGHT * .28), run_time=.53)
        title = T("Tolerance", 37).move_to([4.55, 1.42, 0])
        self.at("called tolerance", lead=.18)
        self.play(FadeIn(title), run_time=.52)
        organ = liver()
        self.at("the liver can", lead=.99)
        self.play(FadeOut(title), run_time=.24)
        self.play(FadeOut(door), FadeOut(response), FadeOut(counterforce),
                  Transform(profile, brain(3.11)), FadeIn(organ), run_time=.76)
        liver_label = place_label(T("Liver", 30), organ, dirs=(UP,), buff=.25)
        passing = VGroup(*[drug_marker(-5.69 + k * .46, -.49) for k in range(4)])
        self.at("clear a drug faster", lead=.26)
        self.play(FadeOut(tile), FadeIn(liver_label), FadeIn(passing), run_time=.35)
        self.play(passing.animate.shift(RIGHT * 2.08), rate_func=linear, run_time=1.09)
        self.at("less reaches the target", lead=.10)
        self.play(FadeOut(VGroup(*passing[:3]), shift=RIGHT * .30),
                  passing[3].animate.move_to([2.20, -.43, 0]), run_time=1.44)
        cells, tabs = junction()
        self.at("nerve cells can", lead=.67)
        self.play(FadeOut(liver_label), run_time=.24)
        self.play(FadeOut(profile), FadeOut(organ), FadeOut(passing[3]),
                  FadeIn(cells), FadeIn(tabs), run_time=.77)
        self.at("remove receptors", lead=.42)
        self.play(*retract(tabs[::2]), run_time=1.35)
        receptor_label = T("Surface receptors", 32).move_to([2.65, .40, 0])
        self.at("the proteins that", lead=.12)
        self.play(FadeIn(receptor_label), Indicate(tabs[1::2], color=TEXT, scale_factor=1.10), run_time=1.38)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        left, right = cases(arrivals=False)
        lead_cells, lead_tabs = junction(receptors=(-.75, 1.75))
        receptor_label = T("Surface receptors", 32).move_to([2.65, .40, 0])
        self.add(room(), schematic(), lead_cells, lead_tabs, receptor_label)
        self.at("imagine two people")
        self.play(FadeOut(receptor_label), run_time=.27)
        self.play(FadeOut(lead_cells), FadeOut(lead_tabs),
                  FadeIn(left[0], shift=LEFT * .32), FadeIn(right[0], shift=RIGHT * .32), run_time=.96)
        self.at("response to the same", lead=.18)
        self.play(*[Indicate(side[3], scale_factor=1.14, color=BLUE) for side in (left, right)], run_time=1.25)
        self.at("in one less drug", lead=.18)
        self.play(GrowFromEdge(left[4], LEFT), run_time=1.22)
        self.play(FadeIn(left[5]), run_time=.60)
        self.at("in the other", lead=.22)
        self.play(GrowFromEdge(right[4], LEFT), run_time=1.15)
        self.play(FadeIn(right[5]), run_time=.66)
        self.at("which case could", lead=.32)
        self.play(FadeIn(predict_question().question, shift=UP * .10), run_time=.85)
        self.at("explain the weaker", lead=.05)
        self.play(*[case[0][0].animate.set_fill(CASE_FOCUS, 1) for case in (left, right)],
                  rate_func=linear, run_time=2.75)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        left, right = cases(highlighted=True)
        self.add(room(), schematic(), left[0], right[0], predict_question())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S05Reveal(SpokenScene):
    def construct(self):
        left, right = cases(highlighted=True)
        prompt = predict_question()
        self.add(room(), schematic(), left[0], right[0], prompt)
        organ = liver(-4.95, .15, 1.48)
        markers = VGroup(*[drug_marker(-5.71 + k * .43, .06) for k in range(3)])
        self.at("faster clearance can")
        self.play(FadeOut(prompt), FadeIn(organ, shift=RIGHT * .23),
                  VGroup(left[1], left[2]).animate.scale(.72, about_point=point(-1.90, -.20)).shift(RIGHT * .37 + DOWN * .12),
                  right[0][0].animate.set_fill(CASE_FILL, 1), run_time=.70)
        self.play(FadeIn(markers), run_time=.33)
        self.play(markers.animate.shift(RIGHT * .47), run_time=.61)
        self.at("why less drug", lead=.22)
        left_start = left[3].get_left()[0]
        self.play(FadeOut(VGroup(*markers[:2]), shift=RIGHT * .17),
                  markers[2].animate.move_to([-3.32, -.11, 0]),
                  Transform(left[3], arrow(left_start, left_start + BLUNTED_RESPONSE_LENGTH, -1.98, BLUE, .64)),
                  run_time=1.25)
        self.at("the same amount arrives", lead=.65)
        self.play(FadeOut(organ), FadeOut(markers[2]), FadeOut(left[0]), run_time=.83)
        self.at("nerve cells themselves", lead=.45)
        focus = right[1][1]
        self.play(focus.animate.set_fill("#536478", 1), run_time=1.35)
        self.at("respond less if", lead=.43)
        removed = tuple(right[2][::2])
        right_start = right[3].get_left()[0]
        self.play(focus.animate.set_fill(ANATOMY_FILL, 1), *retract(removed, .32),
                  Transform(right[3], arrow(right_start, right_start + BLUNTED_RESPONSE_LENGTH, -1.98, BLUE, .64)),
                  run_time=2.58)
        right[2].remove(*removed)
        self.at("both changes can", lead=.23)
        paired = cases(left_response_length=BLUNTED_RESPONSE_LENGTH)
        self.play(FadeIn(paired[0][0]), run_time=.68)
        self.play(Indicate(paired[0][3], scale_factor=1.09, color=BLUE),
                  Indicate(right[3], scale_factor=1.09, color=BLUE), run_time=1.04)
        door, profile, tile = opening(), brain(), dose()
        coral = opposing(1.03)
        self.at("an opposing response", lead=.72)
        self.play(FadeOut(paired[0][0]), FadeOut(right[0]), run_time=.47)
        self.play(FadeIn(door), FadeIn(profile), FadeIn(tile), run_time=.66)
        self.at("also begin before", lead=.67)
        self.play(GrowFromEdge(coral, RIGHT), run_time=1.30)
        self.finish()


class S06Context(SpokenScene):
    def construct(self):
        door, profile, tile = opening(), brain(), dose()
        coral = opposing(1.03)
        add_wide(self, door, profile, tile, coral)
        self.at("familiar surroundings")
        self.play(Transform(door, opening(opened=True)), FadeOut(coral), run_time=1.52)
        self.at("a drug is coming", lead=.22)
        self.play(tile.animate.move_to(DOSE_INSIDE), run_time=1.52)
        self.play(Transform(door, opening()), tile.animate.move_to(DOSE_OUTSIDE), run_time=.74)
        self.at("the body can learn", lead=.14)
        self.play(Transform(door, opening(opened=True)), run_time=1.08)
        self.at("counter the drug", lead=.25)
        self.play(GrowFromEdge(coral, RIGHT), run_time=1.45)
        self.play(tile.animate.move_to(DOSE_INSIDE), run_time=1.40)
        self.at("animal studies", lead=.34)
        self.play(Transform(profile, rat()), run_time=1.25)
        morphine = dose("Morphine", MORPHINE_DOSE)
        blue = effect(1.19)
        self.at("change tolerance", lead=.34)
        self.play(swap(tile, morphine, run_time=.97), Transform(coral, opposing(1.57)))
        self.at("morphine's pain relief", lead=.22)
        self.play(GrowFromEdge(blue, LEFT), run_time=.70)
        relief = pain_relief_label()
        self.play(FadeIn(relief), run_time=.47)
        self.at("without the expected", lead=.23)
        self.play(Transform(door, opening(GREY, opened=True)), run_time=1.52)
        self.at("that learned buffer", lead=.16)
        self.play(Transform(coral, opposing(.34)), run_time=1.62)
        self.at("same dose hits", lead=.25)
        self.play(Transform(blue, effect(2.72)), run_time=1.50)
        self.finish()


class S07Withdrawal(SpokenScene):
    def construct(self):
        door, profile = opening(GREY, opened=True), rat()
        tile, blue, coral = dose("Morphine", MORPHINE_DOSE), effect(2.72), opposing(.34)
        relief = pain_relief_label()
        add_wide(self, door, profile, tile, blue, coral, relief)
        generic_tile = dose(at=DOSE_INSIDE)
        self.at("the body and its")
        self.play(Transform(profile, brain()), Transform(door, opening(opened=True)), FadeOut(relief),
                  run_time=1.07)
        self.play(Transform(blue, effect(1.42)), Transform(coral, opposing(1.36)),
                  swap(tile, generic_tile, run_time=1.12))
        self.at("a dose acts", lead=.20)
        self.play(Indicate(generic_tile.box, color=WHITE, scale_factor=1.08), run_time=.84)
        self.at("the drug stops", lead=.35)
        self.play(FadeOut(generic_tile, shift=LEFT * 2.20),
                  Transform(blue, effect(.03).set_opacity(0), remover=True), run_time=1.47)
        self.at("pushed against it", lead=.39)
        self.play(Transform(coral, opposing(1.62)), run_time=1.52)
        self.at("on their own", lead=.39)
        self.play(Transform(coral, opposing(2.41)), profile[0].animate.set_fill("#70404B", 1), run_time=2.03)
        rebound = T("Rebound", 32, CORAL).move_to([4.48, -1.82, 0])
        self.at("that rebound can", lead=.08)
        self.play(FadeIn(rebound), run_time=.46)
        withdrawal = T("Withdrawal", 36, CORAL).move_to(rebound)
        self.at("withdrawal the distress", lead=.11)
        self.play(swap(rebound, withdrawal, run_time=.85))
        self.at("follow stopping", lead=.30)
        self.play(Transform(coral, opposing(2.88)), profile[0].animate.set_fill(REBOUND_FILL, 1), run_time=1.38)
        self.finish()


class S08Disorder(SpokenScene):
    def construct(self):
        door, profile, coral = opening(opened=True), brain(fill=REBOUND_FILL), opposing(2.88)
        withdrawal = T("Withdrawal", 36, CORAL).move_to([4.48, -1.82, 0])
        add_wide(self, door, profile, coral, withdrawal)
        dependence = boxed_label("Physical dependence", CORAL, size=30, pad=.26, fill_opacity=.25).move_to([4.02, -1.68, 0])
        self.at("tolerance and withdrawal")
        self.play(Transform(coral, opposing(1.60)), run_time=.62)
        self.play(FadeOut(door), Transform(profile, brain(-3.24)), run_time=1.36)
        self.at("signs of physical", lead=.29)
        self.play(FadeOut(withdrawal, shift=UP * .28), FadeOut(coral, shift=DOWN * .24), run_time=.59)
        self.play(FadeIn(dependence, shift=DOWN * .14), run_time=.68)
        strip = RoundedRectangle(width=6.10, height=3.26, corner_radius=.20,
                                 stroke_color=GREY, stroke_width=2.6, fill_color="#293443",
                                 fill_opacity=1).move_to([2.69, -.10, 0])
        heading = T("Substance use disorder", 39).move_to([2.69, 2.10, 0])
        self.at("substance use disorder", lead=.49)
        self.play(FadeOut(dependence), run_time=.53)
        self.play(FadeIn(strip, shift=LEFT * .28), FadeIn(heading), run_time=1.30)
        cut_back = boxed_label("Trouble cutting back", TEXT, size=31).move_to([2.69, .47, 0])
        harm = boxed_label("Use despite harm", TEXT, size=31).move_to([2.69, -.68, 0])
        self.at("trouble cutting back", lead=.28)
        self.play(FadeIn(cut_back, shift=UP * .20), run_time=.76)
        self.at("continued use despite", lead=.18)
        self.play(FadeIn(harm, shift=UP * .20), run_time=.78)
        self.at("clinicians look for", lead=.35)
        self.play(FadeOut(cut_back), FadeOut(harm), run_time=.53)
        rule = T("At least 2 of 11", 50).move_to([2.69, .34, 0])
        self.at("at least two of", lead=.14)
        self.play(FadeIn(rule, shift=UP * .12), run_time=.78)
        bracket = VGroup(
            Line([.38, -.67, 0], [5.00, -.67, 0]),
            Line([.38, -.67, 0], [.38, -.40, 0]),
            Line([5.00, -.67, 0], [5.00, -.40, 0]),
        ).set_stroke(GREY, 3)
        window = T("Within 12 months", 30).move_to([2.69, -1.14, 0])
        self.at("within 12 months", lead=.25)
        self.play(Create(bracket), FadeIn(window), run_time=.95)
        self.finish()


class S09Risk(SpokenScene):
    def construct(self):
        profile = brain(-3.24)
        organ = liver(1.42, -.22, width=5.03)
        genes = place_label(T("Genes", 36), organ, dirs=(UP,), buff=.33)
        self.add(room(), schematic(), profile, organ)
        self.at("genes can influence")
        marker = drug_marker(-1.47, -.46)
        self.play(FadeIn(genes), FadeIn(marker), run_time=.60)
        self.play(marker.animate.move_to([3.80, -.31, 0]), rate_func=linear, run_time=2.23)
        self.play(FadeOut(marker), run_time=.26)
        door = opening()
        self.at("risk also depends", lead=.57)
        self.play(FadeOut(genes), run_time=.27)
        self.play(FadeOut(organ), Transform(profile, brain()), run_time=1.14)
        maturity = Arc(radius=3.05, start_angle=PI, angle=PI, color=GREY, stroke_width=4)
        maturity.stretch_to_fit_height(.48).move_to([BRAIN_X, -2.38, 0])
        self.at("development and environment", lead=.36)
        self.play(FadeIn(door), Create(maturity), run_time=1.97)
        route, nodes = reward_route()
        pulse_point = Dot(color=GOLD, radius=.13).move_to(route.get_start())
        reward_field = Ellipse(width=2.22, height=1.20, stroke_width=0, fill_color=GOLD,
                               fill_opacity=.37).rotate(.27).move_to(route.get_center())
        self.at("in adolescence", lead=.16)
        self.play(Create(route), FadeIn(nodes), run_time=1.10)
        self.at("reward circuits mature", lead=.65)
        reward = T("Reward circuits", 30, GOLD).move_to([-2.93, 2.32, 0])
        reward_milestone = Dot(maturity.point_from_proportion(.22), radius=.10, color=GOLD)
        reward_field.set_z_index(1)
        route.set_z_index(2)
        nodes.set_z_index(2)
        pulse_point.set_z_index(2)
        self.play(FadeIn(reward), GrowFromCenter(reward_field), GrowFromCenter(reward_milestone),
                  MoveAlongPath(pulse_point, route, remover=True), run_time=.98)
        branch = ink_path((.85, -.17), [((1.25, .09), (1.57, .45), (1.88, .94))], BLUE, width=7).set_z_index(2)
        control_field = Ellipse(width=1.38, height=1.23, stroke_width=0, fill_color=BLUE,
                                fill_opacity=.40).move_to(branch.get_end()).set_z_index(1)
        control = T("Impulse control", 30, BLUE).move_to([4.17, 2.32, 0])
        control_milestone = Dot(maturity.point_from_proportion(.78), radius=.10, color=BLUE)
        self.at("before those that", lead=.52)
        self.play(FadeIn(control), GrowFromCenter(control_milestone), run_time=.42)
        self.play(Create(branch), GrowFromCenter(control_field), run_time=1.13)
        self.at("earlier use is", lead=.42)
        self.play(FadeOut(VGroup(route, nodes, branch, reward, control, reward_field, control_field,
                                 maturity, reward_milestone, control_milestone)), run_time=.57)
        earlier = boxed_label("Earlier use", TEXT, size=30).move_to([-2.93, 2.38, 0])
        later = boxed_label("Higher later risk", TEXT, size=30).move_to([4.17, 2.38, 0])
        self.at("linked to higher", lead=.25)
        self.play(FadeIn(earlier), FadeIn(later), run_time=1.25)
        self.at("and access", lead=.47)
        self.play(FadeOut(earlier), FadeOut(later), run_time=.36)
        self.play(Transform(door, opening(opened=True)), FadeIn(access_label()), run_time=1.32)
        self.finish()


class S10Medication(SpokenScene):
    def construct(self):
        profile, door, access = brain(), opening(opened=True), access_label()
        add_wide(self, door, profile, access)
        cells, tabs = medication_junction()
        receptor = tabs[0]
        self.at("treatment can act")
        self.play(FadeOut(access), FadeOut(profile), FadeIn(cells, shift=UP * .19), FadeIn(tabs), run_time=1.49)
        self.play(Transform(door, opening()), run_time=.96)
        drug = dose("Buprenorphine", [3.97, .21, 0])
        self.at("buprenorphine an", lead=.44)
        self.play(FadeIn(drug, shift=LEFT * .51), run_time=1.43)
        self.at("activates opioid receptors", lead=1.52)
        self.play(drug.animate.move_to([-1.58, .23, 0]), run_time=.62)
        drug_arrow = Arrow(point(.23, .10), point(.46, -.42), buff=0, color=WHITE_TILE,
                           stroke_width=4, max_tip_length_to_length_ratio=.30)
        signal = steady_signal(length=1.16)
        self.play(GrowArrow(drug_arrow), Rotate(receptor, angle=.58, about_point=receptor.get_bottom()),
                  GrowFromEdge(signal, LEFT), cells[1].animate.set_fill("#296680", 1), run_time=.65)
        receptor_label = T("Opioid receptor", 29).move_to([3.98, .03, 0])
        leader = Line(receptor_label.get_left() + LEFT * .16, point(.62, -.50), color=GREY, stroke_width=2.5)
        self.at("opioid receptors", lead=.80)
        self.play(FadeIn(receptor_label), Create(leader), run_time=.50)
        self.at("helps steady receptor", lead=.34)
        self.play(Transform(signal, steady_signal()), cells[1].animate.set_fill("#294D62", 1), run_time=2.42)
        craving_y = -.68
        craving = arrow(-4.02, -2.27, craving_y, VIOLET, .58)
        withdrawal = arrow(5.73, 3.30, -1.55, CORAL, .70)
        self.at("craving and withdrawal", lead=.34)
        self.play(GrowFromEdge(craving, LEFT), run_time=.50)
        self.play(GrowFromEdge(withdrawal, RIGHT), run_time=.50)
        self.at("can then ease", lead=.38)
        self.play(Transform(craving, arrow(-4.02, -3.56, craving_y, VIOLET, .38)), run_time=.75)
        self.play(Transform(withdrawal, arrow(5.73, 5.09, -1.55, CORAL, .42)), run_time=.98)
        self.at("signaling stabilizes", lead=.13)
        self.play(FadeOut(drug), FadeOut(drug_arrow), FadeOut(receptor_label), FadeOut(leader),
                  FadeOut(craving), FadeOut(withdrawal),
                  run_time=.78)
        self.play(VGroup(cells, tabs, signal).animate.scale(.68, about_point=[.79, -.19, 0]), run_time=1.30)
        self.finish()


def visitor(x, y):
    head = Circle(radius=.24, stroke_width=2.5, color=GREY, fill_color=GREY,
                  fill_opacity=.48).move_to([0, .61, 0])
    body = ink_path((-.43, -.70), [
        ((-.51, -.23), (-.50, .14), (-.24, .24)),
        ((-.11, .29), (.11, .29), (.24, .24)),
        ((.50, .14), (.51, -.23), (.43, -.70)),
        ((.23, -.79), (-.23, -.79), (-.43, -.70)),
    ], fill=.42)
    return VGroup(head, body).scale(1.50, about_point=ORIGIN).shift([x, y, 0])


def visit_marker():
    mark = RoundedRectangle(corner_radius=.15, width=.77, height=.73, stroke_color=VIOLET,
                            stroke_width=3, fill_color=VIOLET, fill_opacity=.30)
    check = VMobject(stroke_color=VIOLET, stroke_width=5)
    check.set_points_as_corners([[-.19, 0, 0], [-.05, -.14, 0], [.21, .17, 0]])
    return VGroup(mark, check)


def clinic_door(opened=False):
    return opening(opened=opened).scale(1.26).move_to([-3.96, -.30, 0])


class S11BehavioralCare(SpokenScene):
    def construct(self):
        cells, tabs = medication_junction(settled=True)
        signal = steady_signal()
        VGroup(cells, tabs, signal).scale(.68, about_point=[.79, -.19, 0])
        door = opening()
        self.add(room(), schematic(), door, cells, tabs, signal)
        person = visitor(-1.50, -.59)
        clinic = T("Clinic", 34).move_to([-3.96, 2.32, 0])
        self.at("behavioral therapy can")
        self.play(FadeOut(cells), FadeOut(tabs), FadeOut(signal), FadeIn(person),
                  Transform(door, clinic_door()), run_time=1.30)
        self.at("retrain habits", lead=.34)
        self.play(Transform(door, clinic_door(opened=True)), FadeIn(clinic), run_time=1.23)
        self.at("one therapy rewards", lead=.15)
        self.play(person.animate.move_to([-3.96, -.31, 0]), run_time=2.15)
        self.at("attending a clinic", lead=.32)
        self.play(FadeOut(person, shift=UP * .21), run_time=.59)
        reward = visit_marker().move_to([-2.14, -.49, 0])
        self.play(GrowFromCenter(reward), run_time=.92)
        management = T("Contingency management", 41).move_to([1.94, 2.04, 0])
        self.at("called contingency", lead=.26)
        self.play(FadeIn(management), run_time=.72)
        calendar = RoundedRectangle(width=7.15, height=2.46, corner_radius=.18, color=GREY,
                                    stroke_width=2.7, fill_color="#293443", fill_opacity=1).move_to([1.96, -.16, 0]).set_z_index(-1)
        visits = VGroup(*[visit_marker().move_to([x, -.49, 0]) for x in [-.32, 1.18, 2.68, 4.18]])
        self.at("adding it to opioid", lead=.29)
        self.play(GrowFromEdge(calendar, LEFT), run_time=.85)
        self.play(Transform(reward, visits[0]), run_time=.72)
        staying = T("Sticking with treatment", 36).move_to([1.96, .62, 0])
        self.at("people stay in treatment", lead=.59)
        self.play(FadeIn(staying), LaggedStart(*[GrowFromCenter(v) for v in visits[1:]], lag_ratio=.6),
                  run_time=1.95)
        self.at("vary after rewards", lead=.55)
        unresolved = DashedLine([2.34, -.49, 0], [5.19, -.49, 0], color=GREY,
                                stroke_width=3, dash_length=.17)
        self.play(FadeOut(VGroup(reward, *visits[1:])), FadeOut(management), run_time=.80)
        self.play(Create(unresolved), run_time=1.52)
        self.finish()


class S12End(EndCard):
    LINE = "Adaptation and surroundings shape drug effects and recovery."
