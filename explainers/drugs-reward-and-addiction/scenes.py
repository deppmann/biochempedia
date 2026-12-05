"""How Drugs Converge on Reward, a schematic from the synapse to the room cue.

GREY: anatomy, receptors and sampling hardware. WHITE: drug tiles.
BLUE: activation. CORAL: braking. GOLD: dopamine. VIOLET: external cues.
"""

from bp_parts import *
from bp_style import EndCard

CORAL = RED
VIOLET = "#A888E0"
WHITE_TILE = "#F7F6F2"
ANATOMY_FILL = "#343D4D"
WINDOW_FILL = "#1D2532"
VTA = np.array([-0.35, -0.83, 0])
ACCUMBENS = np.array([2.87, 0.32, 0])
MOVEMENT = np.array([-0.73, 1.35, 0])
QUESTION = "Where is the change larger?"


def point(x, y):
    return np.array([x, y, 0.0])


def contour(start, segments, color=GREY, width=3, fill=None):
    """Cubic geometry for the film's schematic silhouettes and signal paths."""
    shape = VMobject(stroke_color=color, stroke_width=width)
    shape.start_new_path(point(*start))
    for control_1, control_2, end in segments:
        shape.add_cubic_bezier_curve_to(point(*control_1), point(*control_2), point(*end))
    if fill:
        shape.close_path()
        shape.set_fill(fill, 1)
    return shape


def label(words, x, y, color=TEXT, size=30):
    return T(words, size=size, color=color).move_to(point(x, y))


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT)


def dose(name, x, y):
    return boxed_label(name, color=WHITE_TILE, size=31, min_size=28, pad=0.21,
                       fill_opacity=0.15).move_to(point(x, y))


def doorway(opened=False):
    frame = RoundedRectangle(width=1.57, height=3.49, corner_radius=0.16,
                             stroke_color=VIOLET, stroke_width=4,
                             fill_color="#211B34", fill_opacity=1).move_to(point(-5.2, -0.45))
    bounds = [(-5.87, 1.17), (-5.36 if opened else -4.53, 0.85 if opened else 1.17),
              (-5.36 if opened else -4.53, -1.67 if opened else -2.08), (-5.87, -2.08)]
    door = Polygon(*[point(*xy) for xy in bounds], color=VIOLET, stroke_width=2.5,
                   fill_color="#4D3A6C", fill_opacity=1)
    knob = Dot(point(-5.48 if opened else -4.74, -0.47), radius=0.05, color=VIOLET)
    return frame, VGroup(door, knob)


def room():
    return RoundedRectangle(width=12.8, height=5.85, corner_radius=0.3,
                            stroke_color=GREY, stroke_opacity=0.45, stroke_width=2,
                            fill_color="#161C26", fill_opacity=1)


def brain():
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


def rat():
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
                             ((1.76, 0.19), (2.19, 0.43), ACCUMBENS[:2])], color, width=22)


def circuit():
    return VGroup(reward_path(), node(VTA), node(ACCUMBENS))


def node(center, color=GOLD, radius=0.34):
    return Circle(radius=radius, stroke_color=color, stroke_width=3,
                  fill_color=color, fill_opacity=0.52).move_to(center)


def packet(center, radius=0.14, color=GOLD):
    return Dot(center, radius=radius, color=color)


def burst(path, duration=2.4):
    """One train of released messenger traveling along the labeled pathway."""
    signals = [packet(path.get_start(), r) for r in (0.37, 0.29, 0.23)]
    return LaggedStart(*[Succession(FadeIn(signal, run_time=0.15),
                                    MoveAlongPath(signal, path, rate_func=linear, run_time=1.2),
                                    FadeOut(signal, run_time=0.2)) for signal in signals],
                       lag_ratio=0.23, run_time=duration)


def ripple(center, radius=0.72, color=BLUE, direction=0, width=12):
    return Arc(radius=radius, start_angle=direction - 0.94, angle=1.88,
               arc_center=center, stroke_color=color, stroke_width=width)


def brain_activity(duration, count):
    """Schematic wavefronts. Spacing and travel rate distinguish the two drug effects."""
    return LaggedStart(*[
        Succession(FadeIn(front, run_time=0.25),
                   front.animate(run_time=1.55, rate_func=linear).shift(RIGHT * 3.7).set_stroke(width=41),
                   FadeOut(front, run_time=0.45))
        for front in [ripple(point(-1.7, -0.03), 1.47, width=36) for _ in range(count)]
    ], lag_ratio=0.28, run_time=duration)


def junction():
    sender = contour((-6.26, -1.82), [
        ((-6.35, -0.74), (-6.38, 1.14), (-6.0, 1.92)),
        ((-5.37, 2.99), (-3.56, 2.85), (-2.65, 2.48)),
        ((-1.62, 2.03), (-1.39, 1.29), (-1.34, 0.4)),
        ((-1.2, -0.29), (-1.34, -1.4), (-1.87, -2.04)),
        ((-2.72, -2.97), (-5.57, -2.89), (-6.26, -1.82)),
    ], fill=ANATOMY_FILL)
    receiver = contour((1.32, 0.46), [
        ((1.46, 1.72), (1.8, 2.33), (3.04, 2.57)),
        ((4.02, 2.84), (5.79, 2.91), (6.24, 1.78)),
        ((6.41, 0.82), (6.37, -0.86), (6.05, -1.74)),
        ((5.57, -2.86), (2.98, -2.87), (2.01, -2.18)),
        ((1.26, -1.62), (1.15, -0.45), (1.32, 0.46)),
    ], fill=ANATOMY_FILL)
    return VGroup(sender, receiver)


def incoming(duration=2.3):
    front = ripple(point(-5.95, -0.06), radius=1.25, width=39)
    return Succession(FadeIn(front, run_time=0.25),
                      front.animate(run_time=1.4, rate_func=linear).shift(RIGHT * 2.85),
                      FadeOut(front, run_time=0.5), run_time=duration)


def receptor(y, color=GREY):
    hinge = point(1.47, y)
    base = Circle(radius=0.22, color=GREY, stroke_width=3,
                  fill_color=ANATOMY_FILL, fill_opacity=1).move_to(hinge)
    tab = RoundedRectangle(width=1.54, height=0.52, corner_radius=0.23, stroke_width=2.5,
                           stroke_color=color, fill_color=color, fill_opacity=0.66)
    tab.move_to(hinge + RIGHT * 0.66)
    return base, tab


def pickup_slot():
    return contour((-1.47, 0.45), [((-0.45, 0.58), (-0.45, -0.56), (-1.47, -0.43))],
                   GREY, width=27)


def blocker():
    return RoundedRectangle(width=0.76, height=0.72, corner_radius=0.16, stroke_width=2,
                            stroke_color=WHITE_TILE, fill_color=WHITE_TILE, fill_opacity=0.94)


def lingerers():
    return VGroup(*[packet(point(x, y), r) for x, y, r in [
        (-0.58, 0.85, 0.15), (0.02, 0.72, 0.18), (0.66, 0.37, 0.13),
        (-0.12, -0.34, 0.16), (0.51, -0.7, 0.12), (-0.43, -0.92, 0.12),
    ]])


def probe(center, base_x):
    x, y = center[:2]
    stem = contour((base_x, -1.13), [((base_x, -1.03), (x, -0.41), (x, y - 0.14))],
                   GREY, width=14)
    return VGroup(stem, node(center, GREY, 0.17))


def probe_comparison():
    windows = TwoPanel("Nearby movement area", "Nucleus accumbens", colors=(TEXT, TEXT),
                       width=10.55, top=-1.17, bottom=-3.06, size=30)
    for panel in (windows.left_frame, windows.right_frame):
        panel.set_fill(WINDOW_FILL, 1).set_stroke(GREY, width=2.5)
    left_x = windows.left_head.get_x()
    right_x = windows.right_head.get_x()
    left_probe = probe(MOVEMENT, left_x)
    right_probe = probe(ACCUMBENS, right_x)
    left_gold = VGroup(packet(MOVEMENT + point(0.28, 0.16), 0.20),
                        packet(point(left_x - 0.43, -2.52), 0.25), packet(point(left_x + 0.36, -2.57), 0.21))
    right_gold = VGroup(packet(ACCUMBENS + point(0.34, 0.16), 0.20),
                         packet(point(right_x - 0.43, -2.52), 0.25), packet(point(right_x + 0.36, -2.57), 0.21))
    for dot in (*left_gold[1:], *right_gold[1:]):
        dot.set_z_index(2)
    return windows, left_probe, right_probe, left_gold, right_gold


def sample_clouds(windows, revealed=False):
    left = Ellipse(width=2.8, height=0.80, stroke_width=0, fill_color=GOLD, fill_opacity=0.48)
    right = Ellipse(width=3.99 if revealed else 2.8, height=0.94 if revealed else 0.80,
                    stroke_width=0, fill_color=GOLD, fill_opacity=0.78 if revealed else 0.48)
    left.move_to(point(windows.left_head.get_x(), -2.52)).set_z_index(1)
    right.move_to(point(windows.right_head.get_x(), -2.52)).set_z_index(1)
    return left, right


def predict_question():
    return question_card(QUESTION, y=3.31, color=GOLD, size=35).shift(RIGHT * 0.5)


def entry_sites():
    alcohol = dose("Alcohol", -4.82, 0.22)
    cocaine = dose("Cocaine", 4.18, -1.97)
    toward_vta = Arrow(point(-3.61, 0.1), VTA + point(-0.31, 0), buff=0.04,
                       color=WHITE_TILE, stroke_width=5)
    toward_accumbens = Arrow(point(4.12, -1.39), ACCUMBENS + point(0.2, -0.22), buff=0.04,
                             color=WHITE_TILE, stroke_width=5)
    return alcohol, cocaine, toward_vta, toward_accumbens


def accumulated():
    return VGroup(*[packet(ACCUMBENS + point(x, y), r) for x, y, r in [
        (0.23, 0.37, 0.14), (-0.27, 0.34, 0.13), (0.05, 0.64, 0.14),
        (0.54, 0.43, 0.13), (0.42, -0.23, 0.13), (0.66, 0.05, 0.15),
    ]])


def treat(filled=True):
    return contour((-0.49, 0.2), [
        ((-0.68, 0.24), (-0.81, 0.40), (-0.98, 0.43)),
        ((-0.82, 0.04), (-0.84, -0.1), (-0.98, -0.43)),
        ((-0.81, -0.4), (-0.62, -0.3), (-0.48, -0.23)),
        ((-0.24, -0.56), (0.27, -0.54), (0.49, -0.24)),
        ((0.64, -0.33), (0.79, -0.41), (0.98, -0.43)),
        ((0.84, -0.1), (0.82, 0.04), (0.98, 0.43)),
        ((0.78, 0.42), (0.67, 0.3), (0.48, 0.23)),
        ((0.25, 0.57), (-0.27, 0.56), (-0.49, 0.2)),
    ], VIOLET, width=5, fill=VIOLET if filled else None)


class S00Hook(SpokenScene):
    def construct(self):
        wall, anatomy = room(), brain()
        frame, door = doorway()
        hook = label("Same urge?", 0.2, 3.34, VIOLET, 40)
        self.add(wall, frame, door, anatomy, hook, schematic())
        self.at("opposite drugs")
        alcohol = dose("Alcohol", 3.83, -2.25)
        self.play(FadeIn(alcohol), run_time=0.6)
        self.at("Alcohol slows")
        self.play(brain_activity(2.35, 1))
        cocaine = dose("Cocaine", 3.83, -2.25)
        self.play(swap(alcohol, cocaine, run_time=0.55))
        self.at("Cocaine ramps up")
        self.play(brain_activity(2.45, 3))
        self.at("Both can drive")
        self.play(FadeOut(cocaine), run_time=0.42)
        _, opened = doorway(opened=True)
        self.play(Transform(door, opened), run_time=1.5)
        self.at("a pull to keep going")
        seeking = label("Compulsive seeking", 0.45, 3.34, VIOLET, 38)
        self.play(swap(hook, seeking), run_time=0.75)
        pull = Arrow(point(-1.8, -0.41), point(-4.13, -0.41), buff=0.02,
                     color=VIOLET, stroke_width=31, max_tip_length_to_length_ratio=0.30)
        self.play(GrowArrow(pull), run_time=1.35)
        self.at("start where one")
        self.play(FadeOut(seeking), FadeOut(pull), FadeOut(wall), FadeOut(frame), FadeOut(door), run_time=0.5)
        self.play(ReplacementTransform(anatomy, junction()), run_time=1.35)
        self.play(incoming(1.6))
        self.finish()


class S01Title(TitleCard):
    TITLE = "How Drugs Converge on Reward"
    LESSON = "Psychoactive Drugs, Reward Circuits and Addiction"

    def construct(self):
        title = label(self.TITLE, 0, 3.29, size=46)
        self.add(junction(), schematic(), title)
        self.play(incoming(1.6))
        self.play(FadeOut(title), run_time=0.33)


class S02SynapticTargets(SpokenScene):
    def construct(self):
        self.add(junction(), schematic())
        synapse = label("Synapse", 0, 3.3, size=37)
        self.at("is a synapse", lead=0.1)
        self.play(FadeIn(synapse), run_time=0.48)
        self.at("Psychoactive drugs change")
        self.play(incoming(2.06))
        relay = ripple(point(1.50, 0.1), radius=1.24, width=32)
        self.play(FadeIn(relay), run_time=0.35)
        self.play(relay.animate.shift(RIGHT * 2.12).set_stroke(opacity=0.47), run_time=1.12)
        self.play(FadeOut(relay), run_time=0.24)
        self.at("acting on proteins", lead=0.42)
        brake_base, brake = receptor(0.73, CORAL)
        excite_base, excite = receptor(-0.8, BLUE)
        self.play(FadeIn(brake_base), GrowFromCenter(brake), run_time=0.72)
        self.play(FadeIn(excite_base), GrowFromCenter(excite), run_time=0.72)
        alcohol = dose("Alcohol", -4.15, 1.42)
        self.at("Alcohol is a", lead=0.56)
        self.play(FadeIn(alcohol), run_time=0.58)
        self.at("a depressant")
        depressant = dose("Alcohol\nDepressant", -4.15, 1.42)
        self.play(swap(alcohol, depressant), run_time=0.65)
        self.at("It boosts receptors", lead=0.56)
        self.play(Rotate(brake, angle=-0.70, about_point=brake_base.get_center()), run_time=0.79)
        braking = ripple(point(2.44, 0.34), radius=0.94, color=CORAL, width=35)
        self.play(GrowFromCenter(braking), run_time=0.47)
        gaba = label("GABA brake", 4.22, 1.85, CORAL)
        self.at("for GABA")
        self.play(FadeIn(gaba), run_time=0.43)
        self.at("a chemical break")
        self.play(braking.animate.shift(RIGHT * 0.74).set_stroke(width=47), run_time=0.91)
        excitation = ripple(point(2.0, -0.49), radius=1.40, width=55)
        self.at("and weakens", lead=0.62)
        self.play(FadeIn(excitation), run_time=0.5)
        self.play(excitation.animate.stretch(0.66, 1).set_stroke(width=32), run_time=1.2)
        excitatory = label("Excitatory signal", 4.05, -1.91, BLUE)
        self.at("that excites cells")
        self.play(FadeIn(excitatory), run_time=0.4)
        self.at("Those changes help")
        self.play(excitation.animate(rate_func=linear).shift(RIGHT * 2.24), run_time=2.14)
        self.play(*map(FadeOut, [depressant, synapse, brake, brake_base, gaba, braking,
                                 excite, excite_base, excitation, excitatory]), run_time=0.58)
        self.finish()


class S03Cocaine(SpokenScene):
    def construct(self):
        self.add(junction(), schematic())
        self.at("Cocaine a stimulant")
        cocaine = dose("Cocaine", -4.12, 1.47)
        self.play(FadeIn(cocaine), run_time=0.6)
        self.at("a stimulant")
        stimulant = dose("Cocaine\nStimulant", -4.12, 1.47)
        self.play(swap(cocaine, stimulant), run_time=0.62)
        self.at("a different protein")
        slot = pickup_slot()
        self.play(Create(slot), run_time=1.36)
        dopamine = VGroup(packet(point(-1.09, 0.80), 0.43),
                          packet(point(-0.55, 1.04), 0.16), packet(point(-1.24, 0.25), 0.13))
        self.play(FadeIn(dopamine, shift=point(0.71, 0.26)), run_time=0.71)
        self.at("Dopamine is a", lead=0.03)
        dopamine_label = label("Dopamine", 0, 3.3, GOLD, 37)
        self.play(FadeIn(dopamine_label), run_time=0.48)
        self.play(dopamine.animate.shift(point(0.34, 0.14)).scale(1.07), run_time=0.88)
        self.at("released into a", lead=0.22)
        release = contour(dopamine.get_center()[:2], [((-0.52, 0.92), (0.65, 0.69), (0.46, 0.24))])
        self.play(MoveAlongPath(dopamine, release), run_time=1.85)
        self.at("A protein called", lead=0.38)
        pickup = contour(dopamine.get_center()[:2], [((0.24, -0.09), (-0.63, -0.02), (-1.18, 0))])
        self.play(MoveAlongPath(dopamine, pickup), run_time=1.11, rate_func=linear)
        self.at("a transporter", lead=0.03)
        transporter = label("Transporter", -3.54, -1.17)
        self.play(FadeIn(transporter), run_time=0.45)
        self.at("clears it from")
        self.play(dopamine.animate.move_to(point(-2.67, 0.06)).scale(0.62), run_time=1.04)
        self.play(FadeOut(dopamine), run_time=0.42)
        self.at("Cocaine blocks")
        plug = blocker().move_to(point(-2.55, 0.11))
        self.play(FadeIn(plug), run_time=0.3)
        self.play(plug.animate.move_to(point(-1.09, 0.03)), run_time=0.98)
        self.at("so release dopamine", lead=0.32)
        leftovers = lingerers()
        self.play(LaggedStart(*[FadeIn(dot, shift=RIGHT * 0.65) for dot in leftovers], lag_ratio=0.27), run_time=1.5)
        self.at("stays in the synapse", lead=0.05)
        self.play(*[dot.animate.shift(point(0.50 - 0.08 * i, (i - 2) * 0.065))
                    for i, dot in enumerate(leftovers)], rate_func=linear, run_time=2.12)
        self.finish()


def receiving_wave(y=0, color=BLUE, size=1.2):
    return ripple(point(2.56, y), radius=size, color=color, width=37)


def brain_branches():
    memory = contour(VTA[:2], [((0.25, -0.31), (0.11, 0.68), (0.75, 1.61))], BLUE, width=8)
    movement = contour(VTA[:2], [((-0.92, -0.27), (-0.52, 0.64), MOVEMENT[:2])], BLUE, width=8)
    return memory, movement, reward_path(BLUE)


class S04OtherTargets(SpokenScene):
    def construct(self):
        anatomy = junction()
        self.add(anatomy, schematic())
        opioid_base, opioid_tab = receptor(0.25)
        self.at("Other drugs act")
        self.play(FadeIn(opioid_base), GrowFromCenter(opioid_tab), run_time=1.35)
        receptors = label("Receptors", 0, 3.3, size=37)
        self.at("called receptors")
        self.play(FadeIn(receptors), run_time=0.5)
        self.at("Opioids switch on", lead=0.46)
        opioid = dose("Opioid", -3.92, 1.3)
        self.play(FadeIn(opioid), run_time=0.5)
        self.play(Rotate(opioid_tab, -0.78, about_point=opioid_base.get_center()), run_time=0.82)
        self.at("quiet pain")
        pain = receiving_wave(y=0.53)
        pain_label = label("Pain", 4.81, 1.53, BLUE)
        self.play(FadeIn(pain), FadeIn(pain_label), run_time=0.37)
        self.play(pain.animate.shift(RIGHT * 1.54).stretch(0.34, 1).set_stroke(color=CORAL, opacity=0.37), run_time=0.78)
        self.at("slow breathing")
        breath = receiving_wave(y=-0.44, color=CORAL, size=1.18)
        breath_label = label("Breathing", 4.16, -2.05, CORAL)
        self.play(FadeOut(pain), FadeOut(pain_label), FadeIn(breath), FadeIn(breath_label), run_time=0.52)
        self.play(breath.animate.shift(RIGHT * 1.62).stretch(0.74, 1), rate_func=linear, run_time=1.1)
        self.at("Classic hallucinogens")
        self.play(*map(FadeOut, [opioid, opioid_tab, opioid_base, breath, breath_label, receptors]), run_time=0.55)
        serotonin_base, serotonin_tab = receptor(-0.22)
        psilocybin = dose("Psilocybin", -3.92, 1.3)
        self.play(FadeIn(serotonin_base), FadeIn(serotonin_tab), FadeIn(psilocybin, shift=LEFT * 1.2), run_time=0.75)
        self.at("partly activate")
        self.play(Rotate(serotonin_tab, -0.36, about_point=serotonin_base.get_center()), run_time=0.92)
        self.at("a serotonin receptor")
        serotonin = label("Serotonin receptor", 3.91, 1.43)
        self.play(FadeIn(serotonin), run_time=0.55)
        self.at("changing perception")
        sensory = receiving_wave(y=-0.45, size=1.12)
        warped = contour((3.36, -1.35), [((5.47, -1.1), (3.34, -0.27), (4.96, 0.44))], BLUE, width=36)
        self.play(FadeIn(sensory), run_time=0.33)
        self.play(Transform(sensory, warped), run_time=1.5)
        self.at("Cannabis has features")
        self.play(*map(FadeOut, [psilocybin, serotonin, serotonin_base, serotonin_tab, sensory]), run_time=0.55)
        cannabinoid_base, cannabinoid_tab = receptor(0.34)
        cannabis = dose("Cannabis", -3.92, 1.3)
        self.play(FadeIn(cannabis, shift=LEFT * 1.16), run_time=0.73)
        self.play(GrowFromCenter(cannabinoid_tab), FadeIn(cannabinoid_base), run_time=1.14)
        self.at("Its THC")
        thc = dose("THC", -3.92, 1.3)
        self.play(swap(cannabis, thc, run_time=0.44))
        self.at("THC activates")
        self.play(Rotate(cannabinoid_tab, -0.91, about_point=cannabinoid_base.get_center()), run_time=0.72)
        cannabinoid = label("Cannabinoid receptor", 3.81, 1.51)
        self.play(FadeIn(cannabinoid), run_time=0.34)
        self.at("involved in", lead=0.42)
        anatomy_overview = brain()
        self.play(*map(FadeOut, [thc, cannabinoid_tab, cannabinoid_base, cannabinoid]), run_time=0.36)
        self.play(ReplacementTransform(anatomy, anatomy_overview), run_time=0.62)
        memory, movement, reward = brain_branches()
        self.at("in memory")
        self.play(Create(memory), run_time=0.6)
        self.at("movement and reward")
        self.play(Create(movement), run_time=0.65)
        self.at("and reward")
        self.play(Create(reward), run_time=0.70)
        self.play(FadeOut(memory), FadeOut(movement), run_time=0.42)
        self.finish()


class S05SharedCircuit(SpokenScene):
    def construct(self):
        anatomy = brain()
        pathway = reward_path(BLUE)
        self.add(anatomy, pathway, schematic())
        self.at("Follow that reward")
        gold_path = reward_path()
        self.play(Create(gold_path), run_time=1.12)
        self.remove(pathway)
        pathway = gold_path
        source = node(VTA)
        source_region = Circle(radius=1.04, stroke_color=GOLD, stroke_width=5,
                               fill_color=GOLD, fill_opacity=0.57).move_to(VTA)
        self.play(GrowFromCenter(source_region), GrowFromCenter(source), run_time=1.56)
        self.at("ventral tegmental area")
        vta_name = label("Ventral tegmental area", -3.12, -2.65, GOLD)
        vta_leader = Line(point(-1.43, -2.41), VTA + point(-0.37, -0.29), color=GOLD, stroke_width=2.5)
        self.play(FadeIn(vta_name), Create(vta_leader), run_time=0.62)
        self.play(FadeOut(source_region), run_time=1.18)
        self.at("Its dopamine neurons")
        self.play(burst(pathway, 2.6))
        target = node(ACCUMBENS)
        target_region = Circle(radius=0.98, stroke_color=GOLD, stroke_width=5,
                               fill_color=GOLD, fill_opacity=0.58).move_to(ACCUMBENS)
        self.play(GrowFromCenter(target_region), GrowFromCenter(target), run_time=0.68)
        accumbens_name = label("Nucleus accumbens", 3.1, 2.96, GOLD)
        self.at("nucleus accumbens")
        accumbens_leader = Line(point(3.07, 2.68), ACCUMBENS + point(0.035, 0.39), color=GOLD, stroke_width=2.5)
        self.play(FadeIn(accumbens_name), Create(accumbens_leader), run_time=0.55)
        self.play(FadeOut(target_region), run_time=1.21)
        self.at("This route is")
        route_name = label("Mesolimbic dopamine pathway", 0.0, -3.28, GOLD, 36)
        self.play(FadeIn(route_name), burst(pathway, 2.6), run_time=2.6)
        self.at("In rats")
        self.play(*map(FadeOut, [vta_name, accumbens_name, route_name, vta_leader, accumbens_leader]), run_time=0.46)
        rat_head = rat()
        self.play(ReplacementTransform(anatomy, rat_head), run_time=1.22)
        self.at("different synaptic targets")
        alcohol, cocaine, toward_vta, toward_accumbens = entry_sites()
        self.play(FadeIn(alcohol, shift=LEFT * 0.46), GrowArrow(toward_vta), run_time=0.61)
        self.play(FadeIn(cocaine, shift=DOWN * 0.34), GrowArrow(toward_accumbens), run_time=0.58)
        self.at("all raise dopamine")
        cloud = accumulated()
        self.play(burst(pathway, 1.64), LaggedStart(*[GrowFromCenter(d) for d in cloud], lag_ratio=0.28), run_time=1.64)
        self.play(*map(FadeOut, [alcohol, cocaine, toward_vta, toward_accumbens]), run_time=0.52)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        extracellular = accumulated()
        self.add(rat(), circuit(), schematic(), extracellular)
        windows, left_probe, right_probe, left_gold, right_gold = probe_comparison()
        self.at("can sample dopamine")
        sample = VGroup(packet(ACCUMBENS + point(0.75, -0.56), 0.42),
                        packet(ACCUMBENS + point(1.19, -0.05), 0.29),
                        packet(ACCUMBENS + point(0.63, -1.07), 0.26))
        self.play(FadeOut(extracellular), FadeIn(sample, shift=LEFT * 0.44), run_time=0.79)
        self.play(sample.animate(rate_func=linear).shift(point(-0.10, 0.51)), run_time=1.22)
        self.at("with tiny probes")
        self.play(FadeIn(right_probe, shift=DOWN * 0.66),
                  sample.animate.scale(0.68).shift(point(-0.24, 0.16)), run_time=1.4)
        self.at("Imagine one probe")
        self.play(FadeIn(windows.right_frame), run_time=0.46)
        self.play(sample.animate.move_to(right_gold[0]).scale(0.47), run_time=0.77)
        self.at("nucleus accumbens")
        self.play(FadeIn(windows.right_head), run_time=0.48)
        self.play(ReplacementTransform(sample, right_gold[0]), run_time=0.27)
        self.at("and another in")
        self.play(FadeIn(left_probe, shift=DOWN * 0.55), run_time=0.96)
        self.play(FadeIn(windows.left_frame), run_time=0.47)
        self.at("nearby movement area")
        self.play(FadeIn(windows.left_head), run_time=0.48)
        self.play(FadeIn(left_gold[0], shift=UP * 0.29), run_time=0.68)
        self.at("Both sample after")
        common_dose = dose("Same drug", -4.71, 0.46)
        self.play(FadeIn(common_dose, shift=LEFT * 0.5), run_time=0.76)
        self.play(FadeOut(common_dose), run_time=0.54)
        self.at("In which region")
        self.play(FadeIn(predict_question()), run_time=0.50)
        self.at("would dopamine rise", lead=0.44)
        left_cloud, right_cloud = sample_clouds(windows)
        self.play(*[FadeIn(d, shift=UP * 0.35, rate_func=linear)
                    for d in (*left_gold[1:], *right_gold[1:])], run_time=1.57)
        self.at("more", lead=-0.78)
        self.play(*[GrowFromCenter(cloud, rate_func=linear) for cloud in (left_cloud, right_cloud)], run_time=0.45)
        self.finish()


class S07PredictPause(NarratedScene):
    def construct(self):
        windows, left_probe, right_probe, left_gold, right_gold = probe_comparison()
        self.add(rat(), circuit(), schematic(), left_probe, right_probe, windows,
                 *sample_clouds(windows), left_gold, right_gold, predict_question())
        self.wait(self.narration_s)


class S08RatEvidence(SpokenScene):
    def construct(self):
        anatomy = rat()
        route = circuit()
        windows, left_probe, right_probe, left_gold, right_gold = probe_comparison()
        left_sample, right_sample = sample_clouds(windows, revealed=True)
        self.add(anatomy, route, schematic(), left_probe, right_probe, windows,
                 left_sample, right_sample, left_gold, right_gold)
        self.at("Look for a larger")
        extra_left = packet(point(windows.left_head.get_x() + 0.94, -2.52), 0.23)
        extra_left.set_z_index(2)
        x = windows.right_head.get_x()
        extra_right = VGroup(*[packet(point(x + dx, y), rad) for dx, y, rad in [
            (-1.52, -2.64, 0.22), (-1.14, -2.40, 0.22), (-0.87, -2.77, 0.17),
            (0.04, -2.41, 0.21), (0.81, -2.50, 0.24), (1.19, -2.69, 0.18), (1.62, -2.43, 0.21),
        ]]).set_z_index(2)
        self.play(FadeIn(extra_left, shift=UP * 0.23),
                  LaggedStart(*[FadeIn(d, shift=UP * 0.25) for d in extra_right], lag_ratio=0.18), run_time=2.26)
        finding = label("Larger rise in the accumbens", 0, 3.31, GOLD, 34)
        self.at("That's what researchers")
        self.play(FadeIn(finding), run_time=0.56)
        self.at("given drugs such")
        alcohol = dose("Alcohol", -4.82, 0.22)
        cocaine = dose("Cocaine", 4.18, -1.97)
        self.play(FadeOut(windows.left_head), FadeOut(windows.right_head), run_time=0.22)
        self.play(FadeOut(windows.left_frame), FadeOut(windows.right_frame), FadeOut(left_probe), FadeOut(right_probe), FadeOut(left_gold),
                  FadeOut(right_gold), FadeOut(extra_left), FadeOut(extra_right), FadeOut(finding),
                  FadeOut(left_sample), FadeOut(right_sample), run_time=0.64)
        self.at("such as alcohol")
        self.play(FadeIn(alcohol), run_time=0.53)
        self.at("or cocaine")
        self.play(FadeIn(cocaine), run_time=0.55)
        self.at("Alcohol changes", lead=0.84)
        self.play(FadeOut(cocaine), run_time=0.39)
        backtrack = reward_path().reverse_direction()
        locator = Circle(radius=0.71, stroke_color=BLUE, stroke_width=19,
                         fill_color=BLUE, fill_opacity=0.24).move_to(ACCUMBENS)
        self.play(MoveAlongPath(locator, backtrack), run_time=1.16)
        firing = VGroup(ripple(VTA + point(-0.2, 0.17), 0.76, direction=1.48, width=29),
                        ripple(VTA + point(-0.2, 0.17), 1.17, direction=1.48, width=29))
        self.at("neurons fire")
        self.play(LaggedStart(*[Create(front) for front in firing], lag_ratio=0.4), run_time=1.29)
        self.at("in the midbrain")
        self.play(firing.animate.scale(1.32, about_point=VTA).set_stroke(width=22), run_time=0.75)
        self.at("Cocaine slows clean", lead=0.95)
        self.play(*map(FadeOut, [alcohol, locator, firing, route]), run_time=0.39)
        cells, slot = junction(), pickup_slot()
        self.play(ReplacementTransform(anatomy, cells), run_time=0.57)
        cocaine_close = dose("Cocaine", -4.12, 1.47)
        self.play(FadeIn(slot), FadeIn(cocaine_close), run_time=0.43)
        plug = blocker().move_to(point(-2.37, 0.03))
        self.play(FadeIn(plug), run_time=0.28)
        self.play(plug.animate.move_to(point(-1.09, 0.03)), run_time=0.69)
        cloud = lingerers()
        self.play(FadeIn(cloud, shift=RIGHT * 0.48), run_time=0.59)
        self.at("The probe catches", lead=0.35)
        self.play(*map(FadeOut, [cocaine_close, slot, plug, cloud]), run_time=0.32)
        self.play(ReplacementTransform(cells, rat()), run_time=0.70)
        route = circuit()
        self.play(Create(route[0]), FadeIn(route[1]), FadeIn(route[2]), FadeIn(right_probe), run_time=0.74)
        self.play(FadeIn(accumulated(), shift=RIGHT * 0.26), run_time=0.65)
        self.finish()


class S09RewardLearning(SpokenScene):
    def construct(self):
        previous_rat, anatomy = rat(), brain()
        wall, route = room(), circuit()
        _, _, right_probe, _, _ = probe_comparison()
        cloud = accumulated()
        self.add(previous_rat, route, right_probe, cloud, schematic())
        self.at("The shared pathway")
        self.play(FadeOut(right_probe), FadeOut(cloud), run_time=0.46)
        self.add(wall.set_z_index(-2))
        self.play(ReplacementTransform(previous_rat, anatomy), run_time=0.86)
        frame, door = doorway()
        self.play(FadeIn(frame), FadeIn(door), run_time=0.61)
        self.play(burst(route[0], 1.43))
        self.at("unexpected treat", lead=0.62)
        _, opened = doorway(opened=True)
        self.play(Transform(door, opened), run_time=0.53)
        sweet = treat().scale(0.75).move_to(point(-5.12, 0.08)).set_z_index(2)
        self.play(FadeIn(sweet), run_time=0.29)
        self.play(sweet.animate.move_to(point(-3.94, -0.08)), run_time=0.78)
        self.at("beats expectations")
        self.play(FadeOut(frame), FadeOut(door), run_time=0.47)
        expected = RoundedRectangle(width=2.62, height=1.07, corner_radius=0.16, stroke_color=VIOLET,
                                    stroke_width=2.4).move_to(point(-4.86, 0.91))
        actual = expected.copy().move_to(point(-4.86, -1.02))
        self.play(Create(expected), Create(actual), sweet.animate.scale(0.77).move_to(actual), run_time=0.91)
        expected_name = label("Expected outcome", -4.60, 1.77, VIOLET, 28)
        actual_name = label("Actual outcome", -4.86, -1.86, VIOLET, 28)
        self.play(FadeIn(expected_name), FadeIn(actual_name), run_time=0.49)
        self.at("Many brief dopamine bursts")
        self.play(burst(route[0], 2.66))
        self.at("gap between outcome", lead=0.12)
        gap_top = expected.get_bottom() + point(-0.32, -0.13)
        gap_bottom = actual.get_top() + point(-0.32, 0.13)
        cap = Line(LEFT * 0.12, RIGHT * 0.12, color=GOLD, stroke_width=3)
        gap = VGroup(Line(gap_top, gap_bottom, color=GOLD, stroke_width=3),
                     cap.copy().move_to(gap_top), cap.move_to(gap_bottom))
        gap_name = T("Gap", size=28, color=GOLD).next_to(gap, RIGHT, buff=0.17)
        self.play(Create(gap), FadeIn(gap_name), run_time=1.1)
        self.at("reward prediction error")
        error = label("Reward prediction error", 0.0, 3.33, GOLD, 36)
        self.play(FadeIn(error), actual.animate.set_fill("#4D3A6C", opacity=0.76), run_time=0.95)
        self.at("The mismatch can update")
        self.play(FadeOut(gap), FadeOut(gap_name), run_time=0.41)
        expected_treat = treat(filled=False).scale(0.71).move_to(expected)
        self.at("what the brain expects", lead=0.62)
        self.play(expected.animate.set_fill("#4D3A6C", opacity=0.92),
                  GrowFromCenter(expected_treat), run_time=1.42)
        self.play(*map(FadeOut, [expected, actual, sweet, expected_name, actual_name, error,
                                 expected_treat]), run_time=0.52)
        self.at("A cue can grab", lead=0.42)
        frame, door = doorway()
        self.play(FadeIn(frame), FadeIn(door), run_time=0.48)
        self.play(Transform(door, opened), run_time=0.68)
        paired = treat().scale(0.69).move_to(point(-4.10, -0.1))
        self.play(FadeIn(paired, shift=LEFT * 0.42), run_time=0.61)
        self.at("by predicting a reward")
        self.play(FadeOut(paired), run_time=0.39)
        self.play(frame.animate.set_stroke(width=9), run_time=0.65)
        self.finish()


def imaging_signal(width, opacity):
    return VGroup(*[ripple(point(-0.51 + step, -0.08), radius=1.49, color=GOLD, width=width)
                    .set_stroke(opacity=opacity) for step in (0, 0.72, 1.44)])


class S10HumanEvidence(SpokenScene):
    def construct(self):
        anatomy = brain()
        self.add(anatomy, schematic())
        self.at("In people brain scans")
        scan = label("Human brain imaging", 0, 3.33, size=38)
        self.play(FadeIn(scan), run_time=0.62)
        healthy_name = label("Healthy", -1.45, -2.98, size=30)
        healthy = imaging_signal(33, 0.86).scale(0.82).move_to(point(healthy_name.get_x(), 0.4))
        self.play(FadeIn(healthy), FadeIn(healthy_name), run_time=0.91)
        self.at("weaker dopamine signaling", lead=0.09)
        alcohol_findings = label("Stimulants and alcohol", 2.32, -2.98, size=30)
        weak = imaging_signal(13, 0.61).scale(0.82).move_to(point(alcohol_findings.get_x(), 0.4))
        self.play(Create(weak), run_time=1.21)
        self.at("stimulant and alcohol")
        self.play(FadeIn(alcohol_findings), run_time=0.58)
        self.at("Findings in opioid")
        self.play(*map(FadeOut, [healthy, healthy_name, weak, alcohol_findings]), run_time=0.55)
        variable = imaging_signal(28, 0.86)
        both_variable = label("Opioids and cannabis", 0.02, -2.98, size=33)
        self.play(FadeIn(both_variable), FadeIn(variable), run_time=0.74)
        self.at("vary more")
        mixed = variable.copy()
        for front, strength, opacity in zip(mixed, (9, 43, 20), (0.41, 0.96, 0.75)):
            front.set_stroke(width=strength, opacity=opacity)
        mixed[0].scale(0.68).shift(LEFT * 0.32)
        mixed[2].scale(0.83).shift(RIGHT * 0.28)
        self.play(Transform(variable, mixed), run_time=1.27)
        self.at("The rat studies")
        self.play(FadeOut(scan), FadeOut(variable), FadeOut(both_variable), run_time=0.49)
        rat_head = rat()
        self.play(ReplacementTransform(anatomy, rat_head), run_time=1.03)
        route = reward_path()
        source, target = node(VTA), node(ACCUMBENS)
        self.at("the shared urge")
        self.play(GrowFromCenter(source), GrowFromCenter(target), run_time=0.74)
        self.at("Alcohol and cocaine")
        alcohol, cocaine, toward_vta, toward_accumbens = entry_sites()
        self.play(FadeIn(alcohol, shift=LEFT * 0.58), run_time=0.58)
        self.play(FadeIn(cocaine, shift=DOWN * 0.34), run_time=0.57)
        self.at("at different sites")
        self.play(GrowArrow(toward_vta), run_time=0.57)
        self.play(GrowArrow(toward_accumbens), run_time=0.57)
        self.at("reach a circuit")
        self.play(Create(route), run_time=0.76)
        self.play(*map(FadeOut, [alcohol, cocaine, toward_vta, toward_accumbens]), run_time=0.42)
        self.at("teach what to pursue")
        frame, door = doorway(opened=True)
        self.play(FadeIn(frame), FadeIn(door), burst(route, 1.28), run_time=1.28)
        self.finish()


class S11End(EndCard):
    LINE = "In rats, different drugs can raise dopamine in one reward circuit."
