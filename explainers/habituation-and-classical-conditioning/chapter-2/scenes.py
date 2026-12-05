"""How Cues Predict Outcomes. The same kitchenette carries every schematic.

Colour map: amber = repeated fan cue, cyan = predictive chime, gold = food,
green = learned response, violet = setting. Slate is the room and its furniture.
"""
from bp_parts import *
from bp_style import EndCard

AMBER = "#F5AC59"
CYAN = BLUE
VIOLET = "#A888E0"
WALL = "#242036"
TILE = "#382F4B"
PANEL = "#302942"
LANE = "#443852"
CUE_LANE = "#365871"
FOOD_LANE = "#685445"
SKIN = "#E9AC86"
HAIR = "#392D42"
FAN_HUB = np.array([-4.47, 1.08, 0])
PLATE_AT = (1.53, -1.19, 0)
RESPONSE_AT = (-4.15, -1.04, 0)
HOME_RESPONSE = np.array([1.83, -0.05, 0])
UPPER = 0.67
LOWER = -1.49
CUE_START = -0.25
CUE_END = 5.44
GAP_END = 2.32
FOOD_TIME = 4.18
QUESTION = "Which builds stronger learning?"


def rect(w, h, x, y, color, radius=0):
    if radius:
        shape = RoundedRectangle(width=w, height=h, corner_radius=min(radius, w / 2, h / 2))
    else:
        shape = Rectangle(width=w, height=h)
    return shape.set_stroke(width=0).set_fill(color, opacity=1).move_to([x, y, 0])


def oval(w, h, x, y, color):
    return Ellipse(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, y, 0])


def backsplash(new=False):
    """Only this part of the room changes when the chime is tested elsewhere."""
    color = "#38344F" if new else WALL
    wall = rect(12.8, 5.12, 0, 0.46, color, 0.14)
    tiles = VGroup()
    if new:
        for x in (-5.72, -4.09, -2.46, -0.82, 0.82, 2.46, 4.09, 5.72):
            for y in (-0.94, 0.55, 2.03):
                tiles.add(VGroup(*[
                    Line([x - 0.51, y - 0.28, 0], [x, y + 0.21, 0]),
                    Line([x, y + 0.21, 0], [x + 0.51, y - 0.28, 0]),
                ]).set_stroke("#514767", width=3))
    else:
        for y in (-0.42, 0.62, 1.66):
            tiles.add(Line([-6.35, y, 0], [6.35, y, 0], color=TILE, stroke_width=0.65))
        for row in range(4):
            bottom = -1.59 + 1.05 * row
            for x in (-4.95, -2.97, -0.99, 0.99, 2.97, 4.95):
                offset = 0.56 if row % 2 else 0
                tiles.add(Line([x + offset, bottom, 0], [x + offset, bottom + 1.02, 0],
                               color=TILE, stroke_width=0.65))
    return VGroup(wall, tiles).set_z_index(-4)


def setting_outline():
    return RoundedRectangle(width=13.16, height=5.36, corner_radius=0.18,
                            color=VIOLET, stroke_width=4).move_to([0, 0.50, 0]).set_z_index(-3)


# Shared illustrations from the companion lesson film.
def pt(x, y):
    return np.array([x, y, 0.0])


def kitchen_rect(w, h, x, y, fill, edge=None, rounding=0.15):
    return RoundedRectangle(
        width=w, height=h, corner_radius=rounding, fill_color=fill,
        fill_opacity=1, stroke_color=edge or fill, stroke_width=2.4 if edge else 0,
    ).move_to(pt(x, y))


def ellipse(w, h, x, y, fill, edge=None):
    return Ellipse(
        width=w, height=h, fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2.4 if edge else 0,
    ).move_to(pt(x, y))


def path(points, color, width=5, closed=False, fill=None):
    line = VMobject(stroke_color=color, stroke_width=width)
    line.set_points_smoothly([pt(*p) for p in points])
    if closed:
        line.close_path()
    if fill:
        line.set_fill(fill, opacity=1)
    return line


def kitchen_fan():
    """The housing stays fixed. Only the fan's actual rotor spins."""
    x, y, _ = FAN_HUB
    stem = kitchen_rect(0.40, 1.72, x, -0.73, "#80563B", AMBER)
    base = ellipse(2.58, 0.36, x, -1.46, "#B37B49", AMBER)
    shell = Circle(radius=2.02, color=AMBER, stroke_width=6,
                   fill_color="#624330", fill_opacity=1).move_to(FAN_HUB)
    inner = Circle(radius=1.80, color="#A36F45", stroke_width=3,
                    fill_color="#36283A", fill_opacity=1).move_to(FAN_HUB)
    blade = path(
        [(x + .12, y + .12), (x + .34, y + 1.37), (x + .92, y + 1.47),
         (x + 1.11, y + 1.07), (x + .76, y + .51), (x + .12, y + .12)],
        AMBER, width=2, closed=True, fill="#D88B4D",
    )
    rotor = VGroup(*(blade.copy().rotate(i * TAU / 3, about_point=FAN_HUB) for i in range(3)))
    hub = ellipse(.68, .68, x, y, AMBER, "#FFE0A7")
    grille = VGroup(*(Arc(radius=r, start_angle=0, angle=TAU, arc_center=FAN_HUB,
                          color="#B78561", stroke_width=1.4).set_stroke(opacity=.47)
                      for r in (1.01, 1.39, 1.66)))
    result = VGroup(stem, base, shell, inner, rotor, grille, hub)
    result.rotor = rotor
    return result


def kitchen_student():
    """Seated profile, with a head that can orient independently of the torso."""
    chair = kitchen_rect(1.83, 1.48, -.47, -.84, "#3C3051", "#776599", .25)
    torso = path(
        [(-1.32, -1.56), (-1.14, -.76), (-.79, -.40), (-.35, -.27),
         (.19, -.43), (.64, -.85), (.81, -1.56), (-1.32, -1.56)],
        "#C4A8ED", width=3, closed=True, fill="#785BA7",
    )
    arm = path([(-.82, -.83), (-.74, -1.43), (.09, -1.46), (.76, -1.45)],
               "#AB8ED6", 15)
    hand = ellipse(.53, .24, .82, -1.42, SKIN)
    neck = kitchen_rect(.53, .85, -.27, .03, "#C88971")
    hair = ellipse(1.93, 2.25, -.29, 1.28, HAIR, "#876889")
    face = path(
        [(-.94, 1.55), (-.48, 2.12), (.22, 2.07), (.56, 1.52),
         (.64, 1.18), (.88, .88), (.64, .72), (.60, .41), (.22, .22),
         (-.44, .31), (-.84, .74), (-.94, 1.55)],
        SKIN, width=0, closed=True, fill=SKIN,
    )
    fringe = path(
        [(-1.16, 1.08), (-1.12, 1.95), (-.63, 2.38), (.12, 2.30), (.56, 1.82),
         (.08, 1.82), (-.54, 1.49), (-.80, .87), (-1.16, 1.08)],
        HAIR, width=0, closed=True, fill=HAIR,
    )
    ear = ellipse(.36, .51, -.62, .94, "#D18E76", SKIN)
    eye = ellipse(.16, .20, .41, 1.25, HAIR)
    mouth = path([(.49, .58), (.56, .56), (.62, .58)], HAIR, 2)
    head = VGroup(neck, hair, face, fringe, ear, eye, mouth)
    body = VGroup(chair, torso, arm, hand)
    return VGroup(body, head), head


def kitchen_microwave(other=False):
    """Both faces occupy the same opening and keep the same chime origin."""
    body = kitchen_rect(3.85, 4.57, 4.62, .67, "#33314A", "#AE9AC8", .25)
    feet = VGroup(kitchen_rect(.48, .15, 3.20, -1.54, "#706381", rounding=.05),
                  kitchen_rect(.48, .15, 6.05, -1.54, "#706381", rounding=.05))
    trim = kitchen_rect(2.76, 3.64, 4.19, .72, "#585070" if other else "#47405D", rounding=.21)
    window = kitchen_rect(2.33, 2.49, 4.16, .94, "#25273D", "#8580A7", .24 if other else .17)
    inset = kitchen_rect(1.94, 1.97, 4.16, .94, "#30334F", rounding=.16)
    handle = kitchen_rect(1.40, .16, 4.16, -.69, "#B3A7CB", rounding=.06)
    control = kitchen_rect(.58, 3.64, 5.97, .72, "#25273D", rounding=.12)
    lamp = kitchen_rect(.36, .18, 5.97, 1.98, "#365D72", CYAN, .06)
    if other:
        buttons = VGroup(*(kitchen_rect(.30, .15, 5.97, y, "#767799", rounding=.06)
                           for y in (1.41, 1.03, .65, .27)))
    else:
        buttons = VGroup(ellipse(.37, .37, 5.97, 1.30, "#767799", "#AAA5C7"),
                         *(ellipse(.15, .15, 5.97, y, "#767799") for y in (.77, .42, .07)))
    return VGroup(feet, body, trim, window, inset, handle, control, lamp, buttons)


def kitchen_response(position, hunger=False, strength=1):
    x, y, _ = position
    if hunger:
        ink = path(
            [(x - .12, y + .31), (x - .08, y + .09), (x + .10, y + .13),
             (x + .29, y + .15), (x + .35, y - .11), (x + .12, y - .34),
             (x - .19, y - .30), (x - .27, y - .11), (x - .13, y -.02)],
            GREEN, width=5,
        )
    else:
        ink = VGroup(
            path([(x + .30, y + .26), (x + .03, y + .20), (x - .20, y + .02)], GREEN, 5),
            Line(pt(x - .20, y + .02), pt(x - .18, y + .20), color=GREEN, stroke_width=5),
            Line(pt(x - .20, y + .02), pt(x - .01, y + .03), color=GREEN, stroke_width=5),
        )
    ring = Circle(radius=.54, color=GREEN, stroke_width=3, fill_color="#1D322C", fill_opacity=1).move_to(position)
    return VGroup(ring, ink).scale(.65 + .35 * strength).set_opacity(strength)


def kitchenette(overview=False):
    """The counter and appliance are fixed. The inset leaves the student at left."""
    rear = backsplash()
    counter = VGroup(rect(12.96, 1.92, 0, -2.60, "#39344D", 0.14),
                     rect(12.96, 0.20, 0, -1.65, "#75648D", 0.09))
    fan_picture = kitchen_fan()
    person, _ = kitchen_student()
    appliance = kitchen_microwave()
    if not overview:
        compact_hub = pt(-5.76, -0.60)
        fan_picture.scale(0.35, about_point=FAN_HUB).shift(compact_hub - FAN_HUB)
        person.scale(0.72).move_to([-4.17, -0.67, 0])
        appliance.set_stroke(width=0)
    foreground = VGroup(counter, fan_picture, person, appliance).set_z_index(-2)
    room = VGroup(rear, foreground)
    room.rear, room.blades = rear, fan_picture.rotor
    return room


def plate(at):
    x, y, _ = at
    return VGroup(oval(1.98, 0.54, x, y, "#BBA8D5"),
                  oval(1.70, 0.37, x, y + 0.025, "#615775"),
                  oval(1.40, 0.26, x, y + 0.02, "#39344D")).set_z_index(4)


def food(at, outline=False, scale=1):
    """A slice of toast, solid for actual food and outlined for expected food."""
    crust = Polygon([-0.50, -0.28, 0], [0.51, -0.28, 0], [0.48, 0.09, 0],
                    [0.55, 0.28, 0], [0.33, 0.51, 0], [0, 0.56, 0],
                    [-0.34, 0.51, 0], [-0.55, 0.28, 0], [-0.47, 0.09, 0],
                    stroke_color=GOLD, stroke_width=4,
                    fill_color=GOLD, fill_opacity=0.12 if outline else 1).round_corners(0.11)
    picture = VGroup(crust)
    if not outline:
        picture.add(oval(0.13, 0.085, -0.20, 0.29, "#876229"),
                    oval(0.08, 0.074, 0.19, 0.16, "#876229"),
                    oval(0.09, 0.061, -0.04, -0.04, "#876229"))
    return picture.scale(scale).move_to(np.array(at) + UP * 0.35 * scale).set_z_index(5)


def chime(x, y, direction=RIGHT):
    """Same radiating marks for every instance of the microwave chime."""
    arcs = VGroup(*[Arc(radius=r, start_angle=-0.83, angle=1.66,
                       stroke_color=CYAN, stroke_width=6) for r in (0.23, 0.48, 0.74)])
    if direction is LEFT:
        arcs.flip(UP)
    return arcs.move_to([x, y, 0]).set_z_index(6)


def ring_chime(x0=3.06, x1=1.10, y=1.30, duration=1.55, direction=LEFT, scale=1.65):
    pulse = chime(x0, y, direction).scale(scale)
    travel = pulse.animate(run_time=duration * 0.64, rate_func=linear).set_x(x1)
    return Succession(FadeIn(pulse, run_time=duration * 0.16), travel,
                      FadeOut(pulse, run_time=duration * 0.20))


def hunger(size=1, overview=False):
    at = HOME_RESPONSE if overview else RESPONSE_AT
    return kitchen_response(at, hunger=True).scale(1.28 * size).move_to(at).set_z_index(7)


def safety_signal():
    label = boxed_label("Safety signal", CYAN, size=31)
    label.box.set_fill("#243448", opacity=1)
    return label.move_to([0.35, 1.14, 0]).set_z_index(8)


def title(text, color=TEXT):
    return fit_text(text, max_w=8.12, size=35, min_size=30, color=color, max_lines=1,
                    weight=BOLD).move_to([1.82, 2.62, 0]).set_z_index(7)


def schematic():
    return scope_tag(size=28, color=TEXT).shift(LEFT * 0.40 + UP * 0.13).set_z_index(7)


def board():
    return rect(9.25, 6.80, 1.82, -0.06, PANEL, 0.24).set_z_index(2)


def odds_row(y, with_chime):
    background = rect(8.68, 1.68, 1.82, y, LANE, 0.16).set_z_index(3)
    name = "With chime" if with_chime else "Without chime"
    label = T(name, 30, CYAN if with_chime else TEXT).move_to([-1.06, y, 0]).set_z_index(5)
    signal = chime(1.07, y) if with_chime else rect(0.57, 0.075, 1.08, y, GREY, 0.025).set_z_index(5)
    dish = plate((4.45, y - 0.20, 0))
    return VGroup(background, label, signal, dish)


def contingency_world():
    return kitchenette(), board(), odds_row(UPPER, True), odds_row(LOWER, False), schematic()


def row_food(y, x=4.45):
    return food((x, y - 0.20, 0), scale=1.20)


def odds_statement(text):
    return fit_text(text, max_w=6.65, size=31, min_size=28, color=GOLD, max_lines=1).move_to(
        [0.91, -2.99, 0]).set_z_index(7)


def timing_row(y, name, end=CUE_END, start=CUE_START, meal=FOOD_TIME):
    """A schematic lane with the food directly above its moment on the cue bar."""
    tray = rect(8.68, 1.73, 1.82, y, LANE, 0.16).set_z_index(3)
    label = T(name, 29, TEXT).move_to([-1.48, y, 0]).set_z_index(7)
    rail = Arrow([CUE_START, y - 0.56, 0], [5.78, y - 0.56, 0], color=GREY, buff=0,
                 stroke_width=2.4, tip_length=0.13).set_z_index(4)
    cyan_bar = rect(end - start, 0.36, (start + end) / 2, y - 0.25, CYAN, 0.10).set_z_index(5)
    dish = plate((meal, y + 0.10, 0)).scale(0.59)
    toast = food((meal, y + 0.07, 0), scale=0.78)
    stem = rect(0.08, 0.37, meal, y - 0.13, GOLD, 0.03).set_z_index(6)
    return VGroup(tray, label, rail, cyan_bar, dish, toast, stem)


def timing_question():
    return question_card(QUESTION, y=2.62, size=36, color=TEXT, max_w=8.2).move_to(
        [1.82, 2.62, 0]).set_z_index(7)


def timing_world():
    return kitchenette(), board(), schematic()


def comparison_tone(panel, color):
    return panel.set_fill(color, opacity=1)


def prediction_world():
    room, backing, scope = kitchenette(), board(), schematic()
    panels = TwoPanel("Expected", "Actual", top=1.90, bottom=-2.46, width=8.62, gap=0.32,
                      colors=(GOLD, TEXT), size=33).shift(RIGHT * 1.82).set_z_index(3)
    for frame in (panels.left_frame, panels.right_frame):
        comparison_tone(frame, LANE)
    expected_at = (panels.left_frame.get_x(), -0.30, 0)
    actual_at = (panels.right_frame.get_x(), -0.30, 0)
    return room, backing, scope, panels, expected_at, actual_at


class S00Hook(SpokenScene):
    def construct(self):
        room = kitchenette(overview=True)
        dish = plate(PLATE_AT)
        self.add(room, dish)
        self.at("A chime can")
        mark = hunger(overview=True)
        self.play(ring_chime(), Rotate(room.blades, -TAU * 1.3, about_point=FAN_HUB, rate_func=linear),
                  run_time=1.56)
        self.play(GrowFromCenter(mark), Rotate(room.blades, -TAU * 0.8, about_point=FAN_HUB, rate_func=linear),
                  run_time=0.96)
        self.at("Can it signal")
        self.play(Rotate(room.blades, -TAU, about_point=FAN_HUB, rate_func=linear), run_time=1.45)
        self.at("Hunger triggered")
        label = T("Learned hunger", 29, GREEN).move_to([1.50, -2.19, 0]).set_z_index(8)
        self.play(FadeIn(label), mark.animate.scale(1.32), run_time=0.69)
        self.at("by the chime")
        self.play(ring_chime(scale=2.34, duration=1.8), run_time=1.8)
        self.at("Watch what happens")
        self.play(FadeOut(mark), FadeOut(label), run_time=0.66)
        self.at("stays quiet")
        toast = food(PLATE_AT)
        self.play(FadeIn(toast, shift=LEFT * 1.30 + DOWN * 0.31), run_time=1.05)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How Cues Predict Outcomes"
    LESSON = "Habituation and Classical Conditioning"

    def setup(self):
        super().setup()
        dimmer = rect(13.45, 7.20, 0, 0, BG).set_fill(opacity=0.82).set_z_index(-0.5)
        # The title uses a flattened backdrop so the kitchen reads as one dim image.
        camera = Camera()
        camera.capture_mobjects([kitchenette(overview=True), plate(PLATE_AT).set_z_index(-1), dimmer])
        backdrop = ImageMobject(camera.pixel_array.copy())
        backdrop.stretch_to_fit_width(config.frame_width).stretch_to_fit_height(config.frame_height)
        self.add(backdrop.set_z_index(-1))


class S02Positive(SpokenScene):
    def construct(self):
        room, backing, upper, lower, scope = contingency_world()
        opening_plate = plate(PLATE_AT)
        self.add(room, opening_plate)
        self.at("Compare the chance")
        self.play(FadeIn(backing), FadeIn(upper[0]), ReplacementTransform(opening_plate, upper[3]), run_time=1.13)
        self.at("with the chime and without")
        self.play(FadeIn(upper[1]), FadeIn(upper[2]), run_time=0.66)
        self.at("and without it", lead=0.0)
        self.play(FadeIn(lower, shift=UP * 0.18), FadeIn(scope), run_time=0.66)
        self.at("That comparison is")
        heading = title("Contingency")
        self.play(FadeIn(heading), upper[0].animate.set_fill(CUE_LANE), lower[0].animate.set_fill("#3E4E64"), run_time=1.42)
        self.at("When food is more likely")
        toast = row_food(UPPER)
        relation = odds_statement("Food more likely with chime")
        self.play(ring_chime(1.55, 3.02, UPPER, duration=1.03, direction=RIGHT), run_time=1.03)
        self.play(FadeIn(toast, shift=RIGHT * 0.89), FadeIn(relation), run_time=1.06)
        self.at("raises your expectation")
        self.play(upper[0].animate.set_fill(FOOD_LANE), run_time=1.18)
        self.at("This is positive")
        positive = title("Positive contingency")
        self.play(swap(heading, positive, run_time=0.97), lower[0].animate.set_fill(LANE), run_time=0.97)
        self.at("a learned response can grow")
        mark = hunger()
        self.play(FadeOut(toast), upper[0].animate.set_fill(CUE_LANE),
                  ring_chime(1.55, 3.02, UPPER, duration=1.15, direction=RIGHT), run_time=1.15)
        self.play(GrowFromCenter(mark), run_time=0.68)
        self.finish()


class S03Zero(SpokenScene):
    def construct(self):
        room, backing, upper, lower, scope = contingency_world()
        previous = title("Positive contingency")
        relation = odds_statement("Food more likely with chime")
        mark = hunger()
        upper[0].set_fill(CUE_LANE)
        self.add(room, backing, upper, lower, scope, previous, relation, mark)
        self.at("Now suppose food")
        self.play(FadeOut(previous), FadeOut(mark), upper[0].animate.set_fill(LANE), run_time=0.64)
        self.at("is equally likely")
        equal = odds_statement("Food equally likely")
        zero = title("Zero contingency")
        self.play(swap(relation, equal, run_time=0.80), lower[0].animate.set_fill(CUE_LANE), run_time=0.80)
        self.at("with or without")
        self.play(FadeIn(zero), upper[0].animate.set_fill(CUE_LANE), run_time=0.66)
        self.at("Food can still follow")
        first = row_food(UPPER)
        later = row_food(LOWER)
        self.play(ring_chime(1.55, 3.02, UPPER, duration=1.10, direction=RIGHT), run_time=1.10)
        self.play(FadeIn(first, shift=RIGHT * 1.25), upper[0].animate.set_fill(FOOD_LANE), run_time=1.03)
        self.at("The sound adds no information")
        self.play(FadeIn(later, shift=RIGHT * 1.25), lower[0].animate.set_fill(FOOD_LANE), run_time=1.55)
        self.at("little or no anticipatory hunger")
        mark = hunger(0.36).set_opacity(0.48)
        self.play(GrowFromCenter(mark), upper[0].animate.set_fill(LANE),
                  lower[0].animate.set_fill(LANE), run_time=1.70)
        self.at("Researchers use this pattern")
        self.play(FadeOut(mark), FadeOut(zero), run_time=1.17)
        self.at("truly random control")
        control = title("Truly random control")
        self.play(FadeIn(control), lower[0].animate.set_fill(FOOD_LANE), run_time=0.97)
        self.at("scheduling cues and outcomes independently")
        self.play(FadeOut(first), ring_chime(1.55, 3.02, UPPER, direction=RIGHT, duration=1.63), run_time=1.63)
        self.finish()


class S04Negative(SpokenScene):
    def construct(self):
        room, backing, upper, lower, scope = contingency_world()
        old_title = title("Truly random control")
        equal = odds_statement("Food equally likely")
        last_food = row_food(LOWER)
        lower[0].set_fill(FOOD_LANE)
        self.add(room, backing, upper, lower, scope, old_title, equal, last_food)
        self.at("Keep the chime and food")
        self.play(FadeOut(old_title), FadeOut(equal), FadeOut(last_food), run_time=0.58)
        self.play(ring_chime(1.55, 3.02, UPPER, duration=1.45, direction=RIGHT),
                  upper[0].animate.set_fill(CUE_LANE), lower[0].animate.set_fill(LANE), run_time=1.45)
        self.at("If food still arrives")
        toast = row_food(LOWER)
        self.play(FadeIn(toast, shift=RIGHT * 1.25), lower[0].animate.set_fill(FOOD_LANE), run_time=1.92)
        self.at("signals a lower chance")
        lower_odds = odds_statement("Food less likely with chime")
        self.play(FadeIn(lower_odds), upper[0].animate.set_fill(LANE), run_time=1.75)
        self.at("That's negative contingency")
        heading = title("Negative contingency")
        self.play(FadeIn(heading), lower[0].animate.set_fill("#544453"), run_time=1.40)
        self.at("By predicting the outcome's absence")
        home_plate = plate(PLATE_AT)
        mark = hunger()
        self.play(FadeOut(VGroup(upper[1], lower[1], scope, heading, lower_odds)), run_time=0.53)
        self.play(FadeOut(VGroup(backing, upper[0], upper[2], upper[3], lower[0], lower[2], lower[3], toast)),
                  FadeIn(home_plate), FadeIn(mark), run_time=1.47)
        self.at("the chime can hold back")
        self.play(ring_chime(duration=2.02), mark.animate.scale(0.36).set_opacity(0.48), run_time=2.02)
        self.at("Researchers call that")
        self.play(FadeIn(safety_signal()), run_time=1.30)
        self.finish()


class S05Order(SpokenScene):
    def construct(self):
        room, backing, scope = timing_world()
        home_plate = plate(PLATE_AT)
        mark = hunger(0.36).set_opacity(0.48)
        safety = safety_signal()
        row = timing_row(UPPER, "Chime")
        expected = food((FOOD_TIME, UPPER + 0.07, 0), outline=True, scale=0.78)
        self.add(room, home_plate, mark, safety)
        self.at("A cue shapes responding")
        self.play(FadeOut(safety), FadeOut(mark), run_time=0.32)
        self.play(FadeIn(backing), FadeIn(row[0]), FadeIn(row[1]), FadeIn(row[2]), FadeIn(scope),
                  GrowFromEdge(row[3], LEFT), ReplacementTransform(home_plate, row[4]), run_time=1.25)
        self.at("by changing what you expect")
        self.play(FadeIn(expected), run_time=0.84)
        self.at("and the order helps")
        self.play(GrowFromEdge(row[6], UP), row[0].animate.set_fill(CUE_LANE), run_time=1.05)
        self.at("A chime that starts")
        self.play(Indicate(row[3], scale_factor=1, color="#B1E7FF"), run_time=1.25)
        self.at("before food and overlaps")
        self.play(ReplacementTransform(expected, row[5]), row[0].animate.set_fill(FOOD_LANE), run_time=1.31)
        self.at("gives advance warning")
        self.play(Indicate(row[6], scale_factor=1, color="#FFE0A7"), run_time=1.05)
        self.at("That's forward delay conditioning")
        heading = title("Forward delay conditioning")
        self.play(FadeIn(heading), row[0].animate.set_fill(CUE_LANE), run_time=1.38)
        self.at("It usually produces")
        result = hunger()
        self.play(GrowFromCenter(result), row[0].animate.set_fill(LANE), run_time=2.05)
        self.finish()


class S06PredictGap(SpokenScene):
    def construct(self):
        room, backing, scope = timing_world()
        top = timing_row(UPPER, "Chime")
        result = hunger()
        heading = title("Forward delay conditioning")
        self.add(room, backing, scope, top, result, heading)
        bottom = timing_row(LOWER, "Quiet gap", end=GAP_END)
        self.at("Keep the chime first")
        self.play(FadeOut(result), FadeOut(heading), FadeIn(bottom[0]), GrowFromEdge(bottom[2], LEFT), run_time=0.62)
        self.play(GrowFromEdge(bottom[3], LEFT), run_time=0.72)
        self.at("but end it before")
        self.play(FadeIn(bottom[4]), run_time=0.57)
        self.at("the food arrives")
        self.play(FadeIn(bottom[5], shift=RIGHT * 1.04), GrowFromEdge(bottom[6], UP), bottom[0].animate.set_fill(FOOD_LANE), run_time=1.22)
        self.at("Now a quiet gap")
        self.play(FadeIn(bottom[1]), bottom[0].animate.set_fill(CUE_LANE), run_time=1.50)
        self.at("the end of the chime")
        self.play(bottom[0].animate.set_fill(LANE), run_time=1.13)
        self.at("which timing usually builds")
        self.play(FadeIn(timing_question()), top[0].animate.set_fill(CUE_LANE),
                  bottom[0].animate.set_fill(CUE_LANE), run_time=1.46)
        self.at("The one with overlap")
        self.play(swap(top[1], timing_row(UPPER, "Overlap")[1], run_time=1.0),
                  top[0].animate.set_fill(FOOD_LANE), run_time=1.0)
        self.at("the one with a gap", lead=0.0)
        self.play(top[0].animate.set_fill(LANE), bottom[0].animate.set_fill("#758295"), run_time=0.73)
        self.play(bottom[0].animate.set_fill(LANE), run_time=0.88, rate_func=linear)
        self.finish()


class S07PredictHold(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*timing_world(), timing_row(UPPER, "Overlap"),
                 timing_row(LOWER, "Quiet gap", end=GAP_END), timing_question())
        self.wait(4.5)


class S08TraceBackward(SpokenScene):
    def construct(self):
        room, backing, scope = timing_world()
        top = timing_row(UPPER, "Overlap")
        bottom = timing_row(LOWER, "Quiet gap", end=GAP_END)
        question = timing_question()
        self.add(room, backing, scope, top, bottom, question)
        self.at("Overlap usually builds")
        answer = hunger(0.56).move_to([5.53, UPPER + 0.39, 0])
        self.play(top[0].animate.set_fill("#446B4D"), run_time=0.25, rate_func=linear)
        self.play(GrowFromCenter(answer), run_time=1.60)
        self.at("With a gap")
        self.play(FadeOut(VGroup(question, top, answer, bottom[5], bottom[6])), run_time=0.78)
        self.at("learning must bridge")
        line = ArcBetweenPoints([GAP_END + 0.12, LOWER - 0.23, 0], [FOOD_TIME - 0.41, LOWER + 0.27, 0],
                                angle=-0.35, color=CYAN, stroke_width=4)
        memory = DashedVMobject(line, num_dashes=9, dashed_ratio=0.52).set_z_index(6)
        self.play(Create(memory), bottom[0].animate.set_fill(CUE_LANE), run_time=2.85)
        self.at("That's trace conditioning")
        trace = title("Trace conditioning")
        self.play(FadeIn(trace), bottom[0].animate.set_fill("#3C4D65"), run_time=0.66)
        self.at("conditioning and learning", lead=0.28)
        gap_answer = hunger(0.29).move_to([5.53, LOWER + 0.39, 0])
        self.play(FadeOut(memory), FadeIn(bottom[5], shift=RIGHT * 0.78), FadeIn(bottom[6]),
                  bottom[0].animate.set_fill(FOOD_LANE), run_time=0.48)
        self.play(FadeIn(top), FadeIn(answer), GrowFromCenter(gap_answer), run_time=0.62)
        self.at("Backward order puts")
        backward = timing_row(LOWER, "Chime", start=1.60, meal=0.27)
        backward_title = title("Backward order")
        self.play(FadeOut(VGroup(top, answer, gap_answer, bottom[3], bottom[6], trace)), run_time=0.55)
        self.play(Transform(bottom[4], backward[4]), Transform(bottom[5], backward[5]),
                  swap(bottom[1], backward[1], run_time=1.05), bottom[0].animate.set_fill(LANE), run_time=1.52)
        self.add(backward[6])
        self.at("With no advance warning")
        self.play(GrowFromEdge(backward[3], LEFT), FadeIn(backward_title),
                  bottom[0].animate.set_fill(CUE_LANE), run_time=1.35)
        self.at("the chime usually draws")
        small = hunger(0.46)
        self.play(GrowFromCenter(small), run_time=1.10)
        self.at("or suppresses it")
        self.play(small.animate.scale(0.48).set_opacity(0.40), bottom[0].animate.set_fill(LANE), run_time=1.30)
        self.finish()


class S09PredictionError(SpokenScene):
    def construct(self):
        room, backing, scope, panels, expected_at, actual_at = prediction_world()
        previous = timing_row(LOWER, "Chime", start=1.60, meal=0.27)
        backward_title = title("Backward order")
        response = hunger(0.46 * 0.48).set_opacity(0.40)
        self.add(room, backing, scope, previous, backward_title, response)
        self.at("Timing and odds shape")
        self.play(FadeOut(VGroup(previous, backward_title, response)), run_time=0.75)
        expected_plate, actual_plate = plate(expected_at), plate(actual_at)
        self.play(FadeIn(panels), FadeIn(expected_plate), FadeIn(actual_plate), run_time=1.45)
        self.at("what you expect and what actually")
        actual_food = food(actual_at, scale=1.52)
        self.play(FadeIn(actual_food, shift=RIGHT * 0.91),
                  panels.right_frame.animate.set_fill(FOOD_LANE), run_time=1.45)
        self.at("called prediction error")
        error = title("Prediction error")
        self.play(FadeIn(error), panels.left_frame.animate.set_fill("#303C54"), run_time=1.48)
        self.at("A surprising outcome prompts")
        self.play(ring_chime(5.11, -0.86, -1.63, duration=2.02),
                  panels.left_frame.animate.set_fill(CUE_LANE), run_time=2.02)
        self.at("update what you expect")
        expected_food = food(expected_at, outline=True, scale=1.52)
        self.play(Create(expected_food), panels.left_frame.animate.set_fill("#564A50"), run_time=1.64)
        self.at("A fully predicted outcome")
        self.play(FadeOut(error), panels.left_frame.animate.set_stroke(GOLD, width=4.5).set_fill(FOOD_LANE),
                  panels.right_frame.animate.set_stroke(GOLD, width=4.5), run_time=0.76)
        match = title("Expectation matches outcome")
        self.play(FadeIn(match), run_time=1.30)
        self.finish()


class S10Extinction(SpokenScene):
    def construct(self):
        room, backing, scope, panels, expected_at, actual_at = prediction_world()
        panels.left_frame.set_stroke(GOLD, width=4.5)
        panels.right_frame.set_stroke(GOLD, width=4.5)
        comparison_tone(panels.left_frame, FOOD_LANE)
        comparison_tone(panels.right_frame, FOOD_LANE)
        ghost = food(expected_at, outline=True, scale=1.52)
        actual_food = food(actual_at, scale=1.52)
        expected_plate, actual_plate = plate(expected_at), plate(actual_at)
        match = title("Expectation matches outcome")
        self.add(room, backing, scope, panels, ghost, actual_food, expected_plate, actual_plate, match)
        self.at("If expected food fails")
        self.play(FadeOut(match), FadeOut(actual_food), panels.left_frame.animate.set_stroke(GOLD, width=2.5),
                  panels.right_frame.animate.set_stroke(TEXT, width=2.5).set_fill(LANE), run_time=0.62)
        self.play(ring_chime(5.11, -0.86, -1.63, duration=1.42), run_time=1.42)
        self.at("the outcome falls short")
        negative = title("Negative prediction error")
        mark = hunger()
        self.play(FadeIn(negative), GrowFromCenter(mark),
                  panels.right_frame.animate.set_fill("#303C54"), run_time=1.55)
        self.at("As chimes come without food")
        self.play(ring_chime(5.11, -0.86, -1.63, duration=1.90), mark.animate.scale(0.76), panels.right_frame.animate.set_fill(CUE_LANE), run_time=1.90)
        self.at("that error drives a decline")
        self.play(ring_chime(5.11, -0.86, -1.63, duration=1.73), mark.animate.scale(0.70), panels.right_frame.animate.set_fill("#303C54"), run_time=1.73)
        self.at("called extinction")
        extinction = title("Extinction")
        self.play(swap(negative, extinction, run_time=0.91))
        self.at("This new learning suppresses")
        self.play(ring_chime(5.11, -0.86, -1.63, duration=1.59),
                  mark.animate.scale(0.50).set_opacity(0.42), panels.left_frame.animate.set_fill(LANE), run_time=1.59)
        self.at("the old response and depends")
        self.play(FadeOut(panels.left_head), FadeOut(panels.right_head), FadeOut(scope), FadeOut(extinction), run_time=0.41)
        self.play(FadeOut(VGroup(backing, panels.left_frame, panels.right_frame, ghost, expected_plate, actual_plate, room, mark)),
                  FadeIn(kitchenette(overview=True)), FadeIn(plate(PLATE_AT)),
                  FadeIn(hunger(0.76 * 0.70 * 0.50, overview=True).set_opacity(0.42)), run_time=0.98)
        self.at("in part on the setting")
        context = setting_outline()
        self.play(Create(context), run_time=0.78)
        self.play(FadeIn(T("Extinction setting", 34, VIOLET).move_to([0, 2.79, 0])), run_time=0.60)
        self.finish()


class S11Renewal(SpokenScene):
    def construct(self):
        room = kitchenette(overview=True)
        context = setting_outline()
        old = T("Extinction setting", 34, VIOLET).move_to([0, 2.79, 0])
        mark = hunger(0.76 * 0.70 * 0.50, overview=True).set_opacity(0.42)
        self.add(room, context, plate(PLATE_AT), old, mark)
        self.at("Test the same chime")
        fresh = backsplash(new=True)
        next_context = setting_outline()
        self.play(FadeOut(old), FadeOut(VGroup(room.rear, context), shift=LEFT * 0.36), run_time=0.63)
        self.play(FadeIn(VGroup(fresh, next_context), shift=RIGHT * 0.33), run_time=0.69)
        self.at("somewhere else")
        setting = T("New setting", 34, "#E8D8FF").move_to([0, 2.79, 0])
        self.play(ring_chime(duration=1.34), FadeIn(setting), run_time=1.34)
        self.at("old response can return")
        self.play(Transform(mark, hunger(1.25, overview=True)), run_time=1.29)
        self.at("A change of setting")
        scope = schematic()
        self.play(FadeIn(scope), fresh[0].animate.set_fill("#534569"), run_time=1.76)
        self.at("extinction memory harder")
        self.play(next_context.animate.set_stroke(VIOLET, width=7), fresh[0].animate.set_fill("#635278"), run_time=1.91)
        self.at("That return is called")
        renewal = T("Renewal", 31, GREEN).move_to([1.50, -2.19, 0]).set_z_index(8)
        self.play(FadeIn(renewal), mark.animate.scale(0.80), run_time=1.37)
        self.at("What a cue leads you to expect")
        self.play(FadeOut(renewal), ring_chime(duration=1.75, scale=2.25), run_time=1.75)
        self.at("depends in part on where")
        self.play(next_context.animate.set_stroke(VIOLET, width=4), fresh[0].animate.set_fill("#463B59"), run_time=1.68)
        self.finish()


class S12End(EndCard):
    LINE = "Cues guide responses through what they predict in context."
