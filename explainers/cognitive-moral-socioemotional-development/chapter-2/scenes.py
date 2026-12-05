"""A playroom seen from the rug and from its worktable."""

from bp_parts import *
from bp_style import EndCard

# Colour map shared with the companion chapter: BLUE task and props, GOLD
# observed actions and readings, TEAL interpretation, VIOLET social context.
# The room and the actors' clothing are neutral scenic colours.
VIOLET = "#A888E0"
WALL = "#19212F"
FLOOR = "#252936"
RUG = "#3A465C"
TABLE = "#5A4842"
TRIM = "#596582"
PAPER = "#203542"
SKIN = "#DDAA88"
HAIR = "#573D3E"
SHIRT = "#A9ADC0"
ADULT = "#77859D"
DOOR_X = 4.20


def pt(x, y):
    return np.array([x, y, 0.0])


def rect(w, h, x, y, fill, edge=None, radius=0.12, stroke=2.5):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_opacity=1,
        fill_color=fill, stroke_color=edge or fill, stroke_width=stroke if edge else 0,
    ).move_to(pt(x, y))


def oval(w, h, x, y, fill, edge=None):
    return Ellipse(width=w, height=h, fill_color=fill, fill_opacity=1,
                   stroke_color=edge or fill, stroke_width=2.5 if edge else 0).move_to(pt(x, y))


def poly(points, fill, edge=None, stroke=2.5):
    return Polygon(*(pt(x, y) for x, y in points), fill_color=fill, fill_opacity=1,
                   stroke_color=edge or fill, stroke_width=stroke if edge else 0)


def line(x0, y0, x1, y1, color, width=3):
    return Line(pt(x0, y0), pt(x1, y1), color=color, stroke_width=width)


def wall_and_floor():
    return VGroup(
        rect(13.4, 7.34, 0, 0, WALL, radius=0.23),
        poly([(-6.69, -0.86), (6.69, -0.86), (6.61, -3.62), (-6.61, -3.62)], FLOOR),
        line(-6.53, -0.87, 6.53, -0.87, TRIM, 2),
    )


def room():
    """Rug-height view. The furniture and doorway never trade places."""
    rug = VGroup(oval(7.3, 2.36, 0.15, -2.29, RUG),
                 oval(6.86, 2.03, 0.15, -2.29, RUG, TRIM))
    table = VGroup(
        rect(0.23, 1.07, -5.83, -1.81, TRIM), rect(0.23, 1.07, -3.0, -1.81, TRIM),
        poly([(-6.37, -1.38), (-2.67, -1.38), (-3.14, -0.63), (-5.93, -0.63)], TABLE, TRIM),
        rect(3.70, 0.23, -4.52, -1.46, FLOOR, TRIM, 0.07),
    )
    opening = VGroup(rect(3.22, 5.63, DOOR_X, -0.37, TRIM, radius=0.16),
                     poly([(2.75, -3.11), (5.65, -3.11), (5.65, 2.25), (2.75, 2.25)], "#171D2B", "#596582"))
    return VGroup(wall_and_floor(), rug, table, opening)


def door(opened=False):
    """A hinged slab with a handle and a single inset panel."""
    x, y = DOOR_X, -0.43
    hinge = x + 1.40
    free = x + 0.58 if opened else x - 1.40
    lift = 0.28 if opened else 0
    inset = 0.18 if opened else 0.30
    return VGroup(
        poly([(free, y - 2.60 + lift), (hinge, y - 2.60),
              (hinge, y + 2.60), (free, y + 2.60 - lift) ], "#333C53", "#67718A"),
        poly([(free + inset, y - 2.18 + lift), (hinge - inset, y - 2.18),
              (hinge - inset, y + 2.18), (free + inset, y + 2.18 - lift) ], "#3B465F", "#596582"),
        rect(0.27, 0.10, free + 0.20, y + 0.03, BLUE, radius=0.048),
    )


def table_view():
    """Closer view of the same worktable, with an open strip above its back edge."""
    return VGroup(
        rect(13.4, 7.34, 0, 0, WALL, radius=0.23),
        poly([(-6.62, -3.62), (6.62, -3.62), (6.62, 0.78), (5.66, 1.68),
              (-5.66, 1.68), (-6.62, 0.78)], TABLE),
        line(-5.55, 1.67, 5.55, 1.67, TRIM, 2.5),
    )


def hand(x, y, facing=1, size=1, action=True, finger=False):
    """Side view of a hand. The end of the palm is the moving contact point."""
    color = GOLD if action else SKIN
    palm = VGroup(
        rect(1.20, 0.69, -0.95, -0.05, ADULT, radius=0.16),
        rect(1.39, 0.51, 0.0, -0.03, color, radius=0.23),
        oval(0.71, 0.22, 0.44, 0.18, color).rotate(-0.19 if finger else 0.15),
        oval(0.58, 0.24, -0.06, 0.18, color).rotate(0.48),
    )
    if facing < 0:
        palm.flip(UP, about_point=ORIGIN)
    return palm.scale(size, about_point=ORIGIN).shift(pt(x, y))


def face(x, y, r, facing=1, mood="calm", hair=HAIR, skin=SKIN):
    eye_x = 0.22 * facing
    mouth_y = -0.35
    mouth_angle = -0.85 if mood == "upset" else 0.82
    head = VGroup(
        oval(2 * r, 2.03 * r, x, y, skin),
        oval(1.93 * r, 0.66 * r, x - 0.06 * facing * r, y + 0.69 * r, hair),
        oval(0.40 * r, 0.44 * r, x - 0.89 * facing * r, y - 0.03 * r, skin),
        Dot(pt(x + (eye_x - 0.24) * r, y + 0.08 * r), radius=0.084 * r, color=BG),
        Dot(pt(x + (eye_x + 0.24) * r, y + 0.08 * r), radius=0.084 * r, color=BG),
        ArcBetweenPoints(pt(x + (eye_x - 0.24) * r, y + mouth_y * r),
                         pt(x + (eye_x + 0.20) * r, y + mouth_y * r),
                         angle=mouth_angle, color=HAIR, stroke_width=3),
    )
    if mood == "upset":
        head.add(line(x - 0.39 * r, y + 0.27 * r, x - 0.11 * r, y + 0.38 * r, HAIR, 2.2),
                 line(x + 0.23 * r, y + 0.38 * r, x + 0.50 * r, y + 0.27 * r, HAIR, 2.2),
                 oval(0.12 * r, 0.26 * r, x + 0.51 * r, y - 0.13 * r, TEXT))
    return head


def limb(points, color, width):
    path = VMobject().set_points_as_corners([pt(x, y) for x, y in points])
    path.set_cap_style(CapStyleType.ROUND)
    path.joint_type = LineJointType.ROUND
    return path.set_stroke(color, width)


def infant(x, y=-2.47, pose="sit", facing=1, shirt=SHIRT, hair=HAIR):
    """The gaze, arm, and posture are separate from the labels describing them."""
    reach = pose in ("reach", "upset", "contact")
    crawl = pose in ("crawl", "play")
    lifted = pose == "contact"
    headx, heady = (0.47 if crawl else 0.12), (1.02 if crawl else 1.43)
    if lifted:
        heady += 0.24
    fx = lambda dx: x + facing * dx
    shoulder = (fx(0.15), y + (0.62 if crawl else 0.88))
    elbow = (fx(0.45), y + (0.41 if crawl else 1.00 if reach else 0.64))
    palm = (fx(1.00 if reach else 0.80 if crawl else 0.52),
            y + (1.40 if reach else 0.27 if crawl else 0.51))
    return VGroup(
        limb([(fx(-0.18), y + 0.46), (fx(-0.59), y + 0.24), (fx(-0.88), y + 0.20)], shirt, 15),
        oval(1.22 if crawl else 0.97, 0.79 if crawl else 1.27,
             x - 0.12 * facing, y + (0.58 if crawl else 0.79), shirt),
        limb([shoulder, elbow, palm], SKIN, 12),
        oval(0.29, 0.22, *palm, GOLD if reach or crawl else SKIN),
        face(fx(headx), y + heady, 0.55, facing,
             mood="upset" if pose == "upset" else "calm", hair=hair),
    )


def adult(x, y=-2.87, pose="stand", facing=-1, shirt=ADULT, hair=HAIR, size=1):
    seated = pose in ("kneel", "reach", "seat")
    height = 2.36 if seated else 3.74
    torso_y = 1.37 if seated else 2.41
    feet = (-0.53, 0.56) if pose == "walk" else (-0.36, 0.38)
    arm = (0.86, 1.33) if pose == "reach" else (0.71, 1.00) if seated else (0.56, 1.66)
    g = VGroup(
        limb([(-0.27, torso_y - 0.51), (-0.43, 0.54), (feet[0], 0.12)], "#69798F", 22),
        limb([(0.27, torso_y - 0.51), (0.45, 0.63), (feet[1], 0.12)], "#8792A6", 22),
        oval(0.50, 0.20, feet[0], 0.06, "#A6ADBA"), oval(0.50, 0.20, feet[1], 0.06, "#A6ADBA"),
        rect(1.22, 1.64, 0, torso_y, shirt, radius=0.39),
        limb([(0.37 * facing, torso_y + 0.41), (0.55 * facing, torso_y - 0.08),
              (arm[0] * facing, arm[1])], shirt, 17),
        oval(0.31, 0.26, arm[0] * facing, arm[1], GOLD if pose == "reach" else SKIN),
        face(0.04 * facing, height, 0.62, facing, hair=hair),
    )
    return g.scale(size, about_point=ORIGIN).shift(pt(x, y))


def rattle(x=0.12, y=-2.34):
    g = VGroup(rect(0.23, 0.66, 0, -0.23, "#376C81", BLUE, radius=0.10),
               oval(0.68, 0.61, 0, 0.16, "#376C81", BLUE),
               oval(0.42, 0.17, 0, 0.16, BLUE))
    return g.rotate(-0.48).shift(pt(x, y))


def plate(n, x, y, size=1):
    snacks = VGroup()
    for dx in ([0] if n == 1 else [-0.43, 0.43]):
        snacks.add(rect(0.59, 0.46, dx, 0.09, "#F5DFB5", "#CEAB76", radius=0.12),
                   oval(0.13, 0.05, dx - 0.09, 0.16, "#CEAB76"),
                   oval(0.10, 0.05, dx + 0.12, 0.10, "#CEAB76"))
    return VGroup(oval(2.76, 1.43, 0, -0.12, "#223C50", BLUE),
                  oval(2.36, 1.14, 0, -0.01, "#2A576E", "#407E94"), snacks
                  ).scale(size, about_point=ORIGIN).shift(pt(x, y))


def snack_child(facing=1):
    torso = rect(2.21, 1.68, -4.62, -0.77, "#6D688F", radius=0.49)
    neck = oval(0.65, 0.59, -4.64, -0.29, SKIN)
    return VGroup(torso, neck, face(-4.60, 0.74, 1.16, facing))


def snack_view(hover=False):
    """The opening and closing choice share the exact plate and child positions."""
    desk = table_view()
    child = snack_child()
    one = plate(1, -1.77, -1.47, 1.08)
    two = plate(2, 2.39, -0.14, 1.08)
    arm = hand(-3.16 if hover else -4.36, -1.28 if hover else -1.91, size=1.15, finger=True)
    return desk, child, one, two, arm


def inspect_room():
    return room(), door(True), rattle(), infant(-1.39, pose="play"), adult(2.42, pose="kneel"), adult(4.45, shirt="#8A748A", hair="#554451", size=0.89)


def sheet(x, y, angle=0, size=1):
    g = VGroup(rect(2.21, 2.62, 0, 0, PAPER, BLUE),
               rect(0.58, 0.11, -0.48, 0.76, BLUE, radius=0.04),
               *[line(-0.76, dy, 0.75, dy, TRIM, 2.6) for dy in (0.35, 0.03, -0.29, -0.61)])
    return g.scale(size).rotate(angle).move_to(pt(x, y))


def country_folder(x, y):
    return VGroup(rect(4.12, 2.83, x, y, "#254854", BLUE),
                  rect(1.38, 0.40, x - 1.03, y + 1.46, "#315C6B", BLUE, radius=0.10))


def samples_view():
    return (table_view(), country_folder(-3.04, -0.75), country_folder(3.04, -0.75),
            [sheet(-3.51, -0.60, -0.14, 0.80), sheet(-2.69, -0.62, 0.12, 0.80),
             sheet(2.58, -0.60, -0.14, 0.80), sheet(3.40, -0.62, 0.12, 0.80)])


def wallet(x, y=-1.06):
    return VGroup(rect(2.62, 1.64, x, y, "#254B62", BLUE, radius=0.21),
                  rect(1.83, 0.80, x - 0.10, y + 0.10, "#2C5A71", "#478CA3"),
                  rect(0.70, 0.41, x + 0.96, y - 0.13, "#407F99", BLUE),
                  Dot(pt(x + 0.83, y - 0.13), radius=0.058, color=TEXT))


def handoff(progress=0):
    return (
        hand(-3.91 + 2.05 * progress, -1.08, size=1.58),
        hand(4.36 - 2.49 * progress, -1.08, facing=-1, size=1.55, action=False),
        wallet(-2.04 + 2.04 * progress),
    )


def wallet_question():
    return question_card("What would you ask?", y=2.56, size=45).shift(RIGHT * 0.5)


def camera_icon():
    return VGroup(rect(1.63, 0.78, -0.18, 0.46, "#383047", VIOLET),
                  poly([(0.64, 0.63), (1.04, 0.88), (1.04, 0.02), (0.64, 0.30)], "#383047", VIOLET),
                  line(-0.43, 0.00, -0.43, -0.39, VIOLET, 6),
                  line(-0.91, -0.39, 0.07, -0.39, VIOLET, 5))


def rulebook():
    return VGroup(rect(1.74, 1.38, 0, 0.40, "#383047", VIOLET),
                  line(-0.55, 0.98, -0.55, -0.15, VIOLET),
                  *[line(-0.27, y, 0.49, y, VIOLET) for y in (0.71, 0.44, 0.17)])


def dignity_icon():
    return VGroup(oval(0.56, 0.60, 0, 1.53, VIOLET),
                  rect(1.03, 0.70, 0, 0.80, "#383047", VIOLET, radius=0.25),
                  T("Dignity", 30, VIOLET).move_to(pt(0, 0.12)))


def record_page(x, y=-0.50):
    return rect(4.14, 3.83, x, y, "#36566A")


def record_folder():
    """The longitudinal folder and its two blank records occupy fixed positions."""
    cover = VGroup(rect(10.06, 4.75, 0, -0.73, "#254656", BLUE, radius=0.22),
                   line(0, -1.86, 0, 1.50, "#478CA3", 3.3),
                   record_page(-2.62), record_page(2.62))
    return cover


def record_contents(ages=False):
    left_title = "Age 4½" if ages else "Preschool wait"
    right_title = "Age 15" if ages else "Later school scores"
    left = VGroup(T(left_title, 34, TEXT).move_to(pt(-2.62, 0.92)),
                  face(-2.62, -0.16, 0.51),
                  plate(1, -3.21, -1.48, 0.39), plate(2, -2.04, -1.48, 0.39))
    right = VGroup(T(right_title, 32, TEXT).move_to(pt(2.62, 0.92)),
                   face(2.62, -0.16, 0.51),
                   *[line(1.66, y, 3.58, y, "#5B8596", 3) for y in (-1.05, -1.41, -1.77)])
    return left, right


def record_link(y=-2.67, gap=0):
    if gap:
        return VGroup(line(-3.82, y, -gap, y, GOLD, 4), line(gap, y, 3.82, y, GOLD, 4))
    return line(-3.82, y, 3.82, y, GOLD, 4)


def numeric_link(value, fill):
    number = M(value, 57, GOLD)
    box = rect(2.39, 0.81, 0, 0, fill, GOLD, radius=0.12)
    return VGroup(box, number).move_to(pt(0, -2.54))


def record_scope():
    return boxed_label("Mothers without college degrees", VIOLET,
                       size=32, pad=0.16).move_to(pt(0, 3.09))


def record_adjustment(label):
    tab = boxed_label(label, VIOLET, size=32, pad=0.13)
    tab.box.set_fill("#543B66", opacity=1)
    return tab.move_to(pt(0, 2.22))


class S00Hook(SpokenScene):
    def construct(self):
        desk, child, one, two, arm = snack_view()
        self.add(desk, child, one, two, arm)
        self.at("tasks shape")
        self.play(Transform(arm, hand(-3.30, -1.32, size=1.15, finger=True)), run_time=2.85)
        self.at("what does waiting")
        self.play(Transform(child, snack_child(-1)),
                  Transform(arm, hand(-3.12, -1.19, size=1.15, finger=True)), run_time=1.95)
        self.at("eat one snack")
        self.play(Transform(arm, hand(-2.98, -1.10, size=1.15, finger=True)), run_time=0.95)
        self.at("wait for two")
        self.play(Transform(child, snack_child()),
                  Transform(arm, hand(-3.57, -1.35, size=1.15, finger=True)), run_time=1.7)
        self.at("before we read")
        wide = room()
        leaf, carer = door(), adult(2.34)
        toy = rattle()
        self.play(FadeOut(VGroup(child, one, two, arm), shift=LEFT * 0.43), run_time=0.59)
        self.remove(desk)
        self.add(wide, leaf, carer)
        self.play(FadeIn(toy, shift=RIGHT * 0.50), run_time=1.04)
        self.at("watch what happens")
        self.play(Transform(leaf, door(True)), Transform(carer, adult(3.20, pose="walk")), run_time=1.13)
        self.at("caregiver steps out")
        self.play(Transform(carer, adult(4.24, pose="walk")), run_time=1.68)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Attachment, Moral Reasoning and Self-Control"
    LESSON = "Cognitive, Moral and Socioemotional Development"

    @classmethod
    def heading(cls):
        title = fit_text(cls.TITLE.replace(" and ", "\nand "), max_w=8.2, size=48,
                         min_size=42, font=TITLE_FONT).move_to(pt(-2.06, 1.83))
        rule = line(-4.03, 0.92, -0.15, 0.92, GOLD, 3.5)
        return title, rule

    def construct(self):
        leaf = door(True)
        carer = adult(4.24, pose="walk")
        self.add(room(), rattle(), carer, leaf)
        title, rule = self.heading()
        self.play(Transform(leaf, door()), FadeOut(carer, shift=RIGHT * 0.46),
                  FadeIn(title), GrowFromCenter(rule), run_time=0.87)
        self.wait(1.13)


class S02SetReunion(NarratedScene):
    def construct(self):
        world, leaf, toy, baby, carer, visitor = inspect_room()
        leaf.become(door())
        baby.become(infant(-2.22, facing=-1))
        carer.become(adult(3.20, pose="walk"))
        self.add(world, leaf, toy)
        # Hold the title into the silent setup so the narration keeps its original timing.
        title, rule = S01Title.heading()
        self.add(title, rule)
        self.wait(0.54)
        self.remove(title, rule)
        self.play(FadeIn(baby, shift=RIGHT * 0.30), FadeIn(carer, shift=LEFT * 0.34), run_time=0.70)
        self.play(Transform(baby, infant(-2.22)), Transform(carer, adult(2.42, pose="kneel")), run_time=1.8)
        self.play(Transform(baby, infant(-1.39, pose="crawl")), run_time=2.0)
        self.play(Transform(leaf, door(True)), run_time=1.28)
        self.play(FadeIn(visitor, shift=LEFT * 0.65), Transform(baby, infant(-1.39, pose="play")), run_time=1.68)


class S03Attachment(SpokenScene):
    def construct(self):
        world, leaf, toy, baby, carer, visitor = inspect_room()
        self.add(world, leaf, toy, visitor, carer, baby)
        attachment = T("Attachment", 43, TEAL).move_to(pt(-1.45, 2.72))
        situation = T("Strange Situation", 40, BLUE).move_to(pt(-1.45, 2.72))
        self.at("attachment is")
        self.play(FadeIn(attachment), Transform(baby, infant(-1.50)), run_time=1.65)
        self.at("bond with a caregiver")
        self.play(Transform(carer, adult(1.69, pose="reach")),
                  Transform(baby, infant(-1.04, pose="reach")), run_time=1.78)
        self.at("safety and exploration")
        self.play(Transform(baby, infant(-1.39, pose="play")),
                  Transform(carer, adult(2.42, pose="kneel")), run_time=2.08)
        self.at("strange situation")
        self.play(swap(attachment, situation), Transform(carer, adult(2.52)), run_time=1.48)
        self.at("that bond observable")
        self.play(Transform(visitor, adult(3.68, pose="walk", shirt="#8A748A", hair="#554451", size=0.89)),
                  Transform(baby, infant(-1.39)), run_time=1.64)
        self.at("unfamiliar playroom")
        self.play(FadeIn(scope_tag("Schematic", 28, TEXT).shift(LEFT * 0.50 + DOWN * 0.06)), FadeOut(situation),
                  visitor.animate.shift(LEFT * 0.62), carer.animate.shift(RIGHT * 0.41), run_time=0.98)
        self.at("caregiver leaves")
        for _ in range(2):
            self.play(Transform(carer, adult(4.55, pose="walk")), run_time=0.46)
            self.play(FadeOut(carer, shift=RIGHT * 0.4), Transform(leaf, door()), run_time=0.34)
            self.play(Transform(leaf, door(True)), run_time=0.31)
            carer = adult(4.25, pose="walk")
            self.play(FadeIn(carer, shift=LEFT * 0.3), run_time=0.25)
            self.play(Transform(carer, adult(2.42, pose="kneel")), run_time=0.50)
        self.at("watch exploration")
        self.play(Transform(baby, infant(-1.14, pose="play")), run_time=0.97)
        self.at("distress")
        self.play(Transform(baby, infant(-1.39, pose="upset")), run_time=0.90)
        self.at("happens at reunion")
        self.play(FadeOut(visitor), Transform(carer, adult(1.64, pose="reach")),
                  Transform(baby, infant(-0.44, pose="contact")), run_time=1.53)
        self.finish()


class S04Patterns(SpokenScene):
    def construct(self):
        world, leaf, toy, baby, carer, _ = inspect_room()
        baby.become(infant(-0.44, pose="contact"))
        carer.become(adult(1.64, pose="reach"))
        tag = scope_tag("Schematic", 28, TEXT).shift(LEFT * 0.50 + DOWN * 0.06)
        self.add(world, leaf, toy, tag, carer, baby)
        self.at("happens at the door")
        self.play(FadeOut(VGroup(carer, baby)), Transform(leaf, door()), run_time=1.13)
        baby, carer = infant(1.19, facing=-1), adult(4.35, pose="walk")
        self.play(FadeIn(baby), Transform(leaf, door(True)), run_time=0.93)
        self.play(FadeIn(carer), Transform(baby, infant(0.95, pose="crawl", facing=-1)), run_time=1.30)
        self.at("secure infants")
        label = T("Secure", 42, TEAL).move_to(pt(-1.76, 2.74))
        self.play(FadeIn(label), Transform(carer, adult(2.15, pose="kneel")), run_time=1.63)
        self.at("to explore")
        self.play(Transform(baby, infant(0.93, pose="play", facing=-1)), run_time=1.18)
        self.at("accept contact")
        self.play(Transform(baby, infant(1.04, pose="contact")),
                  Transform(carer, adult(2.70, pose="reach")), run_time=1.58)
        self.play(FadeOut(VGroup(label, baby, carer)), Transform(leaf, door()), run_time=0.79)
        baby = infant(1.00, shirt="#B5A08B", hair="#5F493D")
        carer = adult(4.22, pose="walk", shirt="#8C8C9E")
        self.at("insecure avoidant", lead=0.44)
        self.play(Transform(leaf, door(True)), FadeIn(baby), run_time=0.61)
        self.play(FadeIn(carer), Transform(baby, infant(0.72, facing=-1, shirt="#B5A08B", hair="#5F493D")), run_time=0.87)
        self.at("turn away")
        label = T("Insecure avoidant", 42, TEAL).move_to(pt(-1.76, 2.74))
        self.play(FadeIn(label), Transform(carer, adult(2.82, pose="kneel", shirt="#8C8C9E")), run_time=1.06)
        self.play(FadeOut(VGroup(label, baby, carer)), Transform(leaf, door()), run_time=0.68)
        baby = infant(1.01, pose="upset", shirt="#8E9D91", hair="#392F38")
        carer = adult(4.25, pose="walk", shirt="#9A8190")
        self.at("insecure resistant", lead=0.2)
        self.play(FadeIn(baby), Transform(leaf, door(True)), run_time=0.71)
        self.play(FadeIn(carer), run_time=0.50)
        self.at("seek contact")
        label = T("Insecure resistant", 42, TEAL).move_to(pt(-1.76, 2.74))
        self.play(Transform(baby, infant(1.12, pose="upset", shirt="#8E9D91", hair="#392F38")),
                  Transform(carer, adult(2.82, pose="reach", shirt="#9A8190")), FadeIn(label), run_time=1.19)
        self.at("remain hard to soothe")
        self.play(Transform(baby, infant(1.30, pose="upset", shirt="#8E9D91", hair="#392F38")),
                  Transform(carer, adult(2.81, y=-3.07, pose="reach", shirt="#9A8190")), run_time=1.24)
        self.finish()


class S05SetSamples(NarratedScene):
    def construct(self):
        desk, left, right, papers = samples_view()
        leaf = door(True)
        world = VGroup(room(), rattle(), leaf)
        stack = VGroup(*[sheet(4.27 + i * 0.10, -0.19 - i * 0.13, i * 0.08, 0.62) for i in range(3)])
        arm = hand(5.52, -1.12, facing=-1, size=0.76)
        self.add(world)
        self.play(Transform(leaf, door()), FadeIn(stack), FadeIn(arm), run_time=1.35)
        self.play(stack.animate.shift(LEFT * 4.96 + DOWN * 0.40),
                  arm.animate.shift(LEFT * 4.96 + DOWN * 0.40), run_time=2.05)
        self.play(FadeOut(world), FadeIn(desk), stack.animate.shift(LEFT * 1.78),
                  arm.animate.shift(LEFT * 1.78), run_time=1.0)
        self.play(FadeIn(left), FadeIn(right), FadeOut(stack), run_time=0.82)
        self.play(LaggedStart(*(FadeIn(p, shift=LEFT * (0.74 if i < 2 else -0.74)) for i, p in enumerate(papers)),
                              lag_ratio=0.25), FadeIn(scope_tag("Schematic", 28, TEXT)),
                  arm.animate.shift(LEFT * 0.91 + DOWN * 1.28), run_time=1.92)
        self.play(FadeOut(arm, shift=LEFT * 0.5), run_time=0.86)


class S06Samples(SpokenScene):
    def construct(self):
        desk, left, right, papers = samples_view()
        schematic = scope_tag("Schematic", 28, TEXT)
        self.add(desk, left, right, *papers, schematic)
        self.at("combined the results")
        self.play(*[paper.animate.rotate(a).shift(RIGHT * dx) for paper, a, dx in
                    zip(papers, (0.14, -0.12, 0.14, -0.12), (0.34, -0.32, 0.34, -0.32))], run_time=2.18)
        heading = T("Country summary", 41, BLUE).move_to(pt(0, 3.04))
        self.play(FadeIn(heading), run_time=0.75)
        self.at("most common pattern")
        result = boxed_label("Secure most common", TEAL, size=35).move_to(pt(0, 2.27))
        self.play(FadeIn(result), left.animate.shift(LEFT * 0.20),
                  right.animate.shift(RIGHT * 0.20), VGroup(*papers[:2]).animate.shift(LEFT * 0.20),
                  VGroup(*papers[2:]).animate.shift(RIGHT * 0.20), run_time=1.62)
        self.at("local groups")
        self.play(FadeOut(VGroup(heading, result, right, *papers[2:])), run_time=0.65)
        self.play(papers[0].animate.move_to(pt(0.43, -0.53)),
                  papers[1].animate.move_to(pt(3.38, -0.53)), run_time=2.0)
        local_a = T("Local group A", 30, BLUE).move_to(pt(0.43, -2.01))
        local_b = T("Local group B", 30, BLUE).move_to(pt(3.38, -2.01))
        self.at("mix of insecure patterns")
        self.play(FadeIn(local_a), FadeIn(local_b), run_time=0.73)
        self.at("national average")
        self.play(FadeOut(VGroup(local_a, local_b)), run_time=0.48)
        self.play(papers[0].animate.move_to(pt(-3.66, -0.55)),
                  papers[1].animate.move_to(pt(-3.08, -0.60)), run_time=2.57)
        self.at("differences in participants")
        who = record_adjustment("Who took part?").move_to(pt(2.24, 2.45))
        stress = record_adjustment("How stressful?").move_to(pt(2.24, 2.45))
        self.play(FadeIn(who, shift=LEFT * 0.38), run_time=0.86)
        self.at("test stress")
        self.play(swap(who, stress, run_time=1.0))
        self.at("help explain the variation")
        arm = hand(-4.93, -2.63, size=0.95)
        self.play(FadeIn(arm, shift=RIGHT * 0.40), FadeOut(stress),
                  VGroup(left, *papers[:2]).animate.shift(UP * 0.79), run_time=1.44)
        self.play(FadeOut(VGroup(left, *papers[:2], schematic)),
                  arm.animate.shift(RIGHT * 1.55), run_time=0.73)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        self.add(table_view())
        giver, receiver, item = handoff(0)
        social = T("Social setting", 36, VIOLET).move_to(pt(2.94, 2.55))
        task = T("Observed action", 36, GOLD).move_to(pt(-3.0, 2.55))
        self.at("to interpret")
        self.play(FadeIn(giver, shift=RIGHT * 1.43), FadeIn(item, shift=RIGHT * 1.43), run_time=1.64)
        self.at("what the task shows")
        self.play(FadeIn(task), run_time=0.77)
        self.at("the social setting")
        self.play(FadeIn(receiver, shift=LEFT * 0.82), FadeIn(social), run_time=1.75)
        self.at("a moral choice")
        self.play(FadeOut(VGroup(task, social)), run_time=1.09)
        self.at("returns a lost wallet")
        near_giver, near_receiver, _ = handoff(0.38)
        final_giver, final_receiver, final_wallet = handoff(1)
        self.play(Transform(giver, near_giver), Transform(receiver, near_receiver),
                  Transform(item, final_wallet), run_time=2.05)
        self.at("what would you ask")
        self.play(FadeIn(wallet_question(), run_time=0.72),
                  Transform(giver, final_giver, run_time=3.50, rate_func=rate_functions.ease_in_quad),
                  Transform(receiver, final_receiver, run_time=3.50, rate_func=rate_functions.ease_in_quad))
        self.finish()


class S08Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(table_view(), *handoff(1), wallet_question())
        self.wait(4.5)


class S09MoralReasons(SpokenScene):
    def construct(self):
        giver, receiver, item = handoff(0)
        self.add(table_view(), giver, receiver, item)
        self.at("ask why")
        icon = camera_icon().shift(UP * 0.29)
        label = T("Preconventional", 43, TEAL).move_to(pt(0, 2.62))
        self.at("avoiding punishment")
        self.play(FadeIn(icon), run_time=0.86)
        self.at("is pre")
        self.play(FadeIn(label), *(Transform(m, target) for m, target in zip((giver, receiver, item), handoff(1))), run_time=1.92)
        self.play(FadeOut(VGroup(icon, label)), run_time=0.53)
        self.remove(giver, receiver, item)
        giver, receiver, item = handoff(0)
        self.add(giver, receiver, item)
        icon = rulebook().shift(UP * 0.24)
        label = T("Conventional", 43, TEAL).move_to(pt(0, 2.62))
        self.at("upholding community rules")
        self.play(FadeIn(icon), run_time=1.22)
        self.at("is conventional")
        self.play(FadeIn(label), *(Transform(m, target) for m, target in zip((giver, receiver, item), handoff(1))), run_time=1.92)
        self.play(FadeOut(VGroup(icon, label)), run_time=0.66)
        self.remove(giver, receiver, item)
        giver, receiver, item = handoff(0)
        self.add(giver, receiver, item)
        icon = dignity_icon()
        label = T("Postconventional", 43, TEAL).move_to(pt(0, 2.62))
        self.at("acting from a principle")
        self.play(FadeIn(icon[0:2], shift=UP * 0.38), run_time=1.26)
        self.at("respect for dignity")
        self.play(FadeIn(icon[2]), run_time=0.61)
        self.at("is post")
        self.play(FadeIn(label), *(Transform(m, target) for m, target in zip((giver, receiver, item), handoff(1))), run_time=1.92)
        self.at("its use varies")
        factors = T("Education · Task · Culture", 36, VIOLET).move_to(pt(0, 2.62))
        self.play(swap(label, factors), FadeOut(icon), run_time=1.13)
        self.play(Transform(receiver, hand(4.46, -0.87, -1, 1.33, action=False)),
                  item.animate.shift(RIGHT * 2.35 + UP * 0.16), FadeOut(giver, shift=LEFT * 0.55), run_time=2.15)
        self.finish()


class S10PsychosocialTasks(SpokenScene):
    def construct(self):
        desk = table_view()
        owner = hand(4.46, -0.87, -1, 1.33, action=False)
        factors = T("Education · Task · Culture", 36, VIOLET).move_to(pt(0, 2.62))
        item = wallet(2.35, -0.90)
        self.add(desk, owner, item, factors)
        self.at("the social world")
        self.play(FadeOut(factors), owner.animate.shift(RIGHT * 0.26 + UP * 1.15),
                  FadeOut(item, shift=RIGHT * 0.66), run_time=1.54)
        world, leaf = room(), door()
        self.play(FadeOut(desk), FadeIn(world), FadeIn(leaf),
                  Transform(owner, hand(3.57, -0.44, 1, 0.62)), run_time=1.44)
        self.at("over a lifetime")
        self.play(Transform(leaf, door(True)), FadeOut(owner, shift=RIGHT * 0.50), run_time=1.71)
        heading = T("Psychosocial conflicts", 38, TEAL).move_to(pt(-2.03, 2.76))
        self.at("lifespan psychosocial theory")
        self.play(FadeIn(heading), run_time=1.18)
        infant_actor, carer = infant(-0.97), adult(1.90, pose="kneel")
        self.at("those challenges as conflicts")
        self.play(FadeIn(infant_actor), FadeIn(carer, shift=LEFT * 0.55), run_time=1.72)
        self.at("responsive care")
        trust = T("Trust", 43, TEAL).move_to(pt(-2.03, 2.76))
        self.play(Transform(carer, adult(1.82, pose="reach")),
                  Transform(infant_actor, infant(0.05, pose="contact")), run_time=1.19)
        self.at("trust early in life")
        self.play(swap(heading, trust), run_time=0.72)
        self.play(FadeOut(VGroup(carer, infant_actor, trust)), run_time=0.91)
        teen = adult(0.31, size=0.97, shirt=SHIRT, facing=1)
        card = rect(0.99, 0.70, 1.33, -0.23, "#245056", TEAL).rotate(-0.12)
        self.at("later challenges")
        self.play(FadeIn(teen), FadeIn(card, shift=UP * 0.38), run_time=1.06)
        self.at("forming an identity")
        identity = T("Identity", 43, TEAL).move_to(pt(-2.03, 2.76))
        self.play(FadeIn(identity), card.animate.rotate(0.20).shift(UP * 0.15), run_time=0.83)
        self.play(FadeOut(VGroup(teen, card, identity)), run_time=0.49)
        self.at("building close relationships")
        p1, p2 = adult(-0.99, pose="kneel", shirt="#9C8D9E", facing=1), adult(1.12, pose="kneel")
        bench = rect(3.96, 0.37, 0.06, -2.64, TRIM)
        self.play(FadeIn(bench), FadeIn(p1, shift=DOWN * 0.27), FadeIn(p2, shift=DOWN * 0.27), run_time=0.87)
        self.play(FadeIn(T("Intimacy", 43, TEAL).move_to(pt(-2.03, 2.76))), run_time=0.64)
        self.finish()


class S11SetWaitingTask(NarratedScene):
    def construct(self):
        world, leaf = room(), door(True)
        desk, child, one, two, arm = snack_view()
        self.add(world, leaf)
        self.play(Transform(leaf, door()), run_time=1.58)
        self.play(FadeOut(VGroup(world, leaf)), FadeIn(desk),
                  FadeIn(child, shift=RIGHT * 0.46), run_time=1.35)
        adult_hand = hand(4.86, 0.03, -1, size=0.95, action=False)
        one.shift(RIGHT * 2.15)
        two.shift(RIGHT * 1.78)
        self.play(FadeIn(one), FadeIn(two), FadeIn(adult_hand), run_time=0.74)
        self.play(one.animate.shift(LEFT * 2.15), two.animate.shift(LEFT * 1.78),
                  adult_hand.animate.shift(LEFT * 1.78), run_time=1.85)
        self.play(Transform(child, snack_child(-1)),
                  FadeOut(adult_hand, shift=RIGHT * 0.56), FadeIn(arm, shift=RIGHT * 0.73), run_time=1.16)
        self.play(Transform(child, snack_child().shift(RIGHT * 0.35)), run_time=0.70)
        self.play(Transform(child, snack_child()), run_time=0.62)


class S12WaitingChoice(SpokenScene):
    def construct(self):
        desk, child, one, two, arm = snack_view()
        self.add(desk, child, one, two, arm)
        self.at("the snack choice")
        self.play(Transform(arm, hand(-3.01, -1.21, size=1.15, finger=True)), run_time=1.89)
        self.at("question about development")
        self.play(Transform(child, snack_child().shift(RIGHT * 0.38)), run_time=1.52)
        self.at("waiting for a larger reward")
        trace = ArcBetweenPoints(pt(-2.58, -0.89), pt(-4.69, -1.49), angle=0.32, color=GOLD, stroke_width=5)
        self.play(Transform(arm, hand(-4.45, -1.79, size=1.15, finger=True)), Create(trace), run_time=1.86)
        label = T("Delay of gratification", 43, TEAL).move_to(pt(0, 2.69))
        self.at("delay of gratification")
        self.play(FadeOut(trace), FadeIn(label), Transform(child, snack_child()), run_time=1.74)
        self.at("early studies linked", lead=1.25)
        self.play(FadeOut(VGroup(child, arm, label)), FadeOut(one, shift=LEFT * 0.83),
                  FadeOut(two, shift=RIGHT * 1.07), run_time=0.48)
        cover = record_folder()
        left, right = record_contents()
        score_rules = right[2:]
        right.remove(*score_rules)
        self.play(GrowFromCenter(cover), run_time=0.45)
        self.play(FadeIn(left), run_time=0.30)
        self.play(FadeIn(right), run_time=0.33)
        self.play(Create(record_link()), run_time=0.40)
        self.at("academic scores")
        self.play(Create(score_rules), cover[3].animate.set_fill("#466D81"), run_time=0.83)
        self.at("researchers went back")
        hand_near = hand(-4.18, -1.73, size=1.16, action=False)
        self.play(FadeIn(hand_near, shift=RIGHT * 0.34), run_time=1.04)
        self.play(hand_near.animate.shift(UP * 0.70 + RIGHT * 2.25),
                  cover[3].animate.shift(LEFT * 0.28).set_fill("#55798D"),
                  VGroup(right, score_rules).animate.shift(LEFT * 0.28), run_time=2.06)
        self.finish()


class S13SetFollowup(NarratedScene):
    def construct(self):
        cover, (left, right), link = record_folder(), record_contents(), record_link()
        hand_near = hand(-1.93, -1.03, size=1.16, action=False)
        cover[3].shift(LEFT * 0.28).set_fill("#55798D")
        right.shift(LEFT * 0.28)
        self.add(table_view(), cover, left, right, link, hand_near)
        self.play(Transform(hand_near, hand(-0.67, -0.42, size=1.34, action=False)), run_time=1.72)
        self.play(FadeOut(VGroup(left, right, link)), run_time=0.67)
        page = poly([(0.03, -2.42), (4.68, -2.42), (4.68, 1.42), (0.03, 1.42)], "#55798D", BLUE)
        self.play(FadeIn(page), hand_near.animate.shift(RIGHT * 2.13 + UP * 0.12),
                  cover[3].animate.shift(RIGHT * 0.28).set_fill("#36566A"), run_time=1.08)
        self.play(Transform(page, poly([(0.03, -2.42), (-4.65, -2.42), (-4.65, 1.42), (0.03, 1.42)], "#55798D", BLUE)),
                  hand_near.animate.shift(LEFT * 2.36), run_time=2.77)
        self.play(FadeOut(page), FadeOut(hand_near, shift=LEFT * 1.23), run_time=1.76)


class S14Followup(SpokenScene):
    def construct(self):
        cover, (left, right) = record_folder(), record_contents(ages=True)
        self.add(table_view(), cover)
        self.at("later study tracked")
        self.play(FadeIn(left, shift=UP * 0.62), run_time=1.91)
        self.at("to 15")
        match = left[1].copy()
        self.add(match)
        self.play(Transform(match, right[1].copy()), FadeIn(VGroup(right[0], *right[2:])), run_time=1.46)
        self.at("main analysis focused")
        link = record_link()
        self.play(Create(link), run_time=1.63)
        self.at("mothers had not completed")
        self.play(FadeIn(record_scope(), shift=RIGHT * 2.71), run_time=2.45)
        self.at("researchers adjusted")
        self.play(Transform(link, record_link(gap=1.33)), run_time=1.65)
        home = record_adjustment("Family and home")
        early = record_adjustment("Early skills and behavior")
        self.at("family and home", lead=1.20)
        self.play(FadeIn(home, shift=RIGHT * 3.85), run_time=1.96)
        self.at("early skills and behavior")
        self.play(FadeOut(home, shift=LEFT * 2.48), run_time=0.52)
        self.play(FadeIn(early, shift=LEFT * 3.43), run_time=1.15)
        self.finish()


class S15WaitingAnswer(SpokenScene):
    def construct(self):
        desk, cover, (left, right) = table_view(), record_folder(), record_contents(ages=True)
        scope, link = record_scope(), record_link(gap=1.33)
        early = record_adjustment("Early skills and behavior")
        self.add(desk, cover, left, right, scope, link, early)
        self.at("after adjustment")
        self.play(FadeOut(early, shift=RIGHT * 3.43), run_time=1.48)
        self.at("from 0 24")
        before = numeric_link("0.24", "#584323")
        after = numeric_link("0.05", BG)
        self.play(FadeIn(before), link.animate.shift(UP * 0.13).set_stroke(width=8), run_time=1.05)
        self.at("to 0 05")
        self.play(swap(before, after, run_time=0.84), link.animate.set_stroke(width=6), run_time=0.87)
        self.at("too small to separate")
        self.play(link.animate.set_color("#A38143").set_stroke(width=3), run_time=0.89)
        self.at("reliably from chance")
        uncertain = boxed_label("Link uncertain after adjustments", TEAL, size=36, pad=0.18).move_to(pt(0, -2.58))
        uncertain.box.set_fill(BG, opacity=1)
        self.play(FadeOut(VGroup(after, link)), run_time=0.41)
        self.play(FadeIn(uncertain), run_time=1.15)
        self.at("researchers observed children")
        tab = record_adjustment("Unmeasured differences")
        self.play(FadeOut(uncertain), run_time=0.72)
        self.at("unmeasured differences")
        self.play(FadeIn(tab, shift=RIGHT * 3.73), run_time=1.45)
        self.play(FadeOut(VGroup(left, right, scope, tab)), run_time=0.53)
        self.play(Transform(cover, rect(4.21, 3.23, -1.30, -0.64, "#254656", BLUE, radius=0.20)), run_time=1.04)
        self.at("the snack task")
        _, child, one, two, arm = snack_view(hover=True)
        self.play(FadeOut(cover, shift=LEFT * 0.85), FadeIn(child),
                  FadeIn(one, shift=RIGHT * 0.50), FadeIn(two, shift=LEFT * 0.46), run_time=1.38)
        self.play(FadeIn(arm, shift=RIGHT * 0.56), run_time=1.55)
        self.at("evidence leaves the cause")
        self.play(desk.animate.set_opacity(0.54), child.animate.set_opacity(0.67),
                  Transform(arm, hand(-3.64, -1.34, size=1.15, finger=True)), run_time=2.54)
        self.finish()


class S16End(EndCard):
    LINE = "Interpret behavior in light of the task and its social context."
