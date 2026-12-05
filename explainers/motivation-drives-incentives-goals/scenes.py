"""What Moves You to Act? A single kitchen, with a schematic inside the learner."""
from bp_parts import *

# BLUE: bodily drives and signals. VIOLET: alertness. AMBER: outside cues.
# TEAL: personal goals. GREY and warm neutrals: table, dinner plate and people.
VIOLET = "#A888E0"
AMBER = "#F2BB62"
WALL = "#171F2C"
TABLE = "#594239"
APRON = "#30282C"
SKIN = "#D09271"
HAIR = "#292731"
SHIRT = "#46576F"
PLATE_AT = (0.15, -0.94)
PLATE_AWAY = (0.15, -0.53)
GLASS_AT = (-3.75, -0.67)
PIE_AT = (3.25, -0.96)
NOTE_AT = (-2.15, -1.92)
RADIO_AT = (-2.15, -1.44)
REST = (0.95, -0.42)
REACH = (2.40, -0.86)
KNOB = (-1.67, -0.96)
HOVER = (-1.64, -0.64)
QUESTION = "More alert or calmer?"
PAUSE_SECONDS = 4.5


def pt(x, y):
    return np.array([x, y, 0.0])


def oval(w, h, color, x=0, y=0):
    return Ellipse(width=w, height=h, stroke_width=0, fill_color=color,
                   fill_opacity=1).move_to(pt(x, y))


def rect(w, h, color, x=0, y=0, radius=0.12):
    return RoundedRectangle(width=w, height=h, corner_radius=radius, stroke_width=0,
                            fill_color=color, fill_opacity=1).move_to(pt(x, y))


def stroke(start, curves, color, width):
    path = VMobject(fill_opacity=0, stroke_color=color, stroke_width=width)
    path.start_new_path(pt(*start))
    for control_a, control_b, end in curves:
        path.add_cubic_bezier_curve_to(pt(*control_a), pt(*control_b), pt(*end))
    path.set_cap_style(CapStyleType.ROUND)
    return path


def silhouette(start, curves, color):
    shape = stroke(start, curves, color, 0)
    shape.close_path()
    return shape.set_fill(color, opacity=1)


def kitchen():
    """Shared perspective and placement of every prop."""
    wall = rect(13.4, 6.98, WALL, 0, 0.26, 0.36).set_z_index(-4)
    apron = silhouette((-6.58, -2.38), [
        ((-4.43, -2.86), (4.43, -2.86), (6.58, -2.38)),
        ((6.43, -2.91), (6.11, -3.32), (5.58, -3.44)),
        ((3.17, -3.77), (-3.17, -3.77), (-5.58, -3.44)),
        ((-6.11, -3.32), (-6.43, -2.91), (-6.58, -2.38)),
    ], APRON)
    top = silhouette((-4.25, -0.19), [
        ((-2.86, 0.12), (2.86, 0.12), (4.25, -0.19)),
        ((5.40, -0.53), (6.83, -1.77), (6.58, -2.38)),
        ((6.25, -3.02), (-6.25, -3.02), (-6.58, -2.38)),
        ((-6.83, -1.77), (-5.40, -0.53), (-4.25, -0.19)),
    ], TABLE)
    rim = stroke((-6.54, -2.40), [((-5.98, -3.01), (5.98, -3.01), (6.54, -2.40))],
                 "#856053", 3)
    return VGroup(wall, VGroup(apron, top, rim).set_z_index(2))


def learner(gaze=0, shoulders=0, lean=0, volunteer=False):
    """A shared figure. The head follows the cue, while shoulders carry the alertness beat."""
    shirt = "#4E7275" if volunteer else SHIRT
    skin = "#B37C6D" if volunteer else SKIN
    chair = rect(3.52, 2.31, "#303B4B", 0, 0.51, 0.48)
    chair_inset = rect(3.27, 2.08, "#252E3D", 0, 0.51, 0.39)
    torso = silhouette((-1.96, -0.71), [
        ((-1.92, 0.36), (-1.69, 0.99 + shoulders), (-0.79, 1.09 + shoulders)),
        ((-0.36, 1.16), (0.41, 1.18), (0.81, 1.09 + shoulders)),
        ((1.65, 0.99 + shoulders), (1.91, 0.36), (1.96, -0.71)),
        ((0.97, -0.84), (-0.97, -0.84), (-1.96, -0.71)),
    ], shirt)
    collar = oval(1.03, 0.37, "#263343", 0, 1.06)
    neck = rect(0.63, 0.75, skin, lean * 0.5, 1.35, 0.17)
    face = oval(1.40, 1.66, skin, 0, 2.03)
    ears = VGroup(oval(0.33, 0.42, skin, -0.65, 1.99), oval(0.33, 0.42, skin, 0.65, 1.99))
    hair = silhouette((-0.73, 2.04), [
        ((-1.0, 2.82), (-0.50, 3.10), (0.16, 2.99)),
        ((0.62, 3.02), (0.89, 2.62), (0.71, 2.09)),
        ((0.56, 2.21), (0.65, 2.48), (0.37, 2.53)),
        ((0.16, 2.43), (-0.04, 2.43), (-0.22, 2.59)),
        ((-0.47, 2.56), (-0.46, 2.15), (-0.73, 2.04)),
    ], HAIR)
    eyes = VGroup()
    for x in (-0.28, 0.28):
        eye_y = 2.09 - 0.11 * abs(min(0, gaze))
        eyes.add(oval(0.21, 0.095 + shoulders * 0.11, "#F3D4BA", x, eye_y))
        eyes.add(oval(0.078, 0.082, HAIR, x + gaze * 0.058, eye_y - 0.006))
        eyes.add(stroke((x - 0.09, 2.22 + shoulders * 0.14), [
            ((x - 0.04, 2.25 + shoulders * 0.22), (x + 0.04, 2.25), (x + 0.09, 2.22))
        ], HAIR, 2.9))
    nose = stroke((0.0, 2.07), [((0.02, 1.98), (0.11, 1.91), (0.01, 1.91))], "#93594E", 2.6)
    mouth = stroke((-0.14, 1.75), [((-0.02, 1.68 + shoulders * 0.25),
                                    (0.08, 1.72 + shoulders * 0.16), (0.16, 1.77))], "#754747", 3)
    head = VGroup(ears, face, hair, eyes, nose, mouth).shift(RIGHT * lean + UP * shoulders * 0.20)
    return VGroup(chair, chair_inset, torso, collar, neck, head).set_z_index(1)


def arm(end=REST, side=1, shoulder=0, fingers=0):
    """Pose the forearm and its grip from a fixed sleeve to the object being handled."""
    x, y = end
    source = (side * 1.09, 0.68 + shoulder)
    elbow = (side * 1.56, 0.0 + shoulder * 0.4)
    sleeve = stroke(source, [(source, (elbow[0], elbow[1] + 0.19), elbow)], SHIRT, 63)
    forearm = stroke(elbow, [
        ((elbow[0] + side * 0.08, elbow[1] - 0.16), ((elbow[0] + x) / 2, y - 0.12), (x, y))
    ], SKIN, 42)
    palm = oval(0.61, 0.35, SKIN, x + side * 0.10, y)
    palm.rotate(fingers, about_point=pt(x, y))
    thumb = stroke((x, y + 0.02), [
        ((x + 0.06, y + 0.12), (x + 0.20, y + 0.15), (x + 0.25, y + 0.10))
    ], "#A36A59", 2.1).rotate(fingers, about_point=pt(x, y))
    return VGroup(sleeve, forearm, palm, thumb).set_z_index(6)


def glass(at=GLASS_AT, angle=0):
    body = silhouette((-0.40, 0.58), [
        ((-0.37, 0.20), (-0.31, -0.39), (-0.27, -0.60)),
        ((-0.19, -0.75), (0.19, -0.75), (0.27, -0.60)),
        ((0.31, -0.39), (0.37, 0.20), (0.40, 0.58)),
        ((0.27, 0.62), (-0.27, 0.62), (-0.40, 0.58)),
    ], "#294D66")
    water = silhouette((-0.34, 0.18), [
        ((-0.32, -0.13), (-0.26, -0.48), (-0.23, -0.55)),
        ((-0.16, -0.66), (0.16, -0.66), (0.23, -0.55)),
        ((0.26, -0.48), (0.32, -0.13), (0.34, 0.18)),
        ((0.22, 0.29), (-0.22, 0.29), (-0.34, 0.18)),
    ], "#3C95B3")
    rim = oval(0.81, 0.23, BLUE, 0, 0.58)
    inside = oval(0.66, 0.13, "#284456", 0, 0.59)
    glint = stroke((-0.25, 0.39), [((-0.24, 0.26), (-0.22, 0.07), (-0.20, -0.05))], "#91DDEC", 2.8)
    return VGroup(body, water, rim, inside, glint).rotate(angle, about_point=ORIGIN).shift(pt(*at)).set_z_index(5)


def dinner_plate(at=PLATE_AT, portion=0, accent=False):
    plate = VGroup(oval(2.73, 0.85, "#45333A", 0, -0.12), oval(2.65, 0.82, "#CED6DE"),
                   oval(2.32, 0.66, "#A6B1BD"), oval(2.06, 0.55, "#BFC9D0"))
    if accent:
        plate.add(oval(1.83, 0.43, "#D2C0A0"))
    if portion:
        # Same menu and plate, with 2, 3 or 4 equal servings as the portion changes.
        for i in range(portion):
            x = 0.40 * (i - (portion - 1) / 2)
            plate.add(oval(0.34, 0.19, "#A75E49", x, 0.02),
                      oval(0.32, 0.18, AMBER, x, 0.08),
                      oval(0.14, 0.075, "#5C785D", x + 0.06, -0.12))
    return plate.shift(pt(*at)).set_z_index(4)


def apple_pie():
    dish = dinner_plate(PIE_AT)
    x, y = PIE_AT
    shell = silhouette((-0.96, 0.25), [
        ((-0.91, 0.06), (-0.78, -0.19), (-0.70, -0.23)),
        ((-0.39, -0.41), (0.39, -0.41), (0.70, -0.23)),
        ((0.78, -0.19), (0.91, 0.06), (0.96, 0.25)),
        ((0.66, 0.48), (-0.66, 0.48), (-0.96, 0.25)),
    ], "#AE673F")
    crust = oval(2.08, 0.65, AMBER, 0, 0.27)
    top = oval(1.82, 0.49, "#D99149", 0, 0.28)
    lattice = VGroup()
    for cx in (-0.49, -0.19, 0.11, 0.41):
        lattice.add(stroke((cx - 0.16, 0.19), [
            ((cx - 0.07, 0.26), (cx + 0.01, 0.34), (cx + 0.15, 0.42))
        ], "#F6C776", 4.7))
    for cy in (0.22, 0.35):
        lattice.add(stroke((-0.73, cy - 0.04), [
            ((-0.22, cy + 0.10), (0.32, cy + 0.08), (0.72, cy - 0.01))
        ], "#F6C776", 4.7))
    return VGroup(dish, VGroup(shell, crust, top, lattice).shift(pt(x, y)).set_z_index(5))


def aroma(reach=0):
    """Visible scent rises from the pie and bends toward the learner."""
    x, y = PIE_AT[0], PIE_AT[1] + 0.67
    wisps = VGroup()
    for dx, height, opacity in [(-0.57, 1.62, 0.88), (0, 2.10, 1), (0.57, 1.76, 0.76)]:
        wisps.add(stroke((x + dx, y), [
            ((x + dx - 0.38, y + 0.42), (x + dx + 0.68, y + 0.57), (x + dx + 0.12 - reach * 0.4, y + height * 0.66)),
            ((x + dx - 0.17 - reach * 0.5, y + height * 0.83),
             (x + dx - 0.42 - reach, y + height * 0.94), (x + dx - 0.54 - reach, y + height)),
        ], AMBER, 12).set_stroke(opacity=opacity))
    return wisps.set_z_index(5)


def notebook(opened=False):
    x, y = NOTE_AT
    if not opened:
        cover = rect(2.14, 0.93, "#28676E", radius=0.09)
        paper = rect(1.87, 0.80, "#99C4BE", -0.02, 0.035, 0.07)
        front = rect(1.94, 0.80, TEAL, -0.05, 0.12, 0.07)
        seam = rect(0.12, 0.80, "#276D73", -0.90, 0.12, 0.04)
        return VGroup(cover, paper, front, seam).rotate(0.09).shift(pt(x, y)).set_z_index(5)
    cover = rect(2.91, 1.03, TEAL)
    pages = VGroup()
    for side in (-1, 1):
        pages.add(rect(1.34, 0.87, "#E5E5D6", side * 0.71, 0.11, 0.09))
        for row in (-0.08, 0.10, 0.28):
            pages.add(rect(0.91, 0.028, "#9CBFBB", side * 0.71, row, 0.01))
    spine = rect(0.08, 0.83, "#67988F", 0, 0.11, 0.03)
    return VGroup(cover, pages, spine).shift(pt(x, y)).set_z_index(5)


def radio(angle=1.02):
    x, y = RADIO_AT
    cabinet = rect(2.29, 1.24, "#583F35", 0, -0.09, 0.17)
    face = rect(2.23, 1.19, "#AF814F", 0, 0.025, 0.15)
    inset = rect(1.10, 0.78, "#342E34", -0.40, 0.03, 0.13)
    vents = VGroup(*[rect(0.067, 0.48, "#C19860", -0.76 + 0.18 * i, 0.04, 0.03) for i in range(5)])
    knob_x, knob_y = 0.48, 0.12
    knob = oval(0.52, 0.52, "#362D34", knob_x, knob_y)
    knob_face = oval(0.39, 0.39, "#DDAD6A", knob_x, knob_y)
    tick = Line(pt(knob_x, knob_y), pt(knob_x + 0.15, knob_y), color="#613D34", stroke_width=3.4)
    tick.rotate(angle, about_point=pt(knob_x, knob_y))
    return VGroup(cabinet, face, inset, vents, knob, knob_face, tick).shift(pt(x, y)).set_z_index(5)


def sound(level=1, travel=0):
    """Nested sound marks expand from the speaker while the radio is loud."""
    origin = pt(-2.87, -0.94)
    marks = VGroup(*[
        Arc(radius + travel, start_angle=1.60, angle=1.30, arc_center=origin, color=AMBER, stroke_width=13)
        for radius in (0.59, 1.20, 1.91)
    ])
    return marks.scale(level, about_point=origin).set_z_index(5)


def dinner(gaze=0, lean=0, plate_at=PLATE_AT, hand=REST, scent=0, opened=False):
    return VGroup(kitchen(), learner(gaze, lean=lean), glass(), dinner_plate(plate_at),
                  apple_pie(), aroma(scent), notebook(opened), arm(hand))


def radio_pose(level=1, angle=1.02, shoulders=0.62, hand=HOVER, fingers=0, gaze=-0.48, lean=-0.25):
    return VGroup(kitchen(), learner(gaze, shoulders, lean), radio(angle), sound(level),
                  arm(hand, side=-1, shoulder=shoulders * 0.5, fingers=fingers))


def alert_question():
    card = question_card(QUESTION.replace("or ", "or\n"), size=48, y=0.86, color="#E1D2FF", left=2.35)
    backing = rect(card.width + 0.72, card.height + 0.63, "#4C3666", radius=0.20).move_to(card)
    return VGroup(backing, card).set_z_index(10)


ANATOMY_SCALE = 1.95
ANATOMY_SHIFT = DOWN * 2.24


def anatomy_pt(x, y):
    return ANATOMY_SCALE * pt(x, y) + ANATOMY_SHIFT


def anatomy_view(mob):
    return mob.scale(ANATOMY_SCALE, about_point=ORIGIN).shift(ANATOMY_SHIFT)


def signal_world():
    """A closer cutaway of the learner against the kitchen wall."""
    room = kitchen()
    room[1].set_opacity(0)
    person = anatomy_view(learner())
    for shape in person.family_members_with_points():
        shape.set_fill(interpolate_color(ManimColor(WALL), shape.get_fill_color(), 0.43))
        shape.set_stroke(opacity=0)
    return VGroup(room, person)


def brain():
    outline = silhouette((-0.60, 2.02), [
        ((-0.84, 2.18), (-0.70, 2.44), (-0.48, 2.50)),
        ((-0.37, 2.70), (-0.03, 2.72), (0.10, 2.60)),
        ((0.39, 2.73), (0.64, 2.54), (0.64, 2.38)),
        ((0.88, 2.19), (0.64, 1.91), (0.42, 1.95)),
        ((0.23, 1.82), (0.07, 1.94), (0.03, 1.85)),
        ((-0.06, 1.81), (-0.26, 1.83), (-0.31, 1.96)),
        ((-0.42, 1.90), (-0.53, 1.96), (-0.60, 2.02)),
    ], "#27546E").set_stroke(BLUE, 3.3)
    folds = VGroup(
        stroke((-0.56, 2.34), [((-0.39, 2.42), (-0.39, 2.13), (-0.17, 2.22))], BLUE, 2.3),
        stroke((-0.08, 2.54), [((-0.22, 2.37), (0.19, 2.44), (0.18, 2.24))], BLUE, 2.3),
        stroke((0.34, 2.49), [((0.32, 2.37), (0.51, 2.34), (0.49, 2.18))], BLUE, 2.3),
    )
    return anatomy_view(VGroup(outline, folds)).set_z_index(7)


def stomach():
    outline = silhouette((-0.25, 1.00), [
        ((-0.21, 0.82), (-0.13, 0.67), (0.02, 0.65)),
        ((0.20, 0.77), (0.55, 0.72), (0.60, 0.44)),
        ((0.67, 0.04), (0.18, -0.19), (-0.17, -0.03)),
        ((-0.38, 0.04), (-0.45, -0.04), (-0.54, -0.12)),
        ((-0.67, 0.03), (-0.56, 0.19), (-0.37, 0.21)),
        ((-0.11, 0.22), (-0.05, 0.36), (-0.13, 0.47)),
        ((-0.27, 0.64), (-0.36, 0.78), (-0.40, 0.96)),
    ], "#27546E").set_stroke(BLUE, 5.4)
    return anatomy_view(outline).set_z_index(7)


def fat_patch():
    patch = oval(1.43, 0.70, "#27546E", -0.51, 0.40)
    cells = VGroup(*[oval(w, h, "#589DB2", x, y) for x, y, w, h in [
        (-0.93, 0.42, 0.30, 0.28), (-0.66, 0.54, 0.24, 0.23), (-0.61, 0.27, 0.28, 0.22),
        (-0.34, 0.44, 0.33, 0.29), (-0.09, 0.32, 0.23, 0.20),
    ]])
    return anatomy_view(VGroup(patch, cells)).set_z_index(7)


def signal_marker(x, y):
    return VGroup(oval(0.52, 0.52, BLUE), oval(0.19, 0.19, "#D7F6FA")).move_to(pt(x, y)).set_z_index(9)


def appetite(increases):
    word = "Appetite increases" if increases else "Appetite decreases"
    card = boxed_label(word, BLUE, size=33, pad=0.26, fill_opacity=0.45)
    direction = UP if increases else DOWN
    arrow = Arrow(-direction * 0.34, direction * 0.34, buff=0, color=BLUE, stroke_width=5,
                  max_tip_length_to_length_ratio=0.36)
    return VGroup(card, arrow).arrange(RIGHT, buff=0.24).move_to(pt(3.55, 0.25)).set_z_index(10)


class S00Hook(SpokenScene):
    def construct(self):
        room, person, water, plate, pie, steam, book, hand = dinner(gaze=0.45, lean=0.07, hand=(1.4, -0.57))
        self.add(room, person, water, plate, pie, steam, book, hand)
        self.at("You're full")
        self.play(Transform(steam, aroma(0.7)), Transform(hand, arm(REACH)), run_time=2.15)
        self.at("Why reach for pie")
        self.play(Transform(person, learner(1, lean=0.15)), run_time=1.15)
        self.at("You just pushed")
        self.play(Transform(hand, arm((0.71, -1.00))), Transform(person, learner(-0.3)), run_time=0.66)
        self.play(plate.animate.shift(pt(*PLATE_AWAY) - pt(*PLATE_AT)),
                  Transform(hand, arm((0.71, -0.59))), run_time=1.35)
        self.at("Now the smell")
        self.play(Transform(steam, aroma(1.47)), Transform(person, learner(1, lean=0.24)), run_time=2.05)
        self.at("draws your hand")
        self.play(Transform(hand, arm(REACH, fingers=0.22)), Transform(steam, aroma(0.55)), run_time=2.43)
        self.at("Motivation is what")
        self.play(Transform(hand, arm((2.60, -0.73), fingers=0.46)),
                  Transform(person, learner(1, lean=0.38)), run_time=1.6)
        self.at("directs what you do")
        self.play(Transform(hand, arm((2.59, -0.65), fingers=0.16)), run_time=0.86)
        self.at("keeps you going")
        self.play(Transform(hand, arm((2.68, -0.72), fingers=-0.14)),
                  Transform(steam, aroma(1.13)), run_time=1.62)
        self.finish()


class S01Title(TitleCard):
    TITLE = "What Moves You to Act?"
    LESSON = "Motivation: Drives, Incentives and Goals"

    def construct(self):
        room, person, water, plate, pie, steam, book, hand = dinner(
            gaze=1, lean=0.38, plate_at=PLATE_AWAY, hand=(2.68, -0.72), scent=1.13)
        title = T(self.TITLE.replace("You to", "You\nto"), 43, font=TITLE_FONT, line_spacing=0.86)
        lesson = T(self.LESSON.replace(" Incentives", "\nIncentives"), 28, TEXT, line_spacing=0.85)
        title_block = VGroup(title, lesson).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to(pt(-3.96, 1.65))
        title_block.set_z_index(10)
        self.add(room, person, water, plate, pie, steam, book, hand)
        self.play(FadeIn(title_block), Transform(hand, arm(REST)), Transform(steam, aroma(0.45)), run_time=0.6)
        self.wait(1.15)
        self.play(FadeOut(title_block), run_time=0.2)


class S02Drive(SpokenScene):
    def construct(self):
        room = kitchen()
        room[0].set_fill("#202C3B")
        person = learner(-0.30, shoulders=0.15, lean=0.17)
        water, plate = glass(), dinner_plate()
        hand = arm((-1.44, -0.25), side=-1, shoulder=0.12)
        self.add(room, water, plate)
        self.at("Start with the glass")
        self.play(FadeIn(person, shift=LEFT * 0.30), FadeIn(hand, shift=DOWN * 0.24), run_time=2.6)
        self.at("After a hot run")
        self.play(Transform(person, learner(-0.94, shoulders=0.61, lean=-0.32)),
                  Transform(hand, arm((-1.79, -0.49), side=-1, shoulder=0.21)), run_time=2.35)
        self.at("you thirsty")
        arrow = Arrow(pt(-1.49, 1.52), pt(-3.34, 0.34), buff=0.07, color=BLUE, stroke_width=12).set_z_index(8)
        thirst = boxed_label("Thirst", BLUE, size=42, pad=0.30, fill_opacity=0.36)
        thirst.move_to(pt(-3.32, 1.86)).set_z_index(10)
        self.play(GrowArrow(arrow), FadeIn(thirst), run_time=0.60)
        self.at("A drive is")
        self.play(Transform(hand, arm((-2.24, -0.49), side=-1, shoulder=0.21)),
                  Transform(person, learner(-0.94, shoulders=0.46, lean=-0.59)), run_time=1.58)
        self.at("bodily shortage")
        self.play(Transform(person, learner(-1, shoulders=0.34, lean=-0.77)),
                  Transform(hand, arm((-2.88, -0.77), side=-1, shoulder=0.21)), run_time=1.44)
        self.at("Thirst steers you")
        self.play(FadeOut(arrow), FadeOut(thirst),
                  Transform(hand, arm((-3.40, -0.62), side=-1, fingers=0.82)), run_time=0.85)
        self.at("toward drinking")
        self.play(Transform(water, glass((-1.40, 0.97), -0.43)),
                  Transform(hand, arm((-1.18, 0.86), side=-1, fingers=0.95)),
                  Transform(person, learner(-0.55, lean=-0.39)), run_time=1.87)
        self.at("back into balance")
        self.play(Transform(water, glass((-0.94, 1.20), -0.72)),
                  Transform(hand, arm((-0.67, 1.11), side=-1, fingers=1.02)), run_time=0.86)
        self.finish()


class S03PredictAlertness(SpokenScene):
    def construct(self):
        room, person, receiver, marks, hand = radio_pose(level=0.43, shoulders=0, hand=(-1.15, -0.47))
        self.add(room, person, receiver, hand)
        self.at("Now imagine")
        self.play(FadeIn(marks), run_time=0.77)
        self.at("so loud that")
        self.play(Transform(marks, sound(0.90)),
                  Transform(person, learner(-0.48, 0.44, -0.12)),
                  Transform(hand, arm((-1.15, -0.47), side=-1, shoulder=0.125)), run_time=2.13)
        self.at("Your level of")
        self.play(Transform(marks, sound(1.0)),
                  Transform(person, learner(-0.48, 0.62, -0.25)),
                  Transform(hand, arm((-1.15, -0.47), side=-1, shoulder=0.31)), run_time=1.47)
        self.at("bodily alertness")
        alertness = boxed_label("Alertness", VIOLET, size=44, pad=0.30, fill_opacity=0.24).move_to(pt(3.20, 1.11))
        alertness.set_z_index(10)
        self.play(FadeIn(alertness), run_time=0.8)
        self.at("wide awake and")
        self.play(Transform(person, learner(-0.72, 0.85, -0.38)),
                  Transform(hand, arm((-1.35, -0.52), side=-1, shoulder=0.42)), run_time=1.8)
        self.at("If you turn")
        self.play(swap(alertness, alert_question(), run_time=1.05),
                  Transform(hand, arm(HOVER, side=-1, shoulder=0.31)),
                  Transform(person, learner(-0.48, 0.62, -0.25)), run_time=1.75)
        self.at("should your alertness")
        self.play(Transform(marks, sound(travel=0.23)), run_time=1.25, rate_func=linear)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        world = radio_pose()
        marks = world[3]
        marks.become(sound(travel=0.23))
        self.add(world, alert_question())
        # Keep the question and hand still while the loud sound travels away from the speaker.
        self.play(Transform(marks, sound(travel=0.76)), run_time=2.85, rate_func=linear)
        self.play(Transform(marks, sound()), run_time=1.15)
        self.wait(PAUSE_SECONDS - 4.0)


class S05RadioReveal(SpokenScene):
    def construct(self):
        room, person, receiver, marks, hand = radio_pose()
        question = alert_question()
        self.add(room, person, receiver, marks, hand, question)
        self.at("Toward a calmer")
        self.play(FadeOut(question), Transform(hand, arm(KNOB, side=-1, shoulder=0.31, fingers=0.42)),
                  run_time=1.65)
        self.at("noise was making")
        self.play(Transform(marks, sound(travel=0.38)), Transform(person, learner(-0.64, 0.62, -0.33)),
                  run_time=1.57)
        self.at("Turning the knob")
        # The hand turns the radio down before the visible sound and posture change.
        self.play(Transform(receiver, radio(-0.57)),
                  Transform(hand, arm(KNOB, side=-1, shoulder=0.31, fingers=-0.32)), run_time=1.21)
        self.at("cuts the noise")
        self.play(Transform(marks, sound(0.41)), run_time=1.25)
        self.at("keeping you on edge")
        self.play(Transform(person, learner(-0.40, 0.12, 0.07)), run_time=1.4)
        self.at("too much stimulation")
        less = T("Less stimulation", 41, AMBER).move_to(pt(-4.20, 0.88)).set_z_index(10)
        self.play(FadeIn(less), Transform(marks, sound(0.28)), run_time=1.15)
        self.at("a change in the room")
        self.play(Transform(person, learner(-0.21, -0.20, 0.31)),
                  Transform(hand, arm((-0.84, -0.38), side=-1)), run_time=1.85)
        self.finish()


class S06Incentive(SpokenScene):
    def construct(self):
        room, person, water, plate, pie, steam, book, hand = dinner(
            gaze=-0.18, plate_at=PLATE_AT, hand=(0.65, -1.00))
        self.add(room, person, plate, pie, hand)
        self.at("Now bring back")
        self.play(Create(steam), run_time=1.66)
        self.play(Transform(steam, aroma(0.92)),
                  Transform(person, learner(1, lean=0.14)), run_time=1.55)
        self.at("It can draw")
        self.play(Transform(hand, arm((0.65, -0.51))),
                  plate.animate.shift(pt(*PLATE_AWAY) - pt(*PLATE_AT)), run_time=1.62)
        self.at("after a filling meal")
        self.play(Transform(hand, arm((1.82, -0.64))), run_time=1.76)
        self.at("An outside cue")
        self.play(Transform(steam, aroma(1.62)),
                  Transform(person, learner(1, lean=0.37)), run_time=1.72)
        self.at("pulls you toward")
        self.play(Transform(hand, arm(REACH, fingers=0.30)), run_time=1.45)
        self.at("an incentive")
        incentive = boxed_label("Outside incentive", AMBER, size=34, pad=0.23, fill_opacity=0.34)
        incentive.move_to(pt(4.23, 2.20)).set_z_index(10)
        self.play(FadeIn(incentive), run_time=0.72)
        self.at("Internal drives")
        self.play(FadeIn(water), FadeOut(incentive), run_time=1.04)
        self.at("outside incentives")
        self.play(Transform(steam, aroma(0.65)), run_time=1.0)
        self.at("personal goals")
        self.play(FadeIn(book), Transform(person, learner(-0.8, lean=-0.13)),
                  Transform(hand, arm(REST)), run_time=1.80)
        self.finish()


class S07Ghrelin(SpokenScene):
    def construct(self):
        room, person = kitchen(), learner(gaze=-0.8, lean=-0.13)
        pie, steam = apple_pie(), aroma(0.65)
        dim_room, close_person = signal_world()
        brain_shape, source = brain(), stomach()
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        self.add(room, person, pie, steam)
        self.at("Smells do not")
        self.play(FadeOut(pie), FadeOut(steam), Transform(room, dim_room),
                  Transform(person, close_person), run_time=2.55)
        self.at("Look at the signals")
        self.play(FadeIn(source), run_time=0.58)
        self.at("reaching your brain")
        self.play(FadeIn(brain_shape), FadeIn(tag), run_time=1.63)
        self.at("Hormones are chemical")
        source_pt = anatomy_pt(0.33, 0.40)
        marker = signal_marker(*source_pt[:2]).scale(1.5)
        self.play(GrowFromCenter(marker), source.animate.set_fill("#59B7D0"), run_time=1.64)
        self.at("One called ghrelin")
        label = T("Ghrelin", 38, BLUE).move_to(pt(2.20, -1.45)).set_z_index(10)
        self.play(FadeIn(label), marker.animate.move_to(anatomy_pt(0.54, 0.87)),
                  source.animate.set_fill("#27546E"), run_time=2.43)
        self.at("It signals the brain")
        path = CubicBezier(anatomy_pt(0.54, 0.87), anatomy_pt(0.75, 1.3),
                           anatomy_pt(0.61, 1.95), anatomy_pt(0.27, 2.20),
                           color=BLUE, stroke_width=17).set_z_index(8)
        self.play(MoveAlongPath(marker, path), Create(path), FadeOut(label), run_time=1.36)
        self.at("increases appetite")
        reveal = Succession(FadeOut(path, run_time=0.37), FadeIn(appetite(True), run_time=0.99))
        self.play(reveal, brain_shape[0].animate.set_fill("#4386A3"), run_time=1.36)
        self.finish()


class S08Leptin(SpokenScene):
    def construct(self):
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        source, patch = stomach(), fat_patch()
        brain_shape = brain()
        brain_shape[0].set_fill("#4386A3")
        point = anatomy_pt(0.27, 2.20)
        marker, prior = signal_marker(*point[:2]).scale(1.5), appetite(True)
        self.add(signal_world(), brain_shape, tag, source, marker, prior)
        self.at("Another hormone")
        self.play(FadeOut(source), FadeOut(prior), FadeOut(marker),
                  brain_shape[0].animate.set_fill("#27546E"), run_time=0.54)
        self.play(FadeIn(patch), run_time=0.66)
        self.at("leptin comes")
        label = T("Leptin", 38, BLUE).move_to(pt(-3.81, -1.37)).set_z_index(10)
        point = anatomy_pt(-0.37, 0.51)
        marker = signal_marker(*point[:2]).scale(1.5)
        self.play(FadeIn(label), GrowFromCenter(marker), run_time=1.55)
        self.at("The amount released")
        stored_fat = T("Stored fat", 35, BLUE).move_to(pt(-3.81, -0.54)).set_z_index(10)
        self.play(FadeIn(stored_fat), patch[0].animate.set_fill("#327B94"),
                  patch[1].animate.set_fill("#A5E1E9"), run_time=1.27)
        self.at("how much fat")
        self.play(marker.animate.move_to(anatomy_pt(-0.23, 1.00)), patch[0].animate.set_fill("#27546E"),
                  patch[1].animate.set_fill("#589DB2"), run_time=2.15)
        self.at("Leptin signals")
        target_at = anatomy_pt(0.08, 2.02)
        target = Circle(radius=0.30, color=BLUE, stroke_width=5,
                        fill_color="#408EAA", fill_opacity=1).move_to(target_at).set_z_index(8)
        path = CubicBezier(anatomy_pt(-0.23, 1.00), anatomy_pt(-0.66, 1.31),
                           anatomy_pt(-0.43, 1.81), target_at, color=BLUE,
                           stroke_width=17).set_z_index(8)
        self.play(MoveAlongPath(marker, path), Create(path), FadeOut(label), FadeOut(stored_fat), run_time=2.55)
        self.at("the hypothalamus")
        region = T("Hypothalamus", 33, BLUE).move_to(pt(-3.91, target_at[1])).set_z_index(10)
        leader = Line(region.get_right() + RIGHT * 0.20, target.get_left() + LEFT * 0.10,
                      color=BLUE, stroke_width=2.6).set_z_index(8)
        self.play(Create(target), Create(leader), FadeIn(region), FadeOut(marker), FadeOut(path), run_time=0.90)
        self.at("reduce appetite")
        decrease = appetite(False)
        self.play(FadeIn(decrease, shift=DOWN * 0.48), run_time=1.26)
        self.at("Body signals can")
        self.play(FadeOut(leader), FadeOut(region), FadeOut(target), FadeOut(patch), run_time=0.59)
        leptin = boxed_label("Leptin ↓ appetite", BLUE, size=34, pad=0.28, fill_opacity=0.45)
        ghrelin = boxed_label("Ghrelin ↑ appetite", BLUE, size=34, pad=0.28, fill_opacity=0.45)
        VGroup(leptin, ghrelin).arrange(DOWN, aligned_edge=LEFT, buff=0.44).move_to(pt(4.40, 1.08))
        leptin.set_z_index(10)
        ghrelin.set_z_index(10)
        self.play(swap(decrease, leptin, run_time=1.0), run_time=1.0)
        self.at("different directions")
        self.play(FadeIn(ghrelin), run_time=1.20)
        self.finish()


class S09FoodCues(SpokenScene):
    def construct(self):
        room, person, pie, steam = kitchen(), learner(gaze=1, lean=0.15), apple_pie(), aroma(0.66)
        friend = learner(gaze=-0.54, lean=-0.11, volunteer=True).scale(0.73).shift(RIGHT * 3.52 + UP * 0.39)
        portion_hint = dinner_plate(at=(-2.44, -1.00), portion=2)
        self.add(room, person)
        self.at("The sight and smell")
        self.play(FadeIn(pie), Create(steam), run_time=1.65)
        self.at("company and serving")
        self.play(FadeIn(friend, shift=LEFT * 0.43), run_time=0.75)
        self.play(FadeIn(portion_hint), run_time=0.79)
        self.at("influence eating")
        self.play(Transform(person, learner(0.83, lean=0.25)),
                  Transform(friend, learner(gaze=-0.73, lean=-0.30, volunteer=True).scale(0.73)
                            .shift(RIGHT * 3.52 + UP * 0.39)), run_time=1.30)
        self.at("To test serving size")
        self.play(FadeOut(friend), FadeOut(pie), FadeOut(steam), FadeOut(portion_hint),
                  Transform(person, learner(gaze=-0.17, lean=0.03, volunteer=True)), run_time=1.32)
        meal_at = (0.15, -1.04)
        meal = dinner_plate(meal_at, portion=2, accent=True)
        self.play(FadeIn(meal, shift=UP * 0.34), run_time=0.64)
        self.at("the same adults")
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        same = T("Same person, same menu", 32, TEXT).move_to(pt(0, -2.17)).set_z_index(10)
        self.play(FadeIn(same), FadeIn(tag), run_time=0.96)
        self.at("in separate weeks")
        # The plate and the volunteer stay registered as successive servings land.
        self.play(FadeOut(meal, shift=UP * 0.20), run_time=0.55)
        meal = dinner_plate(meal_at, portion=3, accent=True)
        self.play(FadeIn(meal, shift=UP * 0.23), run_time=0.88)
        self.at("every portion size")
        self.play(FadeOut(meal, shift=UP * 0.20), run_time=0.55)
        meal = dinner_plate(meal_at, portion=4, accent=True)
        self.play(FadeIn(meal, shift=UP * 0.23), run_time=0.86)
        self.at("each person served")
        self.play(Transform(person, learner(gaze=-0.85, lean=0.15, volunteer=True)), run_time=1.70)
        self.finish()


class S10SocialContext(SpokenScene):
    def construct(self):
        room, person, meal, pie, steam = kitchen(), learner(gaze=0.70), dinner_plate(), apple_pie(), aroma(0.48)
        self.add(room, person, meal, pie, steam)
        self.at("Eating gives us")
        self.play(Transform(person, learner(1, lean=0.24)),
                  Transform(steam, aroma(1.37)), run_time=2.66)
        self.at("social context working")
        friend = learner(gaze=-0.65, volunteer=True).scale(0.84).shift(RIGHT * 3.90)
        self.play(FadeIn(friend, shift=LEFT * 0.44),
                  Transform(person, learner(1, lean=0.08)), run_time=1.55)
        self.at("Sexual motivation also")
        marker = signal_marker(-4.42, 1.68).scale(2.35)
        self.play(FadeOut(pie), FadeOut(steam), FadeOut(meal), FadeOut(friend),
                  GrowFromCenter(marker), run_time=1.83)
        self.at("draws on both")
        self.play(marker.animate.move_to(pt(-3.62, 1.68)),
                  Transform(person, learner(-0.44, lean=-0.16)), run_time=1.75)
        self.at("Hormones influence")
        label = place_label(boxed_label("Hormones", BLUE, size=38, pad=0.26, fill_opacity=0.32),
                            marker, dirs=(DOWN,), buff=0.24).set_z_index(10)
        self.play(FadeIn(label), Transform(person, learner(-0.86, lean=-0.34)), run_time=1.52)
        self.at("in humans")
        self.play(Transform(person, learner(0.43, lean=0.09)), run_time=1.42)
        for phrase, word, y, gaze in [
            ("Experience", "Experience", 2.75, 0.65),
            ("values", "Values", 1.78, 0.81),
            ("social settings", "Social setting", 0.81, 0.98),
        ]:
            self.at(phrase)
            card = boxed_label(word, AMBER, size=32, box=(2.70, 0.65), pad=0.19,
                               min_size=28, fill_opacity=0.19)
            card.move_to(pt(3.79, y)).set_z_index(10)
            self.play(FadeIn(card, shift=LEFT * 0.94),
                      Transform(person, learner(gaze, lean=gaze * 0.14)), run_time=0.72)
        self.at("help shape how")
        self.play(Transform(person, learner(0.85, lean=0.25)), run_time=1.81)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        room, person, water, plate, pie, steam, book, hand = dinner(hand=(0.73, -0.98))
        self.add(room, person, water, plate, pie, steam, book, hand)
        self.at("Back at dinner")
        self.play(plate.animate.shift(pt(*PLATE_AWAY) - pt(*PLATE_AT)),
                  Transform(hand, arm((0.73, -0.57))), run_time=2.07)
        self.at("The smell of pie")
        self.play(Transform(steam, aroma(1.12)), Transform(person, learner(1, lean=0.16)), run_time=1.26)
        self.at("reason to reach")
        self.play(Transform(hand, arm(REACH, fingers=0.19)), run_time=1.43)
        self.at("A project you care")
        self.play(Transform(person, learner(-1, lean=-0.17)), run_time=1.50)
        self.at("give you a reason")
        other_hand = arm((-0.71, -0.47), side=-1)
        self.play(Transform(hand, arm(REST)), FadeIn(other_hand), run_time=0.65)
        self.play(Transform(other_hand, arm((-1.28, -1.61), side=-1, fingers=0.36)), run_time=0.78)
        self.at("that notebook")
        opened = notebook(opened=True)
        page = rect(1.30, 0.85, "#D9E8D9", NOTE_AT[0] + 0.68, NOTE_AT[1] + 0.10).set_z_index(5)
        self.play(ReplacementTransform(book, opened),
                  Transform(other_hand, arm((-1.29, -1.72), side=-1)), run_time=1.24)
        self.at("Your body your surroundings")
        self.play(Transform(person, learner(-0.89, lean=-0.22)), run_time=0.7)
        self.at("your surroundings")
        self.play(Transform(steam, aroma(0.75)), run_time=0.8)
        self.at("what you're aiming for")
        self.add(page)
        self.play(Rotate(page, angle=PI, axis=UP, about_point=pt(*NOTE_AT)),
                  Transform(other_hand, arm((-2.83, -1.75), side=-1, fingers=0.05)), run_time=1.64)
        self.remove(page)
        self.finish()


class S12End(EndCard):
    LINE = "Bodily drives, outside cues and personal goals shape behavior together."
