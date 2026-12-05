"""When Experience Shapes Learning.

Colour map (shared developmental stage): TEXT for the profile and age rail,
TEAL for nervous tissue and signals, GOLD for experience, BLUE for evidence.
The anatomy, age spacing, signals and wiring are schematic. The study result
markers use the narrated ages. No behavioural or tissue-volume curves are plotted.
"""

import os

from bp_parts import *
from bp_style import EndCard


RAIL_Y = -2.75
INFANCY = -5.0
CHILDHOOD = -3.5
ADULTHOOD = 5.1
PREDICT = "Can practice restore the distinction?"
TISSUE = "#23444D"
INNER_TISSUE = "#32616A"
MYELIN = "#93D6D8"


def point(x, y):
    return np.array([x, y, 0.0])


def path(points, color=TEAL, width=4, fill=0.0, smooth=True):
    """Illustration contour or route through hand-placed anatomical landmarks."""
    shape = VMobject(stroke_color=color, stroke_width=width, fill_color=color, fill_opacity=fill)
    method = shape.set_points_smoothly if smooth else shape.set_points_as_corners
    return method([point(*p) for p in points])


def label(text, x, y, color=TEXT, size=34, max_w=5.0):
    return fit_text(text, size=size, min_size=28, max_w=max_w, color=color).move_to(point(x, y))


def evidence(text, x, y, color=BLUE, size=34, opacity=0.34):
    result = boxed_label(text, color=color, size=size, pad=0.27, fill_opacity=opacity)
    result.label.set_color(TEXT)
    return result.move_to(point(x, y))


def schematic():
    return scope_tag(size=28, color=TEXT)


def brain_tissue(center, width=3.65):
    shape = path([
        (-1.88, -0.15), (-1.80, 0.47), (-1.38, 0.95), (-0.80, 1.13),
        (-0.22, 1.22), (0.38, 1.13), (0.93, 0.93), (1.47, 0.59),
        (1.77, 0.09), (1.64, -0.36), (1.40, -0.64), (0.76, -0.79),
        (0.25, -0.91), (-0.31, -0.79), (-0.86, -0.73), (-1.53, -0.59),
        (-1.88, -0.15),
    ], width=3.3)
    return shape.set_fill(TISSUE, opacity=1).set_width(width).move_to(center)


# Cubic segments keep the nose, mouth and jaw readable while the two ages morph.
INFANT_OUTLINE = [
    (-3.92, 0.48), (-4.21, 1.05), (-3.93, 1.96), (-3.07, 2.37),
    (-2.21, 2.79), (-0.45, 2.77), (0.62, 1.99),
    (1.82, 1.10), (1.67, -0.04), (1.14, -0.64),
    (0.83, -1.02), (0.63, -1.25), (0.86, -1.58),
    (1.27, -1.67), (1.73, -1.88), (1.96, -2.21),
    (0.53, -2.21), (-1.02, -2.21), (-2.93, -2.21),
    (-2.89, -1.86), (-2.34, -1.59), (-2.46, -1.24),
    (-3.00, -1.30), (-3.45, -1.18), (-3.61, -0.91),
    (-3.70, -0.75), (-3.58, -0.68), (-3.66, -0.61),
    (-3.86, -0.52), (-3.69, -0.38), (-3.75, -0.28),
    (-4.02, -0.23), (-4.20, -0.13), (-4.16, -0.02),
    (-4.10, 0.12), (-3.90, 0.29), (-3.92, 0.48),
]
ADULT_OUTLINE = [
    (-4.02, 0.65), (-4.15, 1.26), (-3.96, 2.10), (-3.25, 2.44),
    (-2.30, 2.88), (-0.53, 2.76), (0.53, 2.06),
    (1.68, 1.30), (1.65, 0.11), (1.11, -0.62),
    (0.76, -1.07), (0.56, -1.29), (0.73, -1.59),
    (1.18, -1.75), (1.78, -1.91), (2.12, -2.21),
    (0.52, -2.21), (-1.12, -2.21), (-3.15, -2.21),
    (-3.05, -1.81), (-2.31, -1.74), (-2.36, -1.30),
    (-2.91, -1.32), (-3.45, -1.32), (-3.66, -0.99),
    (-3.76, -0.83), (-3.64, -0.74), (-3.74, -0.67),
    (-3.98, -0.61), (-3.77, -0.47), (-3.85, -0.35),
    (-4.16, -0.35), (-4.45, -0.21), (-4.40, -0.08),
    (-4.34, 0.12), (-4.05, 0.39), (-4.02, 0.65),
]


def profile(age="infant", show_brain=True):
    """Shared profile, always presented at the same size and place on the rail."""
    infant, adult = np.array(INFANT_OUTLINE), np.array(ADULT_OUTLINE)
    maturity = {"infant": 0.0, "child": 0.38, "adult": 1.0}[age]
    contour = (1 - maturity) * infant + maturity * adult
    contour[:, 0] *= 0.92 + 0.08 * maturity
    contour[:, 1] = -2.21 + (contour[:, 1] + 2.21) * (0.975 + 0.025 * maturity)
    outline = VMobject(stroke_color=TEXT, stroke_width=3.2, fill_color=TEXT, fill_opacity=0.22)
    outline.start_new_path(point(*contour[0]))
    for a, b, c in contour[1:].reshape(-1, 3, 2):
        outline.add_cubic_bezier_curve_to(point(*a), point(*b), point(*c))
    brain = brain_tissue(point(-1.45, 1.28))
    if not show_brain:
        brain.set_opacity(0)
    ear = path([(0.25, -0.13), (0.52, -0.20), (0.76, 0.13), (0.73, 0.44),
                (0.48, 0.52), (0.24, 0.34), (0.46, 0.23)], TEXT, 2.8)
    eye = path([(-3.75, 0.55), (-3.58, 0.60), (-3.37, 0.56)], TEXT, 2.6)
    eye.shift(RIGHT * (0.32 * (1 - maturity)))
    head = VGroup(outline, brain, ear, eye)
    head.brain = brain
    return head


def rail(left="Infancy", right="Adulthood", y=RAIL_Y, right_x=3.10):
    line = Line(point(-5.65, y), point(5.65, y), color=TEXT, stroke_width=3)
    ends = VGroup(*(Line(point(x, y - 0.10), point(x, y + 0.10), color=TEXT, stroke_width=3)
                    for x in (-5.65, 5.65)))
    labels = VGroup(label(left, -4.75, y - 0.52, size=28), label(right, right_x, y - 0.52, size=28))
    return VGroup(line, ends, labels)


def cursor(x, y=RAIL_Y):
    return Dot(point(x, y), color=TEXT, radius=0.104, stroke_color=BG, stroke_width=2)


def sound_pair(near=False):
    """Two repeated inputs with distinct line patterns, aimed at the ear."""
    origin = 1.37 if near else 4.13
    circle = Circle(radius=0.49, stroke_color=GOLD, stroke_width=3,
                    fill_color=GOLD, fill_opacity=0.72)
    tick = Line(point(-0.18, 0), point(0.18, 0), color=BG, stroke_width=4.5)
    pair = VGroup(
        VGroup(circle.copy(), tick.copy().rotate(PI / 2)),
        VGroup(circle, VGroup(tick.copy().shift(UP * 0.07), tick.copy().shift(DOWN * 0.07))),
    )
    pair[0].move_to(point(origin, 0.56))
    pair[1].move_to(point(origin + 0.94, -0.37))
    return pair


def responses(distinct):
    signals = VGroup()
    identical = [(-0.36, -0.10), (-0.19, -0.10), (-0.07, 0.21),
                 (0.09, -0.10), (0.36, -0.10)]
    contrast = [(-0.36, 0.03), (-0.22, 0.03), (-0.22, -0.21),
                (-0.05, -0.21), (-0.05, 0.21), (0.14, 0.21), (0.14, 0.03), (0.36, 0.03)]
    for i, x in enumerate((-2.30, -0.91)):
        # These are schematic response symbols, with no axes or measured amplitude.
        marks = contrast if distinct and i else identical
        shape = RoundedRectangle(width=1.22, height=0.83, corner_radius=0.20,
                                 stroke_color=MYELIN, stroke_width=2.8,
                                 fill_color=MYELIN, fill_opacity=0.73).move_to(point(x, 1.28))
        trace = path([(x + dx, 1.28 + dy) for dx, dy in marks], TISSUE, 5.0, smooth=False)
        signals.add(VGroup(shape, trace))
    return signals


def predict_card():
    return question_card(PREDICT, y=2.18, color=TEXT, size=42, left=2.05, max_w=4.25)


def predict_stage():
    return VGroup(profile("adult"), rail(), cursor(ADULTHOOD), schematic(), sound_pair(True))


def circuit():
    """Magnified branch network, laid out within the same brain slice."""
    slice_ = brain_tissue(point(-0.42, 0.33), width=9.4)
    soma = path([(-3.88, -0.16), (-3.42, 0.66), (-2.61, 0.72), (-1.91, 0.10),
                 (-2.59, -0.60), (-3.37, -0.68), (-3.88, -0.16)], width=6, fill=0.71)
    incoming = VGroup(
        path([(-4.38, 1.02), (-3.78, 0.74), (-3.43, 0.36)]),
        path([(-4.53, -0.87), (-3.93, -0.60), (-3.55, -0.33)]),
    )
    call = path([(-2.16, 0.09), (-1.53, 0.18), (-0.85, 0.53), (-0.19, 0.56)], width=12)
    onward = path([(0.21, 0.56), (0.87, 0.41), (1.48, 0.24), (2.32, 0.23)], width=12)
    contact = VGroup(Dot(point(-0.16, 0.56), radius=0.155, color=TEAL),
                     Dot(point(0.19, 0.56), radius=0.142, color=TEAL))
    retained = VGroup(path([(0.92, 0.38), (1.32, 0.86), (2.02, 1.06)]),
                      path([(1.58, 0.24), (1.94, -0.30), (2.61, -0.49)]))
    return slice_, VGroup(incoming, soma), VGroup(call, contact, onward, retained)


def spare_branches():
    return VGroup(
        path([(-2.86, 0.47), (-2.55, 1.05), (-1.89, 1.70), (-1.15, 1.96)], MYELIN, width=19),
        path([(-1.62, 0.15), (-1.15, -0.53), (-0.62, -0.91), (0.03, -1.05)], MYELIN, width=19),
        path([(0.46, 0.51), (0.81, 1.30), (1.43, 1.73), (2.23, 1.79)], MYELIN, width=19),
    )


def signal(at):
    return Dot(at, radius=0.21, color=MYELIN, stroke_color=TEAL, stroke_width=3)


def axon_view():
    # The same tissue is cropped around a single long projection.
    slice_ = brain_tissue(point(-0.12, 0.54), width=10.8)
    soma = path([(-4.72, 0.08), (-4.20, 0.86), (-3.53, 1.05), (-2.83, 0.49),
                 (-2.62, 0.14), (-3.17, -0.21), (-3.73, -0.68), (-4.36, -0.45),
                 (-4.72, 0.08)], width=7, fill=0.68)
    branches = VGroup(
        path([(-4.32, 0.68), (-4.50, 1.18), (-4.81, 1.45)], width=5),
        path([(-4.61, 0.30), (-5.01, 0.62), (-5.36, 0.61)], width=5),
        path([(-4.42, -0.30), (-4.75, -0.71), (-5.05, -0.84)], width=5),
        path([(-3.75, -0.65), (-3.77, -1.03), (-4.13, -1.37)], width=5),
    )
    axon = Line(point(-2.66, 0.15), point(4.90, 0.15), color=TEAL, stroke_width=17)
    endings = VGroup(path([(4.72, 0.15), (5.03, 0.39), (5.11, 0.74)], width=5),
                     path([(4.72, 0.15), (4.98, -0.08), (5.13, -0.43)], width=5))
    return slice_, VGroup(soma, branches), axon, endings


def sleeves(xs, y, width, height, opacity=0.63):
    return VGroup(*(RoundedRectangle(width=width, height=height, corner_radius=height * 0.38,
                                     stroke_color=MYELIN, stroke_width=2.4,
                                     fill_color=MYELIN, fill_opacity=opacity).move_to(point(x, y))
                    for x in xs))


def wrapped_axon(opacity=0.63):
    return sleeves([-1.68, -0.04, 1.60, 3.24, 4.43], 0.15, 1.14, 0.81, opacity)


def scan_slice():
    return brain_tissue(point(-1.65, 0.53), width=7.35)


def inside_profile(tissue, region, outline):
    origin = tissue.get_center()
    target = point(-1.45, 1.28)
    return tuple(part.copy().scale(0.50, about_point=origin).shift(target - origin)
                 for part in (tissue, region, outline))


def white_matter():
    region = path([(-3.53, 0.17), (-3.19, 0.77), (-2.33, 1.27), (-1.24, 1.32),
                   (-0.30, 1.10), (0.44, 0.65), (0.51, 0.16), (-0.08, -0.36),
                   (-0.84, -0.46), (-1.29, -0.99), (-1.67, -0.94), (-1.50, -0.35),
                   (-2.28, -0.43), (-3.17, -0.26), (-3.53, 0.17)], TEAL, 3.0)
    return region.set_fill(INNER_TISSUE, opacity=1)


def bundle():
    rows = VGroup()
    for x, y, n in [(-1.99, 0.18, 3), (-1.60, 0.53, 3), (-1.25, 0.88, 2)]:
        positions = [x + (i - (n - 1) / 2) * 0.61 for i in range(n)]
        line = Line(point(positions[0] - 0.35, y), point(positions[-1] + 0.35, y),
                    color=TEAL, stroke_width=4)
        rows.add(VGroup(line, sleeves(positions, y, 0.41, 0.21)))
    return rows.scale(1.28).shift(RIGHT * 0.36)


def bracket(lo, hi, y, color=TEXT, width=4):
    return path([(lo, y + 0.16), (lo, y), (hi, y), (hi, y + 0.16)], color, width, smooth=False)


def sensitive_interval():
    """A qualitative interval with a soft end, without a threshold or time units."""
    start, end = -5.18, 4.53
    edges = np.linspace(start, end, 60)
    pieces = VGroup()
    for a, b in zip(edges[:-1], edges[1:]):
        fraction = (a - start) / (end - start)
        opacity = 0.95 * (1 - fraction) ** 1.45
        color = interpolate_color(ManimColor(BG), ManimColor(TEXT), opacity)
        pieces.add(Line(point(a, -2.44), point(b + 0.034, -2.44), stroke_width=17,
                        stroke_color=color))
    return pieces


def critical_interval():
    return RoundedRectangle(width=2.27, height=0.44, corner_radius=0.08,
                            stroke_color=TEXT, stroke_width=3.1,
                            fill_color=TEXT, fill_opacity=0.60).move_to(point(-4.085, -2.61))


def input_disc():
    return Circle(radius=0.59, color=GOLD, stroke_width=3.6,
                  fill_color=GOLD, fill_opacity=0.74).move_to(point(4.47, 0.44))


def window_circuit():
    """Simple pathway within the profile for the two independent timing examples."""
    return VGroup(
        path([(-2.94, 0.99), (-2.57, 1.12), (-2.28, 1.35)], TEAL, 8.5),
        path([(-2.94, 1.58), (-2.55, 1.54), (-2.28, 1.35)], TEAL, 8.5),
        Dot(point(-2.27, 1.35), radius=0.17, color=TEAL),
        Dot(point(-0.38, 1.34), radius=0.17, color=TEAL),
        path([(-0.38, 1.34), (-0.08, 1.57), (0.01, 1.73)], TEAL, 8.5),
        path([(-0.38, 1.34), (-0.14, 1.09), (0.00, 1.05)], TEAL, 8.5),
    )


def window_route(reach):
    route = path([(-2.27, 1.35), (-1.85, 1.53), (-1.32, 1.16), (-0.90, 1.23),
                  (-0.38, 1.34)], MYELIN, 21)
    return route.copy().pointwise_become_partial(route, 0, reach)


def caregiver_hand():
    outline = path([
        (-1.41, -0.36), (-0.96, -0.31), (-0.54, -0.40), (-0.15, -0.49),
        (0.29, -0.35), (1.04, 0.02), (1.37, 0.28), (1.23, 0.43),
        (0.89, 0.30), (0.43, 0.15), (0.19, 0.19), (0.50, 0.38),
        (0.42, 0.57), (0.11, 0.55), (-0.31, 0.47), (-0.70, 0.27),
        (-1.04, 0.13), (-1.41, 0.16), (-1.41, -0.36),
    ], GOLD, 3.8, fill=0.74)
    return outline


def care_panels():
    return TwoPanel("Foster care", "Care as usual", colors=(TEXT, TEXT),
                    top=2.56, bottom=-1.73, gap=0.62, width=12.35, size=33)


def care_child(panels, side):
    center, _, _ = panels.area(side)
    return profile("child", show_brain=False).set_height(3.05).move_to(center + LEFT * 0.45)


class S00Hook(SpokenScene):
    def construct(self):
        head, age = profile(), cursor(INFANCY)
        question = question_card("Can learning windows close?", y=2.21, color=TEXT,
                                 size=46, left=2.05, max_w=4.3)
        sounds = sound_pair()
        self.add(head, rail(), age, schematic(), question, sounds)
        self.at("age changes")
        self.play(Transform(sounds, sound_pair(True)), run_time=3.2, rate_func=linear)
        self.at("can learning windows")
        self.play(FadeOut(sounds), run_time=0.55)
        self.at("picture an infant")
        self.play(Transform(head, profile("adult")), age.animate.move_to(cursor(ADULTHOOD)),
                  run_time=2.05)
        self.at("the same two")
        sounds = sound_pair()
        self.add(sounds)
        self.play(Transform(sounds, sound_pair(True)), run_time=2.65, rate_func=linear)
        self.at("could both learn")
        self.finish()


class S01Title(TitleCard):
    LESSON = "Brain Development and Sensitive Periods Across Behavior"
    TITLE = "When Experience Shapes Learning"

    def construct(self):
        head, age = profile("adult"), cursor(ADULTHOOD)
        title = T(self.TITLE, size=49, font=TITLE_FONT).move_to(point(0, 3.18))
        self.add(head, rail(), age, schematic(), title)
        self.play(age.animate.move_to(cursor(INFANCY)), Transform(head, profile()), run_time=1.3)
        brain = head.brain.copy()
        self.add(brain)
        self.play(FadeOut(head), Transform(brain, brain_tissue(point(-0.42, 0.33), width=7.0)),
                  run_time=0.7)


class S02Pruning(SpokenScene):
    def construct(self):
        tissue, cell, active = circuit()
        inset = brain_tissue(point(-0.42, 0.33), width=7.0)
        age = cursor(INFANCY)
        self.add(rail(), age, schematic(), inset)
        self.at("start with the")
        self.play(Transform(inset, tissue), Create(cell), Create(active), run_time=1.35)
        outgoing, contacts, onward, retained = active
        incoming_signal = signal(outgoing.get_start())
        self.add(incoming_signal)
        self.at("brain cells pass", lead=-0.1)
        self.play(MoveAlongPath(incoming_signal, outgoing),
                  outgoing.animate.set_stroke(MYELIN, width=20), run_time=1.42, rate_func=linear)
        self.at("called synapses")
        synapse = place_label(T("Synapse", 36, TEXT), contacts, dirs=(UP,), buff=0.75)
        magnified = VGroup(*(Dot(point(x, 0.56), radius=0.46, color=MYELIN,
                                  stroke_color=TEAL, stroke_width=3)
                             for x in (-0.52, 0.53)))
        self.play(FadeIn(synapse, rate_func=squish_rate_func(smooth, 0, 0.55)),
                  Transform(contacts, magnified), run_time=0.71)
        self.at("the young brain")
        self.play(FadeOut(synapse), FadeOut(incoming_signal),
                  outgoing.animate.set_stroke(TEAL, width=12),
                  Transform(contacts, circuit()[2][1]), run_time=0.40)
        spares = spare_branches()
        self.play(LaggedStart(*(Create(branch) for branch in spares), lag_ratio=0.38),
                  run_time=2.2)
        self.at("during synaptic pruning")
        pruning = label("Synaptic pruning", 0.0, 3.51)
        self.play(FadeIn(pruning), run_time=0.38)
        self.at("some weak or")
        self.play(LaggedStart(*(Uncreate(branch) for branch in spares), lag_ratio=0.38),
                  age.animate.move_to(cursor(CHILDHOOD)), run_time=2.65)
        self.at("active pathways remain")
        through = signal(onward.get_start())
        self.add(through)
        self.play(MoveAlongPath(through, onward), onward.animate.set_stroke(MYELIN, width=32),
                  run_time=1.85, rate_func=linear)
        self.at("that changes the", lead=0.05)
        branch_signal = signal(retained[1].get_start())
        self.remove(through)
        self.add(branch_signal)
        self.play(MoveAlongPath(branch_signal, retained[1]),
                  retained[1].animate.set_stroke(MYELIN, width=34),
                  retained[0].animate.set_stroke(MYELIN, width=26), run_time=1.65, rate_func=linear)
        self.play(FadeOut(branch_signal), FadeOut(pruning), onward.animate.set_stroke(TEAL, width=12),
                  retained.animate.set_stroke(TEAL, width=4), run_time=0.4)
        self.finish()


class S03Myelination(SpokenScene):
    def construct(self):
        tissue, cell, active = circuit()
        age = cursor(CHILDHOOD)
        self.add(rail(), age, schematic(), tissue, cell, active)
        wide, body, axon, tips = axon_view()
        self.at("for long -range")
        self.play(Transform(tissue, wide), Transform(cell, body), FadeOut(active),
                  GrowFromPoint(axon, axon.get_start()), FadeIn(tips), run_time=1.5)
        first = signal(axon.get_start())
        self.add(first)
        self.play(first.animate.move_to(axon.point_from_proportion(0.30)),
                  axon.animate.set_stroke(interpolate_color(ManimColor(TEAL), ManimColor(MYELIN), 0.52),
                                          width=22), run_time=1.55, rate_func=linear)
        self.at("an axon is")
        axon_label = label("Axon", 0.0, 1.15, size=37)
        self.play(FadeIn(axon_label), run_time=0.38)
        self.at("extension that carries")
        self.play(first.animate.move_to(axon.get_end()), axon.animate.set_stroke(MYELIN, width=30),
                  run_time=2.65, rate_func=linear)
        self.play(FadeOut(first), axon.animate.set_stroke(TEAL, width=17), run_time=0.35)
        self.at("as insulation wraps", lead=0.55)
        wraps = wrapped_axon()
        self.play(LaggedStart(*(GrowFromCenter(sleeve) for sleeve in wraps), lag_ratio=0.30),
                  run_time=2.25)
        self.at("signals travel faster")
        second = signal(axon.get_start())
        self.add(second)
        self.play(MoveAlongPath(second, axon), axon.animate.set_stroke(MYELIN, width=26),
                  run_time=1.6, rate_func=linear)
        self.play(FadeOut(second), axon.animate.set_stroke(TEAL, width=17), run_time=0.40)
        self.at("wrapping is called", lead=-0.35)
        self.play(swap(axon_label, label("Myelination", 0.0, 1.15, size=37)),
                  wraps.animate.set_fill(MYELIN, opacity=0.86), run_time=0.86)
        self.finish()


class S04BrainScans(SpokenScene):
    def construct(self):
        tissue, cell, axon, tips = axon_view()
        age = cursor(CHILDHOOD)
        wraps = wrapped_axon(opacity=0.86)
        slice_ = scan_slice()
        region, axons = white_matter(), bundle()
        label_myelin = label("Myelination", 0.0, 1.15, size=37)
        self.add(rail(), age, schematic(), tissue, cell, axon, tips, wraps, label_myelin)
        self.at("structural brain scans")
        self.play(FadeOut(label_myelin), FadeOut(cell), FadeOut(tips), FadeOut(axon),
                  FadeOut(wraps), Transform(tissue, slice_), run_time=0.80)
        self.play(FadeIn(region), run_time=0.55)
        self.at("track tissue thickness")
        thickness = bracket(-1.05, -0.06, 0.9, BLUE, width=8).rotate(PI / 2).move_to(point(0.46, 2.30))
        self.play(Create(thickness), run_time=0.8)
        self.at("thickness and volume")
        self.play(FadeOut(thickness), LaggedStart(*(FadeIn(row) for row in axons), lag_ratio=0.27),
                  run_time=1.25)
        self.at("white matter made")
        matter = label("White matter", 3.75, 1.25, size=37)
        self.play(FadeIn(matter), run_time=0.38)
        self.at("of insulated axons")
        self.play(Indicate(axons, color=MYELIN, scale_factor=1.05), run_time=1.35)
        self.at("keeps growing into")
        volume_outline = region.copy().set_fill(BLUE, opacity=0.14).set_stroke(BLUE, 7).scale(1.055)
        vol = label("White matter\nvolume", 3.98, 1.52, BLUE, 34)
        self.add(volume_outline.set_opacity(0))
        self.bring_to_front(axons)
        self.play(swap(matter, vol), volume_outline.animate.set_fill(BLUE, opacity=0.14)
                  .set_stroke(BLUE, width=7, opacity=1), run_time=0.82)
        self.play(volume_outline.animate.scale(1.16), region.animate.scale(1.10),
                  age.animate.move_to(cursor(ADULTHOOD)), run_time=1.65)
        self.at("its exact peak")
        debated = evidence("Peak age debated", 4.28, 0.33, TEXT, 29, opacity=0.21)
        self.play(FadeIn(debated), run_time=0.52)
        self.at("a scan measures")
        self.play(FadeOut(debated), run_time=0.42)
        self.at("measures whole tissues", lead=-0.14)
        self.play(FadeOut(axons), volume_outline.animate.set_fill(BLUE, opacity=0.30), run_time=1.00)
        self.at("so it cannot")
        whole = label("Whole tissue", 3.74, 0.57, TEXT, 29)
        self.play(FadeIn(whole), run_time=0.60)
        self.at("connections pruned")
        head = profile("adult", show_brain=False)
        self.add(head.set_opacity(0))
        self.bring_to_front(tissue, region, volume_outline)
        outer = profile("adult", show_brain=False)
        targets = inside_profile(tissue, region, volume_outline)
        self.play(Transform(head, outer), *(Transform(part, target) for part, target in
                  zip((tissue, region, volume_outline), targets)), run_time=2.24)
        self.finish()


def group_overlap():
    return VGroup(*(Ellipse(width=2.65, height=1.55, stroke_color=BLUE, stroke_width=4.4,
                            fill_color=BLUE, fill_opacity=0.40).move_to(point(x, 0.16))
                    for x in (3.00, 4.42)))


def behavior_rail():
    return rail("Adolescence", "Young adulthood", right_x=2.65)


class S05Behavior(SpokenScene):
    def construct(self):
        head = profile("adult", show_brain=False)
        slice_ = scan_slice()
        region = white_matter()
        outline = region.copy().set_fill(BLUE, opacity=0.30).set_stroke(BLUE, 7).scale(1.055 * 1.16)
        region.scale(1.10)
        slice_, region, outline = inside_profile(slice_, region, outline)
        old_rail, age = rail(), cursor(ADULTHOOD)
        tag = schematic()
        vol = label("White matter\nvolume", 3.98, 1.52, BLUE, 34)
        whole = label("Whole tissue", 3.74, 0.57, TEXT, 29)
        self.add(head, old_rail, age, tag, slice_, region, outline, vol, whole)
        self.at("behavior also changes")
        self.play(FadeOut(vol), FadeOut(whole), FadeOut(outline), FadeOut(region), run_time=0.63)
        self.play(FadeOut(slice_), Transform(head, profile("adult")), FadeOut(old_rail[2]), FadeOut(tag),
                  age.animate.move_to(cursor(-4.35)), run_time=1.53)
        self.play(FadeIn(behavior_rail()[2]), FadeIn(schematic().shift(DOWN * 0.18)), run_time=0.45)
        self.at("a study across")
        study = evidence("11 countries", 3.81, 1.32, BLUE, 42, opacity=0.40)
        self.play(FadeIn(study), run_time=0.49)
        self.at("compared different age")
        age_span = RoundedRectangle(width=7.0, height=0.43, corner_radius=0.09,
                                    fill_color=TEXT, fill_opacity=0.29,
                                    stroke_color=TEXT, stroke_width=2.2).move_to(point(-0.85, RAIL_Y))
        self.play(GrowFromEdge(age_span, LEFT), age.animate.move_to(cursor(2.65)), run_time=2.2)
        self.bring_to_front(age)
        self.at("seeking exciting experiences")
        self.play(FadeOut(study), FadeOut(age_span), FadeOut(age), run_time=0.60)
        self.at("peaked around 19")
        peak = VGroup(Line(point(-0.92, RAIL_Y), point(-0.92, -2.41), color=BLUE, stroke_width=4),
                      Dot(point(-0.92, -2.40), radius=0.112, color=BLUE))
        seeking = evidence("Sensation seeking:\naround 19", 3.79, 1.47, BLUE, 33, opacity=0.36)
        self.play(Create(peak), run_time=0.48)
        self.play(FadeIn(seeking), run_time=0.37)
        self.at("self -regulation or")
        plateau = bracket(1.60, 3.79, -2.53, BLUE, width=6)
        reg = evidence("Self-regulation:\nages 23–26", 3.79, -0.19, BLUE, 33, opacity=0.16)
        self.play(Create(plateau), FadeIn(reg), run_time=0.52)
        self.at("leveled off between")
        self.play(reg.box.animate.set_fill(BLUE, opacity=0.42),
                  plateau.animate.set_stroke(width=8), run_time=1.45)
        self.at("these are group")
        self.play(FadeOut(peak), FadeOut(plateau), FadeOut(seeking), FadeOut(reg), run_time=0.62)
        group = label("Group patterns", 3.71, 1.55, BLUE, 39)
        shapes = group_overlap()
        self.play(FadeIn(group), Create(shapes[0]), run_time=0.93)
        self.at("plenty of overlap")
        self.play(Create(shapes[1]), run_time=1.64)
        self.finish()


class S06Windows(SpokenScene):
    def construct(self):
        old_rail = behavior_rail()
        tag = schematic().shift(DOWN * 0.18)
        head = profile("adult")
        group = label("Group patterns", 3.71, 1.55, BLUE, 39)
        shapes = group_overlap()
        self.add(head, old_rail, tag, group, shapes)
        self.at("circuits remodel")
        self.play(FadeOut(group), FadeOut(shapes), FadeOut(old_rail[2]), FadeOut(tag), run_time=0.58)
        age = cursor(ADULTHOOD)
        self.add(age)
        self.play(Transform(head, profile()), age.animate.move_to(cursor(INFANCY)),
                  FadeIn(rail()[2]), FadeIn(schematic()), run_time=1.50)
        wiring = window_circuit()
        self.at("when experience matters")
        self.play(Create(wiring), run_time=1.94)
        self.at("depends on the")
        narrow = critical_interval()
        self.play(GrowFromEdge(narrow, LEFT), run_time=1.54)
        self.bring_to_front(age)
        self.at("a critical period")
        window_name = label("Critical period", 3.85, 1.50, size=40)
        self.play(FadeIn(window_name), run_time=0.44)
        self.at("need specific input")
        disc = input_disc()
        self.add(disc)
        self.play(disc.animate.move_to(point(0.70, 0.43)), age.animate.move_to(cursor(-4.12)),
                  run_time=0.84)
        self.at("for typical wiring")
        full = window_route(1.0)
        self.play(Create(full), FadeOut(disc), run_time=1.35)
        self.at("without it later")
        self.play(FadeOut(full), Transform(head, profile("adult")),
                  age.animate.move_to(cursor(ADULTHOOD)), run_time=0.96)
        disc = input_disc()
        self.add(disc)
        self.play(disc.animate.move_to(point(0.70, 0.43)), run_time=0.60)
        self.at("severely limited")
        limited = window_route(0.19)
        self.play(Create(limited), FadeOut(disc), run_time=0.90)
        self.at("in a sensitive", lead=0.46)
        self.play(FadeOut(narrow), FadeOut(limited), run_time=0.28)
        broad = sensitive_interval()
        self.play(FadeIn(broad), Transform(head, profile()), age.animate.move_to(cursor(INFANCY)),
                  swap(window_name, label("Sensitive period", 3.85, 1.50, size=40)),
                  run_time=0.98)
        self.at("a skill develops")
        disc = input_disc()
        self.add(disc)
        self.play(disc.animate.move_to(point(0.70, 0.43)), age.animate.move_to(cursor(-4.12)),
                  run_time=0.60)
        early = window_route(1)
        self.play(Create(early), FadeOut(disc), run_time=1.27)
        self.at("some later improvement", lead=0.38)
        self.play(FadeOut(early), Transform(head, profile("adult")),
                  age.animate.move_to(cursor(ADULTHOOD)), run_time=0.73)
        disc = input_disc()
        self.add(disc)
        self.play(disc.animate.move_to(point(0.70, 0.43)), run_time=0.61)
        later = window_route(0.68)
        self.play(Create(later), FadeOut(disc), run_time=1.1)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        head, age = profile(), cursor(INFANCY)
        self.add(head, rail(), age, schematic())
        sounds = sound_pair()
        self.add(sounds)
        self.at("consider a speech")
        self.play(Transform(sounds, sound_pair(True)), run_time=2.3)
        self.at("baby rarely hears", lead=-0.48)
        signal_shapes = responses(True)
        self.play(Create(signal_shapes), run_time=1.28)
        self.at("tunes into familiar")
        self.play(FadeOut(sounds), run_time=0.65)
        self.at("that difference can")
        self.play(Transform(signal_shapes, responses(False)), run_time=1.68)
        self.at("could training")
        self.play(FadeOut(signal_shapes), Transform(head, profile("adult")),
                  age.animate.move_to(cursor(ADULTHOOD)), run_time=1.52)
        self.at("help that listener", lead=-0.08)
        sounds = sound_pair()
        self.add(sounds)
        self.play(Transform(sounds, sound_pair(True), rate_func=lambda t: t ** 1.32),
                  FadeIn(predict_card(), rate_func=squish_rate_func(smooth, 0.17, 0.51)), run_time=3.51)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = ManimColor(BG)
        self.add(predict_stage(), predict_card())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S09Speech(SpokenScene):
    def construct(self):
        stage = predict_stage()
        head, _, age, _, sounds = stage
        question = predict_card()
        self.add(*stage, question)
        self.at("yes")
        self.play(FadeOut(question), FadeOut(sounds), run_time=0.23)
        self.at("in one study")
        self.play(Transform(head, profile()), age.animate.move_to(cursor(INFANCY)), run_time=1.9)
        self.at("english learners", lead=1.03)
        sounds = sound_pair()
        exposure = label("Without regular\nexposure", 3.75, 1.74, size=35)
        self.add(sounds)
        self.play(Transform(sounds, sound_pair(True), run_time=1.15), FadeIn(exposure, run_time=0.36))
        self.at("stopped distinguishing")
        signals = responses(False)
        self.play(Create(signals[0]), run_time=0.80)
        self.at("from other languages")
        self.play(Create(signals[1]), run_time=0.80)
        self.at("yet adults can", lead=1.14)
        self.play(FadeOut(exposure), FadeOut(signals[0]), FadeOut(signals[1]), FadeOut(sounds), run_time=0.28)
        self.play(Transform(head, profile("adult")), age.animate.move_to(cursor(ADULTHOOD)),
                  run_time=0.59)
        sounds = sound_pair()
        training = label("Intensive training", 3.75, 1.72, size=35)
        self.add(sounds)
        self.play(Transform(sounds, sound_pair(True), run_time=0.65), FadeIn(training, run_time=0.30))
        self.at("relearn speech distinctions")
        distinct = responses(True)
        self.play(Create(distinct), run_time=1.13)
        self.at("the window for")
        interval = sensitive_interval()
        self.play(FadeIn(interval), run_time=1.32)
        self.at("for later learning")
        self.play(distinct.animate.scale(1.14).shift(DOWN * 0.10), run_time=1.12)
        self.finish()


def assignment_paths():
    return VGroup(*(path([(0.0, -2.75), (x * 0.38, -2.75), (x, -2.14), (x, -1.75)],
                         TEXT, 3.4, smooth=False)
                    for x in (-3.24, 3.24)))


def care_comparison():
    return evidence("Higher foster-care scores", 0.0, 3.27, BLUE, 36, opacity=0.37)


def panel_hand(panels):
    center, _, _ = panels.area("left")
    return caregiver_hand().scale(0.71).move_to(center + point(1.48, -0.56))


class S10Care(SpokenScene):
    def construct(self):
        head, age = profile("adult"), cursor(ADULTHOOD)
        development = rail()
        sounds = sound_pair(True)
        distinct, interval = responses(True).scale(1.14).shift(DOWN * 0.10), sensitive_interval()
        training = label("Intensive training", 3.75, 1.72, size=35)
        self.add(head, development, age, schematic(), sounds, distinct, interval, training)
        self.at("can responsive care")
        self.play(FadeOut(sounds), FadeOut(distinct), FadeOut(interval), FadeOut(training),
                  run_time=0.63)
        self.at("help children recover")
        self.play(Transform(head, profile("child", show_brain=False)),
                  age.animate.move_to(cursor(CHILDHOOD)), run_time=1.45)
        self.at("after severe deprivation", lead=-0.3)
        institution = evidence("Institutional care", 3.78, 1.29, TEXT, 36, opacity=0.38)
        self.play(FadeIn(institution), run_time=0.67)
        self.at("researchers randomly assign", lead=-0.25)
        panels = care_panels()
        children = VGroup(*(care_child(panels, side) for side in ("left", "right")))
        branches = assignment_paths()
        self.play(FadeOut(institution), FadeOut(development), FadeOut(age), run_time=0.45)
        self.play(head.animate.set_height(1.0).move_to(point(0, -2.04)),
                  Create(branches), run_time=0.97)
        copy = head.copy()
        self.add(copy)
        self.play(Transform(head, children[0]), Transform(copy, children[1]),
                  FadeIn(panels.left_frame), FadeIn(panels.right_frame), run_time=1.85)
        self.at("to foster care")
        self.play(FadeIn(panels.left_head), run_time=0.42)
        hand = panel_hand(panels)
        self.play(FadeIn(hand, shift=LEFT * 0.48), run_time=0.62)
        self.at("care as usual")
        self.play(FadeIn(panels.right_head), run_time=0.48)
        self.at("children assigned to")
        self.play(panels.left_frame.animate.set_stroke(width=4.25), run_time=0.83)
        self.at("scored higher on")
        score = care_comparison()
        self.play(FadeIn(score), run_time=0.61)
        self.at("tests of cognitive")
        self.play(panels.left_frame.animate.set_fill(BLUE, opacity=0.17), run_time=1.10)
        self.finish()


def placement_line():
    left, end = -5.25, 5.25
    rail_ = Line(point(left, -1.97), point(end, -1.97), color=TEXT, stroke_width=3.5)
    return VGroup(rail_, *(Line(point(x, -2.12), point(x, -1.82), color=TEXT, stroke_width=3)
                          for x in (left, end)))


def duration_band(start, y):
    end = 5.0
    return RoundedRectangle(width=end - start, height=0.93, corner_radius=0.19,
                            stroke_color=GOLD, stroke_width=3.4,
                            fill_color=GOLD, fill_opacity=0.52).move_to(point((start + end) / 2, y))


class S11CareTiming(SpokenScene):
    def construct(self):
        panels = care_panels()
        panels.left_frame.set_stroke(width=4.25).set_fill(BLUE, opacity=0.17)
        child, usual = [care_child(panels, side) for side in ("left", "right")]
        hand, comparison = panel_hand(panels), care_comparison()
        arms = assignment_paths()
        self.add(panels, child, usual, hand, arms, comparison, schematic())
        self.at("within foster care")
        self.play(FadeOut(panels.right_frame), FadeOut(panels.right_head), FadeOut(usual),
                  FadeOut(comparison), FadeOut(panels.left_frame), FadeOut(panels.left_head),
                  FadeOut(arms), run_time=0.55)
        expanded = profile("child", show_brain=False).scale(0.85).move_to(point(-3.15, 0.58))
        track = placement_line()
        self.play(FadeIn(track), Transform(child, expanded),
                  hand.animate.scale(0.95).move_to(point(2.15, -1.20)), run_time=1.10)
        self.at("earlier placement was")
        first, second = -1.65, 2.15
        ticks = VGroup(*(Dot(point(x, -1.97), radius=0.101, color=GOLD) for x in (first, second)))
        earlier = label("Earlier placement", first, -2.61, size=29)
        later = label("Later placement", second, -2.61, size=29)
        self.play(FadeIn(ticks), FadeIn(earlier), FadeIn(later), run_time=0.53)
        self.play(hand.animate.set_x(first), run_time=1.02)
        self.at("stronger early gains")
        gain = evidence("Earlier placement\nlinked to gains", 3.52, 1.64, BLUE, 35, opacity=0.42)
        marker = Dot(point(first, -1.97), radius=0.22, color=BLUE)
        self.play(FadeIn(gain), GrowFromCenter(marker), run_time=0.76)
        self.at("at 54 months")
        follow_up = label("54 months", 5.07, -2.59, size=29)
        self.play(FadeIn(follow_up), marker.animate.set_x(5.14), run_time=1.55)
        self.at("scores still tended")
        uncertain = evidence("Age differences\nuncertain", 3.52, 1.64, BLUE, 35, opacity=0.25)
        self.play(swap(gain, uncertain), run_time=0.93)
        self.at("favor earlier placement")
        self.play(Indicate(ticks[0], color=GOLD, scale_factor=1.4), run_time=1.00)
        self.at("these differences could")
        self.play(FadeOut(marker), FadeOut(hand), run_time=0.72)
        self.at("by chance")
        self.play(uncertain.box.animate.set_fill(BLUE, opacity=0.12), run_time=0.91)
        self.at("earlier placement also")
        self.play(FadeOut(uncertain), FadeOut(earlier), FadeOut(later), FadeOut(ticks),
                  FadeOut(track), FadeOut(follow_up), run_time=0.49)
        upper = duration_band(-4.72, 0.82)
        lower = duration_band(-1.55, -0.62)
        divider = Line(point(5.0, 1.55), point(5.0, -1.35), color=TEXT, stroke_width=3.1)
        endpoint = label("54 months", 5.0, -1.79, size=29)
        self.at("means more time")
        self.play(FadeOut(child), Create(divider), FadeIn(endpoint),
                  GrowFromEdge(upper, RIGHT), GrowFromEdge(lower, RIGHT), run_time=1.36)
        early_title = label("Earlier placement", -3.25, 1.71, size=31)
        late_title = label("Later placement", 0.03, -1.50, size=31)
        self.play(FadeIn(early_title), FadeIn(late_title), run_time=0.42)
        self.at("mixing timing with")
        duration = label("Time in foster care", -0.13, 2.85, GOLD, 40)
        self.play(FadeIn(duration), run_time=0.55)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        head, age, circuit_ = profile(), cursor(INFANCY), window_circuit()
        self.add(head, rail(), age, schematic(), circuit_)
        self.at("some circuits need")
        disc = input_disc()
        self.add(disc)
        critical = critical_interval()
        self.play(GrowFromEdge(critical, LEFT), disc.animate.move_to(point(0.70, 0.43)),
                  age.animate.move_to(cursor(-4.12)), run_time=1.42)
        self.bring_to_front(age)
        wired = window_route(1.0)
        self.at("during a short")
        self.play(Create(wired), FadeOut(disc), run_time=1.41)
        self.at("missing it can", lead=0.51)
        self.play(FadeOut(wired), Transform(head, profile("adult")),
                  age.animate.move_to(cursor(ADULTHOOD)), run_time=0.63)
        disc = input_disc()
        self.add(disc)
        self.play(disc.animate.move_to(point(0.70, 0.43)), run_time=0.50)
        limited = window_route(0.19)
        self.at("severely limit recovery")
        self.play(Create(limited), FadeOut(disc), run_time=0.93)
        self.at("across many human", lead=0.40)
        self.play(FadeOut(critical), FadeOut(limited), FadeOut(circuit_), run_time=0.22)
        self.play(FadeIn(sensitive_interval()), run_time=0.70)
        sounds = sound_pair()
        self.add(sounds)
        self.play(Transform(sounds, sound_pair(True)), run_time=1.41)
        self.at("what can still")
        self.play(Create(responses(True)), run_time=1.54)
        self.finish()


class S13End(EndCard):
    LINE = "Learning windows vary by skill, and later gains can remain possible."
