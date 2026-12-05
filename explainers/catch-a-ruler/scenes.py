"""Catch a Ruler, from the poised drop through the ordered catches."""

from bp_parts import *
from bp_style import EndCard

# GOLD: ruler and catch marks. BLUE: eye-to-brain signal. TEAL: brain processing.
# GREEN: brain-to-hand signal and fair setup. CORAL: gravity and timing.
# PURPLE: middle catch. CREAM: child. GREY: adult. SLATE: tabletop.
CREAM = "#F2D6B1"
CHILD_SHIRT = "#AC927C"
SLATE = "#414D60"
CORAL = "#FF8B79"
PURPLE = "#A888E0"
SHEET = "#283345"
INK = "#29231D"

READ_Y = -1.08
RULER_X = 2.84
RULER_W = 0.72
RULER_TICK_INSET = 0.045
RULER_LONG_TICK = 0.40
CM = 0.139
CATCH_CM = 16
TRIALS = (22, 18, 20, 16, 19)
ORDERED = tuple(sorted(TRIALS))
PREDICT = "Middle catch: higher or unchanged?"
EXAMPLES = "Example catches (cm)"
ORDER_HEADER = "Ordered catches (cm)"


def p(x, y):
    return np.array([x, y, 0.0])


def contour(start, *curves, fill, stroke=None, width=2):
    """A filled silhouette from cubic segments given in tabletop coordinates."""
    shape = VMobject(fill_color=fill, fill_opacity=1,
                     stroke_color=stroke or fill, stroke_width=width)
    shape.start_new_path(p(*start))
    for a, b, end in curves:
        shape.add_cubic_bezier_curve_to(p(*a), p(*b), p(*end))
    shape.close_path()
    return shape


def tabletop_surface():
    top, bottom, left, edge = -1.45, -3.22, -6.37, 1.32
    face = Polygon(p(left, top), p(edge, top), p(edge, bottom),
                   p(left, bottom), stroke_width=0, fill_color=SLATE, fill_opacity=1)
    lip = Line(p(left, top), p(edge, top), stroke_color="#718096", stroke_width=4)
    end = Line(p(edge, top - 0.06), p(edge, bottom), stroke_color="#56657B", stroke_width=3)
    return VGroup(face, lip, end)


def catcher_profile(swapped):
    skin, shirt = (GREY, "#646E81") if swapped else (CREAM, CHILD_SHIRT)
    body = contour(
        (-5.64, -1.57),
        ((-5.64, -0.69), (-5.60, -0.17), (-4.92, 0.12)),
        ((-4.64, 0.26), (-4.19, 0.28), (-3.87, -0.01)),
        ((-3.44, -0.36), (-3.25, -0.97), (-3.16, -1.55)),
        ((-3.74, -1.76), (-5.16, -1.77), (-5.64, -1.57)),
        fill=shirt,
    )
    head = contour(
        (-5.09, 0.26),
        ((-5.02, 0.52), (-5.56, 0.77), (-5.48, 1.35)),
        ((-5.43, 1.97), (-4.91, 2.23), (-4.38, 2.13)),
        ((-3.83, 2.06), (-3.53, 1.74), (-3.50, 1.35)),
        ((-3.47, 1.22), (-3.26, 1.21), (-3.22, 1.08)),
        ((-3.23, 1.01), (-3.41, 1.02), (-3.45, 0.96)),
        ((-3.46, 0.70), (-3.62, 0.47), (-4.03, 0.48)),
        ((-4.07, 0.34), (-4.13, 0.15), (-4.09, 0.03)),
        ((-4.39, -0.15), (-4.92, -0.04), (-5.09, 0.26)),
        fill=skin,
    )
    eye = Ellipse(width=0.23, height=0.13, fill_color=BG, fill_opacity=1,
                  stroke_width=0).move_to(p(-3.73, 1.32))
    glint = Dot(p(-3.69, 1.35), radius=0.025, color=TEXT)
    mouth = Line(p(-3.65, 0.77), p(-3.47, 0.79), color=INK, stroke_width=2.4)
    ear = Arc(radius=0.18, start_angle=0.32 * PI, angle=1.35 * PI,
              arc_center=p(-4.65, 1.10), color=INK, stroke_width=2.4).set_opacity(0.52)
    face = VGroup(head, eye, glint, mouth, ear)
    if swapped:
        face.stretch(1.13, dim=1, about_point=p(-4.55, 0.1))
    return VGroup(body, face)


def resting_arm(swapped):
    skin, shirt = (GREY, "#646E81") if swapped else (CREAM, CHILD_SHIRT)
    upper_arm = contour(
        (-4.68, -0.19),
        ((-4.28, -0.12), (-3.99, -0.48), (-3.81, -0.89)),
        ((-3.64, -1.12), (-3.43, -1.12), (-3.25, -1.19)),
        ((-3.26, -1.43), (-3.55, -1.47), (-3.82, -1.43)),
        ((-4.31, -1.39), (-4.64, -0.87), (-4.68, -0.19)),
        fill=skin,
    )
    sleeve = contour(
        (-4.88, -0.21),
        ((-4.59, 0.02), (-4.17, -0.09), (-3.98, -0.43)),
        ((-4.02, -0.54), (-4.27, -0.68), (-4.56, -0.79)),
        ((-4.76, -0.63), (-4.88, -0.43), (-4.88, -0.21)),
        fill=shirt,
    )
    forearm = contour(
        (-3.84, -1.07),
        ((-3.52, -0.98), (-2.72, -1.12), (-1.86, -1.12)),
        ((-0.80, -1.12), (0.28, -1.08), (1.04, -1.10)),
        ((1.41, -1.07), (1.59, -1.21), (1.65, -1.43)),
        ((1.57, -1.61), (1.34, -1.72), (1.18, -1.57)),
        ((1.08, -1.45), (0.62, -1.46), (0.33, -1.45)),
        ((-1.07, -1.44), (-3.31, -1.45), (-3.83, -1.44)),
        ((-4.12, -1.42), (-4.14, -1.15), (-3.84, -1.07)),
        fill=skin,
    )
    return VGroup(upper_arm, sleeve, forearm)


def catching_fingers(grip=0, swapped=False):
    skin = GREY if swapped else CREAM
    edge = RULER_X - RULER_W / 2
    x = interpolate(edge - 0.25, edge + 0.25, grip)
    index = contour(
        (1.33, -1.30),
        ((1.46, -1.13), (1.73, READ_Y), (1.97, READ_Y)),
        ((2.12, READ_Y), (x - 0.15, READ_Y), (x - 0.09, READ_Y)),
        ((x + 0.08, READ_Y), (x + 0.06, -1.34), (x - 0.10, -1.36)),
        ((x - 0.38, -1.37), (1.58, -1.43), (1.33, -1.48)),
        ((1.25, -1.41), (1.24, -1.34), (1.33, -1.30)),
        fill=skin, stroke=INK, width=1.5,
    )
    tip_y = interpolate(-1.94, -1.41, grip)
    tip_x = interpolate(edge - 0.30, edge + 0.17, grip)
    thumb = contour(
        (1.36, -1.41),
        ((1.61, -1.42), (1.84, tip_y + 0.08), (tip_x - 0.16, tip_y)),
        ((tip_x, tip_y + 0.07), (tip_x + 0.06, tip_y - 0.12), (tip_x - 0.09, tip_y - 0.22)),
        ((1.89, tip_y - 0.26), (1.50, -1.78), (1.27, -1.62)),
        ((1.20, -1.57), (1.23, -1.47), (1.36, -1.41)),
        fill=skin, stroke=INK, width=1.5,
    )
    return VGroup(index, thumb)


def holding_hand(opening=0, swapped=False):
    skin = CREAM if swapped else GREY
    palm = contour(
        (5.63, 3.60),
        ((5.10, 3.59), (4.79, 3.62), (4.30, 3.60)),
        ((3.91, 3.62), (3.61, 3.52), (3.31, 3.42)),
        ((3.11, 3.31), (3.08, 3.15), (3.24, 3.15)),
        ((3.64, 3.15), (3.78, 3.24), (4.27, 3.22)),
        ((4.82, 3.18), (5.12, 3.22), (5.63, 3.24)),
        ((5.67, 3.34), (5.66, 3.53), (5.63, 3.60)),
        fill=skin,
    )
    x = interpolate(2.97, 3.31, opening)
    y = interpolate(3.13, 3.29, opening)
    thumb = contour(
        (3.65, 3.41),
        ((3.41, 3.44), (x + 0.05, y + 0.07), (x, y + 0.06)),
        ((x - 0.12, y - 0.04), (x + 0.03, y - 0.14), (x + 0.17, y - 0.06)),
        ((3.46, 3.14), (3.68, 3.24), (3.65, 3.41)),
        fill=skin, stroke=INK, width=1.8,
    )
    return VGroup(palm, thumb)


def ruler():
    lo, hi = READ_Y - 0.13, READ_Y + 30 * CM + 0.13
    left, right = RULER_X - RULER_W / 2, RULER_X + RULER_W / 2
    body = RoundedRectangle(
        width=RULER_W, height=hi - lo, corner_radius=0.11,
        fill_color=GOLD, fill_opacity=1, stroke_color="#F7CF73", stroke_width=2.6,
    ).move_to(p(RULER_X, (hi + lo) / 2))
    ticks = VGroup()
    for mark in range(31):
        length = RULER_LONG_TICK if mark % 5 == 0 else 0.18
        y = READ_Y + CM * mark
        ticks.add(Line(p(right - RULER_TICK_INSET - length, y), p(right - RULER_TICK_INSET, y),
                       color=INK, stroke_width=2.5 if mark % 5 == 0 else 1.15))
    return VGroup(body, ticks)


def tabletop(distance=0, grip=0, opening=0, swapped=False):
    """Rebuild the geometry and layer order of every tabletop shot."""
    profile = catcher_profile(swapped)
    surface = tabletop_surface()
    arm = resting_arm(swapped)
    scale = ruler().shift(DOWN * distance * CM)
    fingers = catching_fingers(grip, swapped)
    hand = holding_hand(opening, swapped)
    world = VGroup(profile, surface, arm, scale, fingers, hand)
    world.ruler, world.grip, world.adult = scale, fingers, hand
    world.swapped = swapped
    return world


def schematic():
    return scope_tag(size=28, color=TEXT)


def zero_label():
    return M("0 cm", 29, GOLD).move_to(p(3.64, READ_Y), aligned_edge=LEFT)


def filled_callout(text, color, left):
    callout = boxed_label(text, color, size=30, pad=0.22)
    callout.box.set_fill(color, 1)
    callout.label.set_color(INK)
    return callout.move_to(left, aligned_edge=LEFT)


def fall(world, start, end, magnification=1):
    """Use d proportional to t², including across edits within one slow-motion drop."""
    t0, t1 = np.sqrt(start), np.sqrt(end)

    def gravity(alpha):
        return (interpolate(t0, t1, alpha) ** 2 - start) / (end - start)

    return world.ruler.animate(rate_func=gravity).shift(DOWN * (end - start) * CM * magnification)


def catch_edge(color=GOLD, start=1.98):
    right = RULER_X + RULER_W / 2
    if color == GOLD:
        # Trace the finger edge without drawing over the ruler's tick marks.
        end = right - RULER_TICK_INSET - RULER_LONG_TICK - 0.06
        return Line(p(start, READ_Y), p(end, READ_Y), color=GOLD, stroke_width=3.6).set_stroke(
            INK, width=8, background=True,
        )
    return Line(p(start, READ_Y), p(right + 0.18, READ_Y), color=color, stroke_width=4.6)


def release(world):
    return Transform(world.adult, holding_hand(opening=1, swapped=world.swapped))


def close_grip(world, grip=1):
    return Transform(world.grip, catching_fingers(grip, world.swapped))


def reset_drop(world, distance):
    return (
        world.ruler.animate.shift(UP * distance * CM),
        Transform(world.adult, holding_hand(swapped=world.swapped)),
        close_grip(world, 0),
    )


def lift_from_catch(scene, world, distance, reach=0.40, lift=0.74):
    displacement = DOWN * distance * CM
    scene.play(
        Transform(world.adult, holding_hand(swapped=world.swapped).shift(displacement)),
        run_time=reach,
    )
    scene.play(
        world.adult.animate.shift(-displacement),
        world.ruler.animate.shift(-displacement),
        close_grip(world, 0),
        run_time=lift,
    )


def traveling_signal(path, color):
    """The short illuminated section is the signal itself."""
    pulse_body = VMobject(stroke_color=color, stroke_width=20)
    pulse_tip = Dot(path.get_start(), radius=0.16, color=color)
    signal = VGroup(pulse_body, pulse_tip)

    def advance(mob, alpha):
        pulse_body.pointwise_become_partial(path, max(0, alpha - 0.22), alpha)
        pulse_tip.move_to(pulse_body.get_end())

    return signal, UpdateFromAlphaFunc(signal, advance, rate_func=linear)


def brain_region():
    return contour(
        (-5.14, 1.37),
        ((-5.20, 1.74), (-4.99, 1.87), (-4.63, 1.86)),
        ((-4.26, 1.89), (-4.02, 1.68), (-4.07, 1.48)),
        ((-3.99, 1.27), (-4.22, 1.17), (-4.45, 1.24)),
        ((-4.65, 1.09), (-5.12, 1.15), (-5.14, 1.37)),
        fill=TEAL, stroke=TEAL, width=4,
    ).set_fill(TEAL, opacity=0.44)


def timing_strip():
    left, joint, right, y = -5.67, -2.35, 1.05, -2.17
    release_mark = Line(p(left, y - 0.18), p(left, y + 0.18), color=CORAL, stroke_width=4)
    release_text = T("Release", 28, TEXT).move_to(p(left + 0.27, -1.76))
    reaction = timing_segment(left + 0.14, joint - 0.16, y)
    movement = timing_segment(joint + 0.16, right, y)
    reaction_text = T("Reaction time", 29, TEXT).move_to(p((left + joint) / 2, -2.63))
    movement_text = T("Movement time", 29, TEXT).move_to(p((joint + right) / 2, -2.63))
    plus = T("+", 32, CORAL, weight=BOLD).move_to(p(joint, -2.63))
    bracket = VMobject(stroke_color=CORAL, stroke_width=3.7)
    bracket.set_points_as_corners([p(left, -2.87), p(left, -3.03),
                                   p(right, -3.03), p(right, -2.87)])
    total_text = caption("Catch time", size=31, color=CORAL, y=-3.40)
    total_text.set_x((left + right) / 2)
    return VGroup(release_mark, release_text, reaction, movement,
                  reaction_text, movement_text, plus, bracket, total_text)


def timing_segment(left, right, y):
    return RoundedRectangle(width=right - left, height=0.40, corner_radius=0.07,
                            stroke_color=CORAL, stroke_width=2.5,
                            fill_color=CORAL, fill_opacity=0.38).move_to(p((left + right) / 2, y))


def speech_wave():
    center = p(5.08, 1.55)
    return VGroup(*[
        Arc(radius=radius, start_angle=2 * PI / 3, angle=2 * PI / 3,
            arc_center=center, color=CORAL, stroke_width=11)
        for radius in (0.50, 0.82, 1.15, 1.48)
    ])


def sheet_back():
    return RoundedRectangle(width=12.66, height=7.10, corner_radius=0.24,
                            stroke_width=2.6, stroke_color="#52617A",
                            fill_color=SHEET, fill_opacity=1)


def strip_point(i):
    return p((i - 2) * 2.43, -0.12)


def ordered_point(i):
    return p(0, -2.77 + i * 0.95)


def sheet_slot(at, wide=False, height=0.82):
    return RoundedRectangle(width=4.18 if wide else 2.12, height=height,
                            corner_radius=0.14, stroke_width=3, stroke_color=GOLD,
                            fill_color=GOLD, fill_opacity=0.12).move_to(at)


def sheet_heading(text):
    return T(text, 38, TEXT, weight=BOLD).move_to(p(0, 2.82))


def strip_slots():
    return VGroup(*(sheet_slot(strip_point(i), height=4.47) for i in range(5)))


def entry_text(value, at, color=GOLD, size=36):
    return M(str(value), size, color).move_to(at).set_z_index(1)


def ordered_sheet(missed=False):
    back = sheet_back()
    slots = VGroup(*(sheet_slot(ordered_point(i), wide=True) for i in range(5)))
    values = VGroup(*(entry_text(value, ordered_point(i)) for i, value in enumerate(ORDERED)))
    if missed:
        slots[4].set_stroke(CORAL)
        values.remove(values[4])
        values.add(entry_text("past 30", ordered_point(4), TEXT))
    return back, slots, values


def middle_ring(value):
    return Ellipse(width=1.38, height=0.79, stroke_color=PURPLE,
                   stroke_width=5.4).move_to(value)


def emphasized_middle():
    return (sheet_slot(ordered_point(2), wide=True).stretch_to_fit_width(6.30)
            .set_fill(PURPLE, 0.38).set_stroke(PURPLE, width=4))


def predict_question():
    question = question_card(PREDICT, y=2.82, color=TEXT, size=38, max_w=10.0)
    question.set_x(0).set_z_index(1)
    plate = RoundedRectangle(width=question.width + 1.30, height=0.91, corner_radius=0.16,
                             stroke_width=0, fill_color="#806330", fill_opacity=1).move_to(question)
    return VGroup(plate, question)


def quiet_catch(scene, world, distance=CATCH_CM, duration=0.88):
    """Release without a push, then close the fingers at the end of the fall."""
    scene.play(release(world), run_time=duration * 0.25)
    scene.play(fall(world, 0, distance * 0.70), run_time=duration * 0.48)
    scene.play(fall(world, distance * 0.70, distance), close_grip(world),
               run_time=duration * 0.27)


class S00Hook(SpokenScene):
    def construct(self):
        world = tabletop()
        zero = filled_callout("0 cm", GOLD, p(3.66, READ_Y))
        self.add(world, schematic())
        self.at("Can a ruler", lead=0)
        self.play(FadeIn(zero), run_time=0.45)
        self.at("Watch this smooth")
        self.play(release(world), FadeOut(zero), run_time=0.40)
        self.play(fall(world, 0, 9), run_time=3.55)
        self.at("The fall lasts")
        self.play(fall(world, 9, 13.5), run_time=1.67)
        self.at("a second", lead=0.10)
        self.play(fall(world, 13.5, CATCH_CM), close_grip(world), run_time=0.43)
        self.at("Look at the number")
        self.play(Create(catch_edge()), run_time=0.98)
        self.finish()


class S01Title(TitleCard):
    LESSON = "How Fast Can You Catch a Ruler?"
    TITLE = "Catch a Ruler: Measuring the Signal Trip"

    def construct(self):
        world = tabletop(distance=CATCH_CM, grip=1, opening=1)
        title = T(self.TITLE.replace(": ", ":\n"), 42, TEXT, font=TITLE_FONT,
                  line_spacing=0.92).move_to(p(-1.43, 2.87))
        self.add(world, title)
        lift_from_catch(self, world, CATCH_CM, reach=0.49, lift=0.89)
        self.wait(max(0.05, self.narration_s - self.elapsed()))


class S02ThreeStepChain(SpokenScene):
    def construct(self):
        world = tabletop()
        self.add(world, schematic())
        self.at("Watch what happens", lead=0)
        self.play(release(world), run_time=0.43)
        self.play(fall(world, 0, 4.5), run_time=3.50)
        self.at("spot the drop")
        sensory_path = CubicBezier(p(-3.71, 1.32), p(-3.93, 1.27),
                                   p(-4.13, 1.56), p(-4.63, 1.57))
        sensory, travel = traveling_signal(sensory_path, BLUE)
        self.play(fall(world, 4.5, 8), travel, run_time=3.24)
        self.play(FadeOut(sensory), fall(world, 8, 8.4), run_time=0.36)
        self.at("the brain reads")
        brain = brain_region()
        self.play(fall(world, 8.4, 9.7), DrawBorderThenFill(brain), run_time=1.80)
        self.at("decides to grab")
        self.play(brain.animate.set_fill(TEAL, 0.84), fall(world, 9.7, 10.7),
                  run_time=1.58)
        self.play(FadeOut(brain), fall(world, 10.7, 11), run_time=0.36)
        self.at("The brain signals")
        motor_path = VMobject()
        motor_path.start_new_path(p(-4.57, 1.54))
        motor_path.add_cubic_bezier_curve_to(p(-4.80, 1.05), p(-4.43, 0.34), p(-4.32, -0.29))
        motor_path.add_cubic_bezier_curve_to(p(-4.12, -1.48), p(-3.14, -1.22), p(-1.96, -1.28))
        motor_path.add_cubic_bezier_curve_to(p(-0.32, -1.28), p(1.40, -1.27), p(2.08, -1.24))
        motor, travel = traveling_signal(motor_path, GREEN)
        self.play(fall(world, 11, 14), travel, run_time=4.10)
        self.play(FadeOut(motor), fall(world, 14, 14.6), run_time=0.43)
        self.at("pinch the fingers shut")
        self.play(fall(world, 14.6, CATCH_CM), close_grip(world), run_time=0.94)
        self.finish()


class S03CatchTime(SpokenScene):
    def construct(self):
        world = tabletop()
        release_mark, release_text, reaction, movement, reaction_text, movement_text, plus, bracket, total = timing_strip()
        self.add(world, schematic())
        self.at("Reaction time runs", lead=0)
        self.play(Create(release_mark), run_time=0.25)
        self.play(FadeIn(reaction_text), run_time=0.42)
        self.at("from release")
        self.play(FadeIn(release_text), release(world), run_time=0.34)
        self.play(GrowFromEdge(reaction, LEFT), fall(world, 0, 7.5), run_time=1.25)
        self.at("start to respond", lead=0)
        initial_movement = movement.copy().stretch(0.27, 0, about_point=movement.get_left())
        self.play(GrowFromEdge(initial_movement, LEFT), fall(world, 7.5, 10.5),
                  close_grip(world, 0.27), run_time=2.10)
        self.at("Fingers need")
        self.play(FadeIn(movement_text), Transform(initial_movement, movement),
                  fall(world, 10.5, CATCH_CM), close_grip(world), run_time=2.54)
        movement = initial_movement
        self.at("Add reaction time")
        self.play(reaction.animate.set_fill(CORAL, 1), run_time=0.76)
        self.at("and movement time")
        self.play(FadeIn(plus), reaction.animate.set_fill(CORAL, 0.65),
                  movement.animate.set_fill(CORAL, 1), run_time=0.69)
        self.at("get catch time")
        self.play(movement.animate.set_fill(CORAL, 0.65), Create(bracket), run_time=0.53)
        self.play(FadeIn(total), run_time=0.36)
        self.at("From zero")
        timeline = VGroup(release_mark, release_text, reaction, movement,
                          reaction_text, movement_text, plus, bracket, total)
        self.play(FadeOut(timeline), *reset_drop(world, CATCH_CM), run_time=0.43)
        quiet_catch(self, world, distance=7, duration=0.64)
        short_mark = catch_edge()
        self.play(Create(short_mark), run_time=0.24)
        self.wait(0.4)
        self.play(FadeOut(short_mark), *reset_drop(world, 7), run_time=0.39)
        quiet_catch(self, world, distance=15, duration=1.03)
        long_mark = catch_edge()
        self.play(Create(long_mark), run_time=0.28)
        self.wait(0.4)
        self.play(FadeOut(long_mark), *reset_drop(world, 15), run_time=0.52)
        self.at("30 centimeters takes")
        guide = Line(p(3.30, READ_Y + 30 * CM), p(3.84, 2.66),
                     color=CORAL, stroke_width=4)
        label = filled_callout("30 cm ≈ 0.25 s", CORAL, p(3.40, 2.12))
        clear_hand = holding_hand(opening=1).shift(RIGHT * 0.35)
        self.play(Transform(world.adult, clear_hand), Create(guide), run_time=0.64)
        self.at("about a quarter")
        self.play(FadeIn(label), run_time=0.60)
        self.finish()


class S04SteadySetup(SpokenScene):
    def construct(self):
        world = tabletop()
        self.add(world, schematic())
        self.at("A fair test", lead=0)
        focus, zoom = p(0, 1.0), 1.05
        self.play(world.animate.scale(zoom, about_point=focus), run_time=1.46)

        def project(point):
            return focus + zoom * (point - focus)

        ruler_left = RULER_X - RULER_W / 2
        self.at("Use a smooth")
        edge = RoundedRectangle(width=0.10, height=4.30, corner_radius=0.045,
                                stroke_width=0, fill_color=GREEN, fill_opacity=0.80)
        edge.move_to(p(ruler_left, READ_Y + 15 * CM)).scale(zoom, about_point=focus)
        ruler_body = world.ruler[0]
        self.play(GrowFromEdge(edge, UP), ruler_body.animate.set_fill("#FFE29A"),
                  run_time=1.83)
        self.at("Drop it straight")
        self.play(FadeOut(edge), ruler_body.animate.set_fill(GOLD), run_time=0.23)
        drop_path = Arrow(project(p(3.61, 2.62)), project(p(3.61, -2.51)),
                          buff=0, color=CORAL, stroke_width=5)
        open_hand = holding_hand(opening=1).scale(zoom, about_point=focus)
        self.play(Transform(world.adult, open_hand), run_time=0.33)
        self.play(GrowArrow(drop_path), fall(world, 0, 9, zoom), run_time=1.67)
        self.play(FadeOut(drop_path), world.ruler.animate.shift(UP * 9 * CM * zoom),
                  Transform(world.adult, holding_hand().scale(zoom, about_point=focus)),
                  run_time=0.72)
        self.at("rest a forearm")
        flat = world[2][-1].copy().set_fill(GREEN, 0.88).set_stroke(GREEN, width=4)
        self.play(GrowFromEdge(flat, LEFT), run_time=1.78)
        self.at("Line up zero")
        self.play(FadeOut(flat), run_time=0.23)
        zero = filled_callout("0 cm", GREEN, project(p(3.68, READ_Y)))
        alignment = catch_edge(GREEN).scale(zoom, about_point=focus)
        self.play(Create(alignment), run_time=0.72)
        self.play(FadeIn(zero), run_time=0.40)
        self.at("leaving a gap")
        gap = Line(project(p(ruler_left - 0.16, -1.23)), project(p(ruler_left - 0.03, -1.23)),
                   color=GREEN, stroke_width=5)
        gap_label = filled_callout("Air gap", GREEN, project(p(3.68, READ_Y)))
        self.play(FadeOut(alignment), GrowFromCenter(gap), swap(zero, gap_label, run_time=0.75))
        self.at("Read the catch")
        self.play(FadeOut(gap), FadeOut(gap_label), Transform(world.adult, open_hand), run_time=0.24)
        shut = catching_fingers(grip=1).scale(zoom, about_point=focus)
        self.play(fall(world, 0, 12, zoom), run_time=0.25)
        self.play(fall(world, 12, CATCH_CM, zoom), Transform(world.grip, shut), run_time=0.24)
        self.play(Create(alignment), run_time=0.64)
        self.play(FadeOut(alignment), world.animate.scale(1 / zoom, about_point=focus), run_time=0.42)
        self.finish()


class S05SilentDropAndGuidingIdea(SpokenScene):
    def construct(self):
        world = tabletop(distance=CATCH_CM, grip=1, opening=1)
        tag = schematic()
        self.add(world, tag)
        self.at("Wait quietly", lead=0)
        self.play(*reset_drop(world, CATCH_CM), run_time=0.45)
        time = ValueTracker(0)
        center = p(4.91, 0.50)
        clock = dial(time, center, radius=1.32, color=CORAL,
                     fmt="{:.1f} s", scale=5, size=33)
        sweep = always_redraw(lambda: Sector(
            radius=1.30, start_angle=PI, angle=-PI * max(0.001, time.get_value()),
            arc_center=center, stroke_width=0, fill_color=CORAL, fill_opacity=0.45,
        ))
        label = T("Silent wait: 2–5 s", 29, CORAL).move_to(p(center[0], -0.71))
        self.add(sweep, clock)
        self.play(time.animate.set_value(0.40), run_time=0.77, rate_func=linear)
        self.at("to five seconds")
        self.play(FadeIn(label), time.animate.set_value(0.76), run_time=1.66,
                  rate_func=linear)
        self.at("Vary the wait")
        self.play(time.animate.set_value(1), run_time=1.15, rate_func=linear)
        self.at("Your voice gives")
        self.play(FadeOut(VGroup(sweep, clock, label)), run_time=0.25)
        voice = speech_wave()
        self.play(LaggedStart(*(Create(arc) for arc in voice), lag_ratio=0.38), run_time=1.52)
        self.at("get ready or grab")
        self.play(close_grip(world, 0.23), run_time=0.55)
        self.play(FadeOut(voice), close_grip(world, 0), run_time=0.62)
        self.at("Even a twitch")
        twitch = VMobject(stroke_color=CORAL, stroke_width=5.5)
        twitch.set_points_as_corners([p(2.92, 3.39), p(2.72, 3.46),
                                      p(2.79, 3.56), p(2.57, 3.62)])
        self.play(Create(twitch), Transform(world.adult, holding_hand(opening=0.22)),
                  run_time=0.54)
        self.at("give away the drop")
        self.play(FadeOut(twitch), release(world), run_time=0.28)
        self.play(fall(world, 0, 9), run_time=0.60)
        self.play(*reset_drop(world, 9), run_time=0.51)
        self.at("keep the setup")
        self.wait(0.57)
        quiet_catch(self, world, duration=1.03)
        self.at("middle of five")
        self.play(FadeOut(world), FadeOut(tag), run_time=0.23)
        back, slots = sheet_back(), strip_slots()
        self.add(back)
        self.play(LaggedStart(*(FadeIn(slot) for slot in slots), lag_ratio=0.23),
                  run_time=1.30)
        self.finish()


class S06FiveTriesAndMedian(SpokenScene):
    def construct(self):
        back, slots = sheet_back(), strip_slots()
        self.add(back, *slots)
        self.at("Why record five", lead=0)
        self.play(LaggedStart(*(slot.animate.set_fill(GOLD, 0.45) for slot in slots),
                              lag_ratio=0.26), run_time=2.24)
        self.at("One grab might")
        self.play(*(slot.animate.set_fill(GOLD, 0.12) for slot in slots[1:]),
                  slots[0].animate.set_fill(GOLD, 0.88), run_time=0.99)
        self.at("The median is")
        self.play(LaggedStart(*(slot.animate.set_fill(GOLD, 0.52) for slot in slots),
                              lag_ratio=0.25), run_time=2.14)
        self.at("put all five in order")
        self.play(LaggedStart(*(slot.animate.set_fill(GOLD, 0.12) for slot in slots),
                              lag_ratio=0.21), run_time=1.18)
        self.at("Here are five")
        head = sheet_heading(EXAMPLES)
        self.play(Write(head), run_time=1.69)
        values = [entry_text(value, strip_point(i), size=65) for i, value in enumerate(TRIALS)]

        def record(i):
            self.play(FadeIn(values[i]), slots[i].animate.set_fill(GOLD, 0.26),
                      run_time=0.32)

        self.at("22 18 20")
        record(0)
        self.at("18 20 16")
        record(1)
        self.at("20 16 19")
        record(2)
        self.at("16 19 Order")
        record(3)
        self.at("19 Order")
        record(4)
        self.at("Order them smallest")
        staging = [p(slot.get_x(), 2.0) for slot in slots]
        self.play(LaggedStart(*(
            AnimationGroup(Transform(slot, sheet_slot(at)),
                           Transform(label, entry_text(value, at)))
            for slot, label, value, at in zip(slots, values, TRIALS, staging)
        ), lag_ratio=0.20), run_time=1.74)

        def put_in_order(value, rank):
            i = TRIALS.index(value)
            destination = ordered_point(rank)
            transit = p(values[i].get_x(), destination[1])
            self.play(slots[i].animate.move_to(transit),
                      values[i].animate.move_to(transit), run_time=0.19)
            self.play(Transform(slots[i], sheet_slot(destination, wide=True)),
                      values[i].animate.move_to(destination), run_time=0.26)

        self.at("16 18 19")
        put_in_order(16, 0)
        self.at("18 19 20")
        put_in_order(18, 1)
        self.at("19 20 22")
        put_in_order(19, 2)
        self.at("20 22 Circle")
        put_in_order(20, 3)
        self.at("22 Circle")
        put_in_order(22, 4)
        self.at("Circle the third")
        median = values[TRIALS.index(19)]
        middle_slot = slots[TRIALS.index(19)]
        ring = middle_ring(median)
        self.play(Create(ring), middle_slot.animate.set_fill(PURPLE, 0.22), run_time=0.99)
        self.at("The median is 19")
        self.play(ring.animate.set_stroke(width=6.5),
                  Transform(middle_slot, emphasized_middle()),
                  median.animate.set_color(TEXT), run_time=1.14)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        back, slots, values = ordered_sheet()
        head = sheet_heading(EXAMPLES)
        values[2].set_color(TEXT)
        slots[2].become(emphasized_middle())
        ring = middle_ring(values[2]).set_stroke(width=6.5)
        self.add(back, *slots, *values, head, ring)
        self.at("Suppose the ruler", lead=0)
        self.play(FadeOut(ring), values[2].animate.set_color(GOLD),
                  Transform(slots[2], sheet_slot(ordered_point(2), wide=True)), run_time=0.62)
        self.at("marked 22")
        self.play(slots[4].animate.set_fill(GOLD, 0.86),
                  values[4].animate.set_color(INK), run_time=0.75)
        self.at("Write past 30")
        missed = entry_text("past 30", ordered_point(4), TEXT)
        self.play(swap(values[4], missed, run_time=1.13),
                  slots[4].animate.set_stroke(CORAL, width=3).set_fill(CORAL, 0.20))
        self.at("the largest end")
        self.play(slots[4].animate.set_fill(GOLD, 0.12), run_time=0.85)
        self.at("Does the middle")
        self.play(FadeOut(head), run_time=0.27)
        plate, question = predict_question()
        plate.set_fill("#171A20", 1)
        self.play(FadeIn(plate), run_time=0.28)
        self.play(Write(question, rate_func=linear), run_time=1.40)
        self.at("stay at 19", lead=0)
        self.play(plate.animate.set_fill("#806330", 1), run_time=2.39, rate_func=rush_into)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        back, slots, values = ordered_sheet(missed=True)
        self.add(back, *slots, *values, predict_question())
        self.wait(4.5)


class S09Reveal(SpokenScene):
    def construct(self):
        back, slots, values = ordered_sheet(missed=True)
        question = predict_question()
        self.add(back, *slots, *values, question)
        self.at("It stays at", lead=0)
        self.play(swap(question, sheet_heading(ORDER_HEADER), run_time=0.56))
        self.at("at 19 centimeters")
        self.play(slots[2].animate.set_fill(PURPLE, 0.32), run_time=0.85)
        self.at("Count up the")
        self.play(LaggedStart(*(slot.animate.set_fill(GOLD, 0.23) for slot in slots),
                              lag_ratio=0.17), run_time=1.35)

        def show_rank(i):
            center = ordered_point(i)
            rank = M(str(i + 1), 30, INK).move_to(center + LEFT * 1.56).set_z_index(1)
            self.play(FadeIn(rank), slots[i].animate.set_fill(GOLD, 0.81),
                      values[i].animate.set_color(INK), run_time=0.21)
            self.play(slots[i].animate.set_fill(GOLD, 0.12), rank.animate.set_color(TEXT),
                      values[i].animate.set_color(TEXT if i == 4 else GOLD), run_time=0.20)
            return rank

        self.at("16 18")
        show_rank(0)
        self.at("18 19")
        show_rank(1)
        self.at("19 20")
        show_rank(2)
        self.at("20 then past")
        show_rank(3)
        self.at("then past 30")
        final_rank = show_rank(4)
        self.at("The third entry")
        ring = middle_ring(values[2])
        self.play(Create(ring), values[2].animate.set_color(TEXT),
                  Transform(slots[2], emphasized_middle()), run_time=1.12)
        self.at("Only the largest")
        self.play(slots[4].animate.set_stroke(CORAL, width=6).set_fill(CORAL, 0.75),
                  values[4].animate.set_color(INK), final_rank.animate.set_color(INK),
                  run_time=0.77)
        self.at("the third entry stayed")
        self.play(slots[4].animate.set_stroke(CORAL, width=3).set_fill(GOLD, 0.12),
                  values[4].animate.set_color(TEXT), final_rank.animate.set_color(TEXT),
                  ring.animate.set_stroke(width=6.5), run_time=0.83)
        self.finish()


class S10FairComparisons(SpokenScene):
    def construct(self):
        world, tag = tabletop(), schematic()
        self.add(world, tag)
        self.at("steady countdown")
        count = [M(str(n), 41, CORAL).move_to(p(4.62, 2.38)) for n in (3, 2, 1)]
        self.play(FadeIn(count[0]), run_time=0.24)
        self.play(swap(count[0], count[1], run_time=0.29))
        self.play(FadeOut(count[1]), run_time=0.14)
        self.play(FadeIn(count[2]), release(world), run_time=0.16)
        self.play(fall(world, 0, 5), run_time=0.30)
        self.play(fall(world, 5, 7), close_grip(world), run_time=0.22)
        self.play(FadeOut(count[2]), *reset_drop(world, 7), run_time=0.53)
        self.at("a quiet wait")
        self.wait(0.34)
        quiet_catch(self, world, duration=0.95)
        self.at("Stay silent while")
        self.play(*reset_drop(world, CATCH_CM), run_time=0.60)
        self.at("names animals")
        bubble = boxed_label("Dog!", color=TEXT, size=31, fill_opacity=0.12,
                             box=(1.43, 0.70)).move_to(p(-1.88, 1.05))
        tail = Line(p(-2.67, 1.04), p(-3.07, 0.89), color=TEXT, stroke_width=2.5)
        self.play(FadeIn(bubble), Create(tail), run_time=0.53)
        self.at("during five more drops")
        quiet_catch(self, world, duration=1.04)
        self.play(FadeOut(VGroup(tail, bubble)), run_time=0.34)
        self.at("Compare with your")
        panels = TwoPanel("Quiet", "Naming animals", colors=(GOLD, GOLD),
                          top=2.87, bottom=-2.80, width=12.0, size=38)
        blanks = VGroup(*(panels.put(sheet_slot(ORIGIN, wide=True, height=1.18), side)
                          for side in ("left", "right")))
        back = sheet_back()
        self.play(FadeOut(world), FadeOut(tag), run_time=0.25)
        self.add(back)
        self.play(FadeIn(panels), run_time=0.68)
        self.play(LaggedStart(*(FadeIn(blank) for blank in blanks), lag_ratio=0.32), run_time=0.78)
        self.at("Trade seats")
        self.play(FadeOut(VGroup(back, panels, blanks)), run_time=0.27)
        self.add(world, tag)
        self.play(*reset_drop(world, CATCH_CM), run_time=0.41)
        swapped = tabletop(swapped=True)
        self.play(Transform(world[0], swapped[0]), Transform(world[2], swapped[2]),
                  Transform(world.grip, swapped.grip), Transform(world.adult, swapped.adult),
                  run_time=0.57)
        alignment = catch_edge(GREEN)
        self.play(Create(alignment), FadeIn(zero_label()), run_time=0.60)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        world, tag = tabletop(swapped=True), schematic()
        mark = catch_edge()
        self.add(world, tag)
        self.at("Read the catch", lead=0)
        quiet_catch(self, world, duration=0.58)
        self.play(Create(mark), run_time=0.41)
        self.at("in centimeters")
        unit = T("cm", 30, GOLD).move_to(p(RULER_X + RULER_W / 2 + 0.38, READ_Y), aligned_edge=LEFT)
        self.play(FadeIn(unit), run_time=0.53)
        self.at("Keep the setup")
        self.play(FadeOut(mark), FadeOut(unit), *reset_drop(world, CATCH_CM), run_time=1.09)
        self.at("order five quiet")
        back, slots, values = ordered_sheet()
        head = sheet_heading(ORDER_HEADER)
        self.play(FadeOut(world), FadeOut(tag), run_time=0.22)
        self.add(back, head)
        self.play(LaggedStart(*(FadeIn(VGroup(slot, value))
                                for slot, value in zip(slots, values)), lag_ratio=0.24),
                  run_time=1.47)
        self.at("circle the middle")
        ring = middle_ring(values[2])
        self.play(Create(ring), values[2].animate.set_color(PURPLE), run_time=0.97)
        self.at("Grab a smooth")
        self.play(FadeOut(VGroup(back, *slots, *values, head, ring)), run_time=0.26)
        world = tabletop(CATCH_CM, grip=1, opening=1, swapped=True)
        self.add(world, tag)
        lift_from_catch(self, world, CATCH_CM)
        self.at("test your guesses")
        quiet_catch(self, world, duration=1.26)
        self.at("It's a science game")
        lift_from_catch(self, world, CATCH_CM, reach=0.75, lift=1.62)
        self.finish()


class S12End(EndCard):
    LINE = "Compare catch times with steady drops and the middle of five."
