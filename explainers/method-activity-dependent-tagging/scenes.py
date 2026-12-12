"""Activity-dependent genetic tagging, synchronized to the supplied Kokoro narration."""

from bp_parts import *
from bp_style import EndCard

# Color map from the earlier film: slate/gray for quiet cells and wiring,
# yellow for firing, blue for lasting tags, green for activation, red for silencing.
SLATE = "#556F8D"
LINK = "#49617B"
WIRE = "#75879C"
TISSUE = "#414D60"
GROUND = "#29303C"
OFF = "#333B49"
TAGGED = (1, 4)
LEFT_FIELD = (-3.28, -0.15)
CENTER_FIELD = (0, -1.50)
RECALL_FIELD = (3.47, 0.53)
POSITIONS = ((-1.78, 0.70), (-0.67, 1.54), (1.35, 1.24),
             (-1.28, -1.37), (0.23, -0.50), (1.70, -1.23))
EDGES = ((0, 1), (0, 3), (0, 4), (1, 2), (1, 4), (2, 4),
         (2, 5), (3, 4), (4, 5))


def pt(x, y):
    return np.array([x, y, 0.0])


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT)


def plate(width, height, x, y, color=TISSUE, edge=LINK):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.23,
        stroke_width=2, stroke_color=edge, fill_color=color, fill_opacity=1,
    ).move_to(pt(x, y))


class Circuit(VGroup):
    """One six-cell picture, with separate layers for activity and identity."""

    def __init__(self, center, scale=1, tagged=(), active=(), off=()):
        origin = pt(*center)
        centers = [origin + scale * pt(*location) for location in POSITIONS]
        backing = plate(5.65 * scale, 4.76 * scale, *center)
        wires = VGroup(*[
            Line(centers[a], centers[b], color=WIRE, stroke_width=3)
            for a, b in EDGES
        ])
        self.cells = VGroup(*[
            Circle(radius=0.52 * scale, stroke_color=GREY, stroke_width=2.8,
                   fill_color=GREY, fill_opacity=1).move_to(p)
            for p in centers
        ])
        for i in active:
            self.cells[i].set_fill(YELLOW).set_stroke(YELLOW)
        for i in off:
            self.cells[i].set_fill(OFF).set_stroke(RED)
        self.rings = VGroup(*[
            Circle(radius=0.65 * scale, stroke_color=BLUE,
                   stroke_width=4).move_to(p)
            for p in centers
        ])
        super().__init__(backing, wires, self.cells, *(self.rings[i] for i in tagged))

    def firing(self, members, active=True):
        color = YELLOW if active else GREY
        return AnimationGroup(*[
            self.cells[i].animate.set_fill(color).set_stroke(color) for i in members
        ])

    def label_cells(self, members, faint=False):
        rings = [self.rings[i] for i in members]
        if faint:
            for ring in rings:
                ring.set_stroke(opacity=0.52)
        return LaggedStart(*(Create(ring) for ring in rings), lag_ratio=0.24)

    def silence(self):
        return AnimationGroup(*[
            self.cells[i].animate.set_fill(OFF).set_stroke(RED) for i in TAGGED
        ])


class SlateSpoken(SpokenScene):
    def setup(self):
        super().setup()
        self.camera.background_color = GROUND


def experience_bar():
    frame = plate(5.65, 0.72, -3.28, 2.84, edge=GOLD)
    lamp = RoundedRectangle(
        width=5.43, height=0.56, corner_radius=0.16,
        stroke_width=0, fill_color=YELLOW, fill_opacity=0.37,
    ).move_to(frame)
    words = T("Experience", 33).move_to(frame)
    return frame, lamp, words


def behavior():
    block = plate(3.25, 2.55, 4.39, -0.15)
    name = T("Behavior", 40).move_to(block)
    return VGroup(block, name)


def unresolved():
    route = DashedLine(pt(-0.34, -0.15), pt(2.59, -0.15),
                       dash_length=0.18, color=GREY, stroke_width=5)
    tip = Triangle(fill_color=GREY, fill_opacity=1, stroke_width=0)
    tip.scale(0.15).rotate(-PI / 2).move_to(pt(2.52, -0.15))
    question = T("?", 56, GOLD).move_to(pt(1.12, 0.55))
    return VGroup(route, tip, question)


def switch_icon(color, x, y, engaged=False):
    track = plate(1.08, 0.49, x, y, color=OFF, edge=color)
    knob = Dot(pt(x + (0.27 if engaged else -0.27), y), radius=0.15, color=color)
    return VGroup(track, knob)


class S01Hook(SlateSpoken):
    def construct(self):
        circuit = Circuit(LEFT_FIELD)
        result = behavior()
        frame, lamp, words = experience_bar()
        route = unresolved()
        self.add(circuit, result[0], frame, schematic())
        self.at("During an experience", lead=0)
        self.play(GrowFromEdge(lamp, LEFT), run_time=0.75)
        self.play(FadeIn(words), run_time=0.48)
        self.at("some neurons fire", lead=0.33)
        self.play(circuit.firing(TAGGED), run_time=1.18)
        self.at("Do those cells", lead=0.4)
        self.play(Create(route[0]), circuit.firing(TAGGED, False),
                  FadeOut(lamp), run_time=1.18)
        self.play(FadeIn(route[1]), FadeIn(route[2]), run_time=0.32)
        self.at("drive behavior", lead=0.28)
        self.play(FadeIn(result[1]), run_time=0.85)
        self.at("Activity -dependent genetic tagging", lead=0.6)
        self.play(circuit.label_cells(TAGGED), circuit[0].animate.set_fill("#4E6275"), run_time=1.75)
        self.play(FadeIn(caption("Activity-dependent genetic tagging", 36, BLUE)),
                  run_time=1.58)
        self.finish()


class S01bTitle(TitleCard):
    TITLE = "Activity-Dependent Genetic Tagging"
    LESSON = "Activity-Dependent Genetic Tagging"

    def construct(self):
        self.camera.background_color = GROUND
        brand = T("STEMhop", 30, TEAL, weight=BOLD)
        title = T(self.TITLE, 49, font=TITLE_FONT)
        self.add(VGroup(brand, title).arrange(DOWN, buff=0.48))
        self.wait(self.narration_s)


class S03Watching(SlateSpoken):
    def construct(self):
        circuit = Circuit(LEFT_FIELD)
        frame, lamp, words = experience_bar()
        route = unresolved()
        result = behavior()
        self.add(circuit, result, frame, words, route, schematic())
        self.at("Watching cells fire", lead=0)
        self.play(GrowFromEdge(lamp, LEFT), circuit.firing(TAGGED), run_time=1.18)
        self.play(FadeOut(lamp), circuit.firing(TAGGED, False), run_time=1.05)
        self.at("with an experience", lead=0.12)
        self.play(GrowFromEdge(lamp, LEFT), circuit.firing(TAGGED), run_time=1.15)
        self.at("carry information", lead=0.15)
        info = caption("Firing in step: carries information", 34, YELLOW)
        self.play(FadeIn(info), run_time=0.67)
        self.play(FadeOut(lamp), circuit.firing(TAGGED, False), run_time=1.13)
        self.at("It doesn't show", lead=0.25)
        self.play(FadeOut(info), route[2].animate.set_color(TEXT), run_time=1.13)
        self.play(route[2].animate.set_color(GOLD),
                  result[0].animate.set_fill(OFF), run_time=1.70)
        self.at("mark the cells", lead=0.42)
        self.play(circuit.label_cells(TAGGED), result[0].animate.set_fill(TISSUE), run_time=1.75)
        self.at("switch those cells later", lead=0.45)
        self.play(FadeIn(switch_icon(GREEN, 0.32, -1.63)), run_time=1.28)
        self.finish()


def window_step(x, phase, state, outcome, color):
    frame = plate(3.82, 2.55, x, 1.75, edge=color)
    name = T(phase, 34, color, weight=BOLD).move_to(pt(x, 2.62))
    condition = T(state, 28).move_to(pt(x, 2.03))
    result = T(outcome, 28, color, line_spacing=0.8).move_to(pt(x, 1.16))
    return frame, name, condition, result


class S04Trick(SlateSpoken):
    def construct(self):
        circuit = Circuit(CENTER_FIELD, 0.75)
        title = T("Ideal tagging window", 42, font=TITLE_FONT).move_to(pt(0, 3.48))
        before = window_step(-4.16, "Before", "Window closed", "No label", TEXT)
        during = window_step(0, "Experience", "Window open", "Active cells can\nbe labeled", BLUE)
        after = window_step(4.16, "After", "Window closed", "No new labels\nexpected", TEXT)
        self.add(circuit, title, schematic())
        self.at("lasting genetic label", lead=0.8)
        self.play(circuit.label_cells(TAGGED), run_time=1.82)
        self.at("a drug sets when", lead=0.1)
        self.play(*(FadeOut(circuit.rings[i]) for i in TAGGED), run_time=0.70)
        self.play(GrowFromCenter(before[0]), run_time=1.28)
        self.play(FadeIn(before[1]), run_time=0.75)
        self.at("window starts closed", lead=0.28)
        self.play(FadeIn(before[2]), before[0].animate.set_fill(OFF), run_time=1.00)
        self.at("firing cells get no", lead=0.34)
        self.play(circuit.firing((0, 3)), run_time=0.95)
        self.play(FadeIn(before[3]), circuit.firing((0, 3), False), run_time=1.36)
        self.at("The window opens", lead=0.52)
        self.play(GrowFromEdge(during[0], LEFT), run_time=1.42)
        self.play(FadeIn(during[2]), run_time=0.61)
        self.at("chosen experience", lead=0.1)
        self.play(FadeIn(during[1]), run_time=0.70)
        self.at("Now active cells", lead=0.52)
        self.play(circuit.firing(TAGGED), run_time=0.91)
        self.play(circuit.label_cells(TAGGED), run_time=1.50)
        self.play(FadeIn(during[3]), run_time=0.72)
        self.at("quiet neighbors stay plain", lead=0)
        self.play(circuit.firing(TAGGED, False), run_time=1.78)
        self.at("Then the drug closes", lead=0.23)
        self.play(GrowFromEdge(after[0], LEFT),
                  during[0].animate.set_fill(OFF), run_time=0.96)
        self.play(FadeIn(after[1]), FadeIn(after[2]), run_time=0.96)
        self.at("Later firing adds", lead=0.36)
        self.play(circuit.firing((5,)), run_time=0.95)
        self.play(FadeIn(after[3]), circuit.firing((5,), False),
                  after[0].animate.set_fill(OFF), run_time=1.62)
        self.at("labeled cells keep", lead=0.05)
        self.play(*(circuit.rings[i].animate.set_stroke(width=8) for i in TAGGED),
                  circuit[0].animate.set_fill("#4E6275"), run_time=1.85)
        self.finish()


class S05Switches(SlateSpoken):
    def construct(self):
        circuit = Circuit(LEFT_FIELD, tagged=TAGGED)
        result = behavior()
        on = switch_icon(GREEN, -3.28, 2.85).scale(1.42)
        off = switch_icon(RED, -3.28, 2.85).scale(1.42)
        on_name = place_label(T("On-switch", 32, GREEN), on, dirs=(RIGHT,), buff=0.3)
        off_name = place_label(T("Off-switch", 32, RED), off, dirs=(RIGHT,), buff=0.3)
        arrow = Arrow(pt(-0.31, -0.15), pt(2.56, -0.15), buff=0,
                      stroke_width=6, color=GREEN)
        enough, sufficiency = VGroup(
            T("Enough?", 38, GREEN), T("Sufficiency", 38, GREEN),
        ).arrange(RIGHT, buff=0.34).move_to(pt(-0.9, BOTTOM_Y))
        remembers, necessity = VGroup(
            T("Still remembers?", 36, RED), T("Necessity", 36, RED),
        ).arrange(RIGHT, buff=0.34).move_to(pt(-0.9, BOTTOM_Y))
        circuit[0].set_fill("#384454")
        self.add(circuit, result, schematic())
        self.at("can switch the labeled", lead=0.4)
        self.play(GrowFromCenter(on), circuit[0].animate.set_fill("#4E6275"), run_time=1.56)
        self.at("on switch", lead=0)
        self.play(FadeIn(on_name), on[1].animate.shift(RIGHT * 0.77),
                  circuit[0].animate.set_fill(TISSUE), run_time=0.92)
        self.play(circuit.firing(TAGGED), circuit[0].animate.set_fill("#4E6275"), run_time=0.85)
        self.at("enough to drive", lead=0)
        self.play(GrowArrow(arrow), FadeIn(enough),
                  circuit[0].animate.set_fill("#384454"), run_time=1.28)
        # The alignment transcript renders the spoken "sufficiency" as "efficiency".
        self.at("efficiency", lead=0)
        self.play(FadeIn(sufficiency), run_time=0.55)
        self.at("Or give the active", lead=0.46)
        self.play(FadeOut(on), FadeOut(on_name), FadeOut(arrow),
                  FadeOut(enough), FadeOut(sufficiency),
                  circuit.firing(TAGGED, False), circuit[0].animate.set_fill(TISSUE), run_time=0.84)
        self.play(GrowFromCenter(off), run_time=0.7)
        self.at("off switch", lead=0)
        self.play(FadeIn(off_name), run_time=0.76)
        self.at("Switch them off during", lead=0.55)
        self.play(off[1].animate.shift(RIGHT * 0.77), run_time=0.95)
        self.play(circuit.silence(), circuit[0].animate.set_fill(OFF), run_time=1.48)
        self.at("still remembers", lead=0)
        self.play(FadeIn(remembers), result[0].animate.set_fill("#4E6275"), run_time=1.46)
        self.at("necessity", lead=0)
        self.play(FadeIn(necessity), result[0].animate.set_fill(TISSUE), run_time=0.75)
        self.finish()


def controls_panel(x, title):
    body = Circuit((x, -0.11), 0.65)
    heading = T(title, 28, TEXT, line_spacing=0.8).move_to(pt(x, 2.08))
    frame = plate(3.85, 4.52, x, 0.39, color=GROUND)
    return frame, body, heading


class S06SliceCheck(SlateSpoken):
    def construct(self):
        a, sample, a_name = controls_panel(-4.18, "Labeling is selective,\nnot exact")
        b, other, b_name = controls_panel(0, "Labeled in a\ndifferent situation")
        c, marker, c_name = controls_panel(4.18, "Marker only,\nno switch")
        heading = T("Controls", 44, font=TITLE_FONT).move_to(pt(0, 3.22))
        extra = T("Some cells active\nat other times", 28, BLUE,
                  line_spacing=0.8).move_to(pt(-4.18, -2.34))
        points = VGroup(*[
            Dot(marker.cells[i].get_center(), radius=0.13, color=BLUE)
            for i in TAGGED
        ])
        no_switch = switch_icon(GREY, 4.18, -2.43)
        slash = Line(no_switch.get_corner(DL), no_switch.get_corner(UR), color=RED, stroke_width=6)
        shared = T("Switch signal should change nothing", 31).move_to(pt(0.05, -3.09))
        self.add(a, sample, schematic())
        self.at("The labeling is selective", lead=0)
        self.play(FadeIn(a_name), run_time=1.07)
        self.play(sample.label_cells(TAGGED), run_time=1.88)
        self.at("It marks mostly", lead=0.25)
        self.play(sample.firing(TAGGED), a.animate.set_fill("#46536A"), run_time=1.40)
        self.play(sample.firing(TAGGED, False), a.animate.set_fill(GROUND), run_time=1.45)
        self.at("Some cells active", lead=0.3)
        self.play(sample.firing((5,)), run_time=1.42)
        self.play(FadeIn(extra), a.animate.set_fill("#46536A"), run_time=0.92)
        self.at("get marked too", lead=0.28)
        self.play(sample.label_cells((5,), faint=True),
                  sample.firing((5,), False), a.animate.set_fill(GROUND), run_time=1.66)
        self.at("the test needs controls", lead=0.51)
        self.play(FadeIn(heading), run_time=1.26)
        self.at("In one", lead=0.64)
        self.play(FadeIn(b), FadeIn(other), run_time=1.24)
        self.play(other.firing((0, 3)), run_time=0.82)
        self.at("a different situation", lead=0.30)
        self.play(other.label_cells((0, 3)), other.firing((0, 3), False), run_time=1.46)
        self.play(FadeIn(b_name), run_time=0.92)
        self.at("In another", lead=0.52)
        self.play(FadeIn(c), FadeIn(marker), run_time=1.47)
        self.at("fluorescent marker", lead=0.40)
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in points), lag_ratio=0.44),
                  run_time=1.09)
        self.at("and no switch", lead=0.31)
        self.play(GrowFromCenter(no_switch), run_time=0.58)
        self.play(Create(slash), FadeIn(c_name), run_time=0.98)
        self.at("In both", lead=0.12)
        self.play(b.animate.set_stroke(GOLD, width=3.5).set_fill("#46536A"),
                  c.animate.set_stroke(GOLD, width=3.5).set_fill("#46536A"), run_time=1.38)
        self.play(FadeIn(shared), run_time=1.51)
        self.finish()


# Schematic observations in arbitrary units. Each bar is computed from its own dots.
OBSERVATIONS = ((0.698, 0.918, 0.758, 0.948, 0.768), (0.31, 0.25, 0.47, 0.30, 0.52))


def recall_plot(wide=False):
    if wide:
        matte = plate(11.72, 5.28, 0, 0.21)
        box = (-5.30, 3.45, -1.05, 2.06)
    else:
        matte = plate(6.62, 4.87, -3.36, 0.745)
        box = (-6.16, -0.43, -0.38, 2.38)
    plot = Plot(box=box, xr=(0, 2.8), yr=(0, 1),
                color=TEXT, stroke=2.5)
    name = T("How well they remember", 30)
    name.next_to(plot.pt(0, 1), UP, buff=0.25).align_to(plot.pt(0, 1), LEFT)
    tip = Triangle(fill_color=TEXT, fill_opacity=1, stroke_width=0).scale(0.12)
    tip.move_to(plot.pt(0, 1) + UP * 0.06)
    groups = []
    for x, values, color in zip((0.73, 1.92), OBSERVATIONS, (BLUE, RED)):
        end = plot.pt(x, np.mean(values))
        bottom = plot.pt(x, 0)
        bar_width = plot.pt(0.77, 0)[0] - plot.pt(0, 0)[0]
        bar = Rectangle(width=bar_width, height=end[1] - bottom[1], stroke_color=color,
                        stroke_width=2, fill_color=color, fill_opacity=0.47)
        bar.move_to((end + bottom) / 2)
        dots = VGroup(*[
            Dot(plot.pt(x + dx, value), radius=0.087, color=TEXT,
                stroke_color=GROUND, stroke_width=1.2)
            for dx, value in zip((-0.24, -0.12, 0, 0.12, 0.24), values)
        ])
        groups.append((bar, dots))
    left = T("Control: marker only" if wide else "Control:\nmarker only", 28, line_spacing=0.8)
    right = T("Labeled cells off", 28)
    left.next_to(plot.pt(0.73, 0), DOWN, buff=0.19)
    right.next_to(plot.pt(1.92, 0), DOWN, buff=0.19)
    return matte, VGroup(plot, tip), name, groups, left, right


def drop_bracket(groups):
    high, low = (bar.get_top()[1] for bar, _ in groups)
    x = groups[1][0].get_right()[0] + 0.63
    stem = VGroup(
        Line(pt(x, high), pt(x, low)),
        Line(pt(x - 0.19, high), pt(x + 0.19, high)),
        Line(pt(x - 0.19, low), pt(x + 0.19, low)),
    ).set_stroke(GOLD, width=4)
    label = place_label(T("Drop", 36, GOLD), stem, dirs=(RIGHT,), buff=0.27)
    return VGroup(stem, label)


class S07BehaviorPlot(SlateSpoken):
    def construct(self):
        matte, axes, axis_name, groups, control, off = recall_plot(wide=True)
        (control_bar, control_dots), (off_bar, off_dots) = groups
        title = T("Example drawing", 43, font=TITLE_FONT).move_to(pt(0, 3.31))
        same = T("Same switch-off signal", 28).move_to(pt(control.get_x(), -2.07))
        drop = drop_bracket(groups)
        matte.set_z_index(-2)
        self.add(matte, title, schematic())
        self.at("Now compare how well", lead=0)
        self.play(Create(axes[0]), run_time=1.30)
        self.play(FadeIn(axes[1]), FadeIn(axis_name), run_time=1.07)
        self.at("Each dot is", lead=0.48)
        self.play(LaggedStart(*(GrowFromCenter(d) for d in control_dots),
                              lag_ratio=0.24), matte.animate.set_fill("#4F5B70"), run_time=1.90)
        self.at("each bar is an average", lead=0.25)
        control_bar.set_z_index(-1)
        self.play(GrowFromEdge(control_bar, DOWN), run_time=1.64)
        self.at("The control animals carry", lead=0.46)
        self.play(FadeIn(control), matte.animate.set_fill(TISSUE), run_time=1.67)
        self.at("only the marker", lead=0.20)
        self.play(control_bar.animate.set_fill(opacity=0.95), run_time=1.74)
        self.at("they get the same", lead=0.24)
        self.play(FadeIn(same), matte.animate.set_fill("#4F5B70"), run_time=1.50)
        self.at("In this example", lead=0.18)
        self.play(control_bar.animate.set_fill(opacity=0.47),
                  matte.animate.set_fill(TISSUE), run_time=1.83)
        self.at("while the animals whose", lead=0.46)
        self.play(LaggedStart(*(GrowFromCenter(d) for d in off_dots), lag_ratio=0.23),
                  run_time=1.85)
        off_bar.set_z_index(-1)
        self.at("switched off do worse", lead=0.56)
        self.play(GrowFromEdge(off_bar, DOWN), run_time=1.08)
        self.play(FadeIn(off), run_time=0.88)
        self.at("That comparison only holds", lead=0.36)
        self.play(Create(drop[0]), run_time=1.24)
        self.play(FadeIn(drop[1]), run_time=0.94)
        self.at("controls in place", lead=0.36)
        self.play(control_bar.animate.set_fill(opacity=0.90), run_time=1.53)
        self.at("They rule out effects", lead=0.15)
        self.play(matte.animate.set_fill("#4F5B70"),
                  control_bar.animate.set_fill(opacity=0.55),
                  run_time=1.66)
        self.at("the labeling alone", lead=0.22)
        self.play(control_bar.animate.set_fill(opacity=0.47),
                  matte.animate.set_fill(TISSUE), run_time=1.20)
        self.finish()


def clamp(circuit, closed=True):
    upper, lower = (circuit.cells[i].get_center() for i in TAGGED)
    rail = circuit.get_right()[0] - 0.30
    upper_y = upper[1] + 0.38
    lower_y = circuit.get_bottom()[1] + 0.33
    upper_jaw, lower_jaw = (0.46, 0.62) if closed else (0.74, 0.85)
    return VMobject().set_points_as_corners([
        pt(upper[0] + upper_jaw, upper_y), pt(rail, upper_y),
        pt(rail, lower_y), pt(lower[0], lower_y), lower + pt(0, -lower_jaw),
    ]).set_stroke(RED, 5)


def prediction_world(closed=True):
    matte, axes, name, groups, control, off = recall_plot()
    bars = VGroup(*(bar for bar, _ in groups))
    plot = VGroup(matte, axes, name, bars, control, off)
    circuit = Circuit(RECALL_FIELD, 0.84, tagged=TAGGED,
                      active=() if closed else TAGGED, off=TAGGED if closed else ())
    bracket = clamp(circuit, closed)
    label = place_label(boxed_label("Off during the test", RED, 30),
                        circuit, dirs=(UP,), buff=0.17)
    return plot, circuit, bracket, label, bars


def answer_cards():
    cards = []
    for x, title in ((-3.37, "Memory erased"), (2.38, "Needed right now")):
        card = question_card(title, y=-2.67, size=34, color=TEXT)
        card.question.move_to(pt(x, -2.49))
        outline = plate(5.54 if x < 0 else 4.34, 1.36, x, -2.76)
        cards.append(VGroup(outline, card.question))
    return cards


class S08Predict(SlateSpoken):
    def construct(self):
        plot, circuit, bracket, label, bars = prediction_world(closed=False)
        erased, needed = answer_cards()
        self.add(plot, schematic())
        self.at("So the animals remember less", lead=0)
        self.play(bars[1].animate.set_fill(opacity=0.82), run_time=0.94)
        self.play(bars[1].animate.set_fill(opacity=0.47), run_time=0.72)
        self.at("while the labeled cells", lead=0.47)
        self.play(FadeIn(circuit, shift=LEFT * 0.17), run_time=1.10)
        self.at("switched off during", lead=0.54)
        self.play(Create(bracket), run_time=0.75)
        self.play(Transform(bracket, clamp(circuit)), circuit.silence(), run_time=1.30)
        self.play(FadeIn(label), run_time=0.71)
        self.at("What does that support", lead=0.05)
        self.play(GrowFromCenter(erased[0]), run_time=1.00)
        self.at("Was the memory erased", lead=0.58)
        self.play(FadeIn(erased[1]), run_time=0.87)
        self.at("or does the animal", lead=0.62)
        self.play(GrowFromCenter(needed[0]), run_time=0.93)
        self.play(FadeIn(needed[1]), run_time=0.87)
        self.finish()


class S09Pause(PredictPause):
    def construct(self):
        self.camera.background_color = GROUND
        plot, circuit, bracket, label, _ = prediction_world()
        self.add(plot, circuit, bracket, label, *answer_cards(), schematic())
        track = Rectangle(width=12.90, height=0.14, stroke_width=0,
                          fill_color=LINK, fill_opacity=1).move_to(pt(0, -3.64))
        self.add(track)
        self.play(GrowFromEdge(track.copy().set_fill(GOLD), LEFT), rate_func=linear,
                  run_time=self.narration_s)


class S10Resolve(SlateSpoken):
    def construct(self):
        plot, circuit, bracket, label, bars = prediction_world()
        erased, needed = answer_cards()
        rejected = T("Memory erased\nNot shown by this result", 31, "#B2BAC8",
                     line_spacing=0.85).move_to(erased[0])
        accepted = T("Needed right now\nNecessity", 33,
                     line_spacing=0.85).move_to(needed[0])
        self.add(plot, circuit, bracket, label, erased, needed)
        self.add_foreground_mobject(schematic())
        self.at("If you said erased", lead=0)
        self.play(erased[0].animate.set_stroke(GOLD, width=3).set_fill("#5D5543"), run_time=1.85)
        self.at("because the animals did", lead=0.32)
        self.play(bars[1].animate.set_fill(opacity=0.95),
                  plot[0].animate.set_fill("#4F5B70"), run_time=1.63)
        self.play(bars[1].animate.set_fill(opacity=0.47),
                  plot[0].animate.set_fill(TISSUE), run_time=1.31)
        self.at("this result cannot show", lead=0.42)
        self.play(erased[0].animate.set_fill(GROUND).set_stroke(LINK),
                  erased[1].animate.set_color("#B2BAC8"), run_time=1.53)
        self.play(swap(erased[1], rejected, 1.13))
        self.at("If you said the animal", lead=0)
        self.play(needed[0].animate.set_stroke(GOLD, width=3).set_fill("#5D5543"), run_time=1.95)
        self.at("that fits", lead=0)
        self.play(needed[0].animate.set_stroke(TEXT, width=4).set_fill("#4F5B70"),
                  swap(needed[1], accepted, 1.15))
        self.at("With the controls in place", lead=0.48)
        self.play(bars[0].animate.set_fill(opacity=0.74), run_time=1.44)
        self.at("the drop shows", lead=0.35)
        self.play(bars[0].animate.set_fill(opacity=0.47),
                  bars[1].animate.set_fill(opacity=0.72),
                  circuit[0].animate.set_fill("#4E6275"),
                  bracket.animate.set_stroke(width=7), run_time=2.23)
        self.finish()


class S11Limit(SlateSpoken):
    def construct(self):
        cards = TwoPanel("Switch on:\nenough to drive it?", "Switch off:\nused right now?",
                         colors=(GREEN, RED), top=2.75, bottom=-1.86, size=38)
        # Fit the icons in the panel bodies, separately from the student-facing type.
        on = cards.put(switch_icon(GREEN, 0, 0, engaged=True).scale(2.64), "left")
        off = cards.put(switch_icon(RED, 0, 0, engaged=True).scale(2.64), "right")
        on.shift(UP * 0.23)
        off.shift(UP * 0.23)
        cards.left_head.shift(DOWN * 0.23)
        cards.right_head.shift(DOWN * 0.23)
        for frame in (cards.left_frame, cards.right_frame):
            frame.set_fill(TISSUE, opacity=1)
        title = caption("Not a memory map on its own", 38, y=-2.63)
        tags = VGroup(*[
            boxed_label("Needs controls", TEXT, 30).move_to(pt(x, -1.12))
            for x in (-3.3, 3.3)
        ])
        self.add(cards, on, off)
        self.at("One limit", lead=0)
        self.play(cards.left_frame.animate.set_stroke(GREEN, width=4).set_fill("#476055"),
                  cards.right_frame.animate.set_stroke(RED, width=4).set_fill("#594B51"), run_time=1.44)
        self.at("locate a memory", lead=0.33)
        self.play(FadeIn(title), run_time=1.54)
        self.at("Each test answers", lead=0.45)
        self.play(cards.left_frame.animate.set_stroke(GREEN, width=2.5).set_fill(TISSUE), run_time=0.91)
        self.play(cards.right_frame.animate.set_stroke(RED, width=2.5).set_fill(TISSUE), run_time=0.94)
        self.at("needs its own controls", lead=0.52)
        self.play(LaggedStart(*(FadeIn(tag, shift=DOWN * 0.12) for tag in tags), lag_ratio=0.46),
                  run_time=1.65)
        self.finish()


class S12End(EndCard):
    LINE = "Tag neurons active in one window, then switch them against controls."
