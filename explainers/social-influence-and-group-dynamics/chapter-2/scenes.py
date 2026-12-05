"""A single tabletop for individual choices and group outcomes.

Color map: TEAL tracks the focal person and their odds, GOLD marks other
people and group outcomes, PURPLE marks social cues, and TEXT is white
for props and lettering. The slate is an illustrative probability model.
"""
from bp_parts import *
from bp_style import EndCard


# Shared with the chapter 1 tabletop, including the dark inks on paper.
PURPLE = "#C6A3F5"
PAPER = "#ECE8DF"
PAPER_EDGE = "#A9AAA9"
INK = "#253043"
SURFACE = "#242D3B"
TEAL_INK = "#0F6973"
GOLD_INK = "#845B14"
PLATE = "#4E5E72"
EDGE = "#929DAD"
BYSTANDERS = 10
HELP = 0.20
STAY = 1 - HELP
NONE = STAY ** BYSTANDERS
ANY = 1 - NONE

FOCAL = (-2.15, -1.85)
NEIGHBOR = (1.65, -2.00)
FAR = (4.32, -1.65)
INTERVENER = (0.63, -1.26)
BOOTH_SEAT = (-1.40, -1.08)
BOOTH_EXIT = (-1.40, -2.50)
BOOTH_WAIT = (-1.40, -1.70)
PAIR = ((-2.15, -2.25), (2.15, -2.25))
DISCUSS = ((-3.66, 0.35), (3.66, 0.35))
SLOTS = tuple(float(x) for x in np.linspace(-5.22, 5.22, BYSTANDERS))
SLOT_Y = -2.65
OPINION_AXIS_Y = -1.12
INITIAL_VIEW = 1.18
FINAL_VIEW = 3.54
QUESTION = "Which is simpler to count?"
OPTIONS = ("Somebody helps", "Nobody helps")


def pt(x, y):
    return np.array([x, y, 0.0])


def tabletop():
    def surface(fill, edge, y):
        return RoundedRectangle(width=13.34, height=7.32, corner_radius=0.34,
                                color=edge, stroke_width=2, fill_color=fill,
                                fill_opacity=1).move_to(pt(0, y))
    return VGroup(surface("#151B26", "#313A49", -0.10),
                  surface(SURFACE, "#3D4859", 0)).set_z_index(-10)


def pawn(color, at, facing=0, outline=False, scale=1.42):
    """The chapter 1 head-and-shoulders pawn with a fixed pivot on the table."""
    rim = color if outline else "#1A2633"
    fill = 0.20 if outline else 1
    shoulders = Ellipse(width=1.24, height=0.68, color=rim, stroke_width=2.5,
                        fill_color=color, fill_opacity=fill).shift(UP * 0.22)
    head = Circle(radius=0.32, color=rim, stroke_width=2.5,
                  fill_color=color, fill_opacity=fill).shift(UP * 0.58)
    glint = Arc(radius=0.22, start_angle=0.26 * PI, angle=0.47 * PI,
                arc_center=head.get_center(), color=TEXT, stroke_width=2).set_opacity(0.60)
    figure = VGroup(shoulders, head) if outline else VGroup(shoulders, head, glint)
    figure.rotate(facing, about_point=ORIGIN)
    pivot = VectorizedPoint(ORIGIN)
    piece = VGroup(figure, pivot).scale(scale, about_point=ORIGIN).shift(pt(*at)).set_z_index(3)
    piece.pivot, piece.figure = pivot, figure
    return piece


def lean(piece, angle, seconds):
    return Rotate(piece.figure, angle=angle, about_point=piece.pivot.get_center(), run_time=seconds)


def foot_focus(piece):
    return Ellipse(width=2.20, height=0.71, color=TEAL, stroke_width=3,
                   fill_color=TEAL, fill_opacity=0.32).move_to(piece.pivot)


def curb():
    """The same white curb and paved upper plane in all street/pair views."""
    deck = Polygon(pt(-5.63, -0.16), pt(5.63, -0.16), pt(5.13, 2.66), pt(-5.13, 2.66),
                   stroke_width=0, fill_color=PAPER, fill_opacity=1)
    rim = Polygon(pt(-5.63, -0.16), pt(5.63, -0.16), pt(5.53, -0.43), pt(-5.53, -0.43),
                  stroke_width=0, fill_color=PAPER_EDGE, fill_opacity=1)
    lip = Line(pt(-5.63, -0.16), pt(5.63, -0.16), color=PAPER, stroke_width=4.2)
    left = Line(pt(-5.63, -0.16), pt(-5.13, 2.66), color=PAPER_EDGE, stroke_width=2)
    right = Line(pt(5.63, -0.16), pt(5.13, 2.66), color=PAPER_EDGE, stroke_width=2)
    return VGroup(deck, rim, lip, left, right)


def conflict():
    base = Ellipse(width=4.32, height=0.70, color=TEXT, stroke_width=2,
                   fill_color=BG, fill_opacity=0.92).move_to(pt(0.65, 0.62))
    left = pawn(PAPER, (-0.75, 0.72), -0.58, scale=1.24)
    right = pawn(PAPER, (2.04, 0.72), 0.58, scale=1.24)
    return VGroup(base, left, right)


def street(after_hook=False):
    focal = pawn(TEAL, FOCAL, -0.13 if after_hook else 0)
    neighbor_at = (NEIGHBOR[0], NEIGHBOR[1] + 0.82) if after_hook else NEIGHBOR
    return curb(), conflict(), focal, pawn(GOLD, neighbor_at), pawn(GOLD, FAR, 0.13)


def street_result():
    return T("About 9 in 10", size=47, color=GOLD, weight=BOLD).move_to(pt(0, 3.21))


def booth():
    left, right, top, bottom = -3.53, 0.63, 2.46, -2.20
    deck = Polygon(pt(left, bottom), pt(right, bottom), pt(right, top), pt(left, top),
                   stroke_width=0, fill_color=PLATE, fill_opacity=1)
    rim = Line(pt(left, top - 0.10), pt(right, top - 0.10), color=EDGE, stroke_width=13)
    back = Line(pt(left, top), pt(right, top), color=TEXT, stroke_width=4.2)
    wall_left = Line(pt(left, top), pt(left, bottom), color=TEXT, stroke_width=4.2)
    wall_right = Line(pt(right, top), pt(right, bottom), color=TEXT, stroke_width=4.2)
    return VGroup(deck, rim, back, wall_left, wall_right)


def intercom():
    unit = RoundedRectangle(width=1.41, height=1.72, corner_radius=0.17,
                            color=PAPER_EDGE, stroke_width=3, fill_color=PAPER, fill_opacity=1)
    grille = VGroup(*[Line(LEFT * 0.36, RIGHT * 0.36, color=INK, stroke_width=3)
                      for _ in range(4)]).arrange(DOWN, buff=0.12).shift(UP * 0.22)
    button = Dot(DOWN * 0.49, radius=0.088, color=PURPLE)
    return VGroup(unit, grille, button).move_to(pt(-5.22, 1.30))


def waveform():
    arc = Arc(radius=1.20, start_angle=-0.33 * PI, angle=0.66 * PI,
              arc_center=pt(-5.33, 0.63), color=PURPLE, stroke_width=9)
    return arc.set_z_index(2)


def listener_outlines():
    return VGroup(pawn(GOLD, (2.57, 0.82), -0.11, outline=True),
                  pawn(GOLD, (4.68, 0.82), 0.11, outline=True))


def pooled_result():
    context = T("Dangerous emergencies", size=30, color=TEXT, weight=SEMIBOLD)
    result = T("Smaller bystander effect", size=30, color=TEXT, weight=BOLD)
    context.set_x(1.28, direction=LEFT).set_y(0.49)
    result.set_x(1.28, direction=LEFT).set_y(-0.30)
    return VGroup(context, result)


def viewfinder():
    def corner(x, y, inward_x, inward_y):
        return VMobject(color=TEXT, stroke_width=4).set_points_as_corners([
            pt(x + 0.63 * inward_x, y), pt(x, y), pt(x, y + 0.55 * inward_y),
        ])

    return VGroup(corner(-6.20, 3.05, 1, -1), corner(6.20, 3.05, -1, -1),
                  corner(-6.20, -2.88, 1, 1), corner(6.20, -2.88, -1, 1))


def incident_record():
    return boxed_label("Someone stepped in", color=INK, size=37, box=(5.22, 1.13),
                       min_size=28, fill_opacity=0.11).move_to(pt(0.65, 1.13))


def counting_world():
    return curb(), pawn(TEAL, PAIR[0]), pawn(GOLD, PAIR[1])


def counting_question():
    readout = question_card(QUESTION, OPTIONS, y=3.18, color=TEXT, size=38, chip_size=31)
    readout.question.set_x(0)
    readout.chips.set_color(INK)
    readout.chips[0].move_to(pt(-3.03, 1.47))
    readout.chips[1].move_to(pt(3.03, 1.47))
    return readout


def outcome_outline(color=TEXT, fill=0):
    return RoundedRectangle(width=6.53, height=2.34, corner_radius=0.26, color=color,
                            stroke_width=3, fill_color=color, fill_opacity=fill).move_to(pt(0, -1.67))


def complement_equation():
    terms = VGroup(M("P(any)", size=50, color=GOLD_INK), M("= 1 −", size=50, color=INK),
                   M("P(none)", size=50, color=INK)).arrange(RIGHT, buff=0.33).move_to(pt(0, 1.66))
    some = T(OPTIONS[0], size=30, color=GOLD_INK).move_to(pt(terms[0].get_x(), 0.69))
    none = T(OPTIONS[1], size=30, color=INK).move_to(pt(terms[2].get_x(), 0.69))
    return terms, some, none


def model_slate():
    board = RoundedRectangle(width=11.62, height=3.86, corner_radius=0.24,
                             color=PAPER_EDGE, stroke_width=3, fill_color=PAPER, fill_opacity=1)
    board.move_to(pt(0, 1.03))
    title = T("Illustrative model", size=31, color=INK, weight=BOLD).move_to(pt(0, 2.40))
    return board, title


def model_positions(group=False):
    color, fill = (GOLD, "#8A6C2F") if group else (EDGE, PLATE)
    rail = RoundedRectangle(width=11.62, height=0.51, corner_radius=0.18,
                            color=color, stroke_width=2, fill_color=fill, fill_opacity=1)
    rail.move_to(pt(0, SLOT_Y))
    slots = VGroup(*[Ellipse(width=0.67, height=0.24, color=TEXT, stroke_width=1.8,
                             fill_color=BG, fill_opacity=1).move_to(pt(x, SLOT_Y)) for x in SLOTS])
    return VGroup(rail, slots)


def model_bystanders():
    return VGroup(*(pawn(color, (x, SLOT_Y + 0.33), scale=0.66)
                    for color, x in zip((TEAL,) + (GOLD,) * (BYSTANDERS - 1), SLOTS)))


def model_odds(probability):
    return VGroup(*(boxed_label(f"{probability:.2f}", color=TEAL, size=28, pad=0.095,
                               corner_radius=0.09).move_to(pt(x, -1.28)) for x in SLOTS))


def model_expression(left="", right=""):
    power = VGroup(M(f"{STAY:.2f}", size=61, color=INK), M(str(BYSTANDERS), size=32, color=INK))
    power[1].next_to(power[0], RIGHT, buff=0.06).align_to(power[0], UP).shift(UP * 0.12)
    parts = VGroup()
    if left:
        parts.add(M(left, size=61, color=INK))
    parts.add(power)
    if right:
        parts.add(M(right, size=61, color=INK))
    parts.arrange(RIGHT, center=False, buff=0.26, aligned_edge=DOWN)
    return parts.move_to(pt(0, 0.88))


def model_label(text, color=INK):
    return T(text, size=31, color=color).move_to(pt(0, -0.12))


def result_percent():
    return M(f"{ANY:.1%}", size=82, color=GOLD_INK).move_to(pt(0, 0.94))


def discussion_board():
    board = RoundedRectangle(width=11.52, height=5.07, corner_radius=0.22,
                             color=TEXT, stroke_width=2.7, fill_color=PLATE, fill_opacity=1)
    return board.move_to(pt(0, 0.30))


def discussion_scale():
    y = OPINION_AXIS_Y
    axis = Line(pt(-5.10, y), pt(5.10, y), stroke_width=4, color=TEXT)
    ticks = VGroup(*[Line(pt(x, y - h), pt(x, y + h), color=TEXT, stroke_width=3)
                     for x, h in [(-5.10, 0.21), (-2.55, 0.13), (0, 0.21), (2.55, 0.13), (5.10, 0.21)]])
    return VGroup(axis, ticks)


def discussion_endpoints():
    return VGroup(T("Strongly oppose", size=28).move_to(pt(-4.02, -1.80)),
                  T("Strongly support", size=28).move_to(pt(4.02, -1.80)))


def initial_view():
    tick = Line(pt(INITIAL_VIEW, OPINION_AXIS_Y + 0.14), pt(INITIAL_VIEW, OPINION_AXIS_Y - 0.28),
                color=GOLD, stroke_width=4)
    label = T("Initial view", size=28, color=GOLD).move_to(pt(INITIAL_VIEW, -1.80))
    return VGroup(tick, label)


def discussion_pawns():
    return pawn(TEAL, DISCUSS[0], -0.24), pawn(GOLD, DISCUSS[1], 0.24)


def discussion_argument():
    # No example argument is supplied by the narration.
    card = boxed_label("New argument", color=PURPLE, size=32, pad=0.25, fill_opacity=0.23)
    card.box.set_fill("#352849", opacity=1)
    return card.move_to(pt(0.95, 2.16))


def group_average(x):
    pointer = Triangle(color=GOLD, fill_opacity=1, stroke_width=0).scale(0.30).rotate(PI)
    pointer.move_to(pt(x, -0.79))
    label = T("Group average", size=30, color=GOLD).move_to(pt(x, -0.20))
    return VGroup(pointer, label)


def polarization_label(text="Schematic group polarization"):
    return T(text, size=32).move_to(pt(0, -2.79))


def option_card(x):
    outline = Polygon(pt(-1.30, -0.77), pt(1.30, -0.77), pt(1.30, 0.47), pt(0.99, 0.77),
                      pt(-1.30, 0.77), color=PAPER_EDGE, stroke_width=3, fill_color=PAPER, fill_opacity=1)
    fold = Polygon(pt(0.99, 0.77), pt(1.30, 0.47), pt(0.99, 0.47),
                   stroke_width=0, fill_color=PAPER_EDGE, fill_opacity=1)
    return VGroup(outline, fold).move_to(pt(x, -0.82))


class S00Hook(SpokenScene):
    def construct(self):
        deck, cutout, focal, neighbor, far = street()
        close = VGroup(deck, cutout, focal)
        close.scale(1.12, about_point=pt(0, 0.55))
        diagram = scope_tag("Schematic", size=28, color=TEXT)
        self.add(tabletop(), close, diagram)
        self.at("Social cues", lead=0)
        self.play(focal.animate.shift(UP * 0.58), run_time=1.85)
        self.at("a hesitant crowd")
        self.play(lean(focal, -0.49, 1.54))
        self.at("Watch one bystander")
        self.play(focal.animate.shift(DOWN * 0.58), FadeOut(diagram), run_time=1.21)
        self.play(lean(focal, 0.36, 1.10))
        self.at("Now widen the view", lead=0.55)
        self.play(close.animate.scale(1 / 1.12, about_point=pt(0, 0.55)),
                  FadeIn(neighbor, shift=LEFT * 0.45), FadeIn(far, shift=LEFT * 0.40), run_time=1.85)
        focus = foot_focus(focal)
        self.at("what that person does")
        self.play(GrowFromCenter(focus), run_time=0.81)
        self.at("whether anyone steps in")
        self.play(FadeOut(focus), neighbor.animate.shift(UP * 0.82), run_time=1.62)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Social Influence, Conformity, Obedience and Group Dynamics"
    TITLE = "Individual Choices, Group Outcomes"

    def construct(self):
        self.add(tabletop(), *street(after_hook=True))
        title = fit_text(self.TITLE, max_w=11.8, size=49, min_size=34,
                         font=TITLE_FONT).move_to(pt(0, 3.19))
        self.play(FadeIn(title, shift=DOWN * 0.22), run_time=0.45)
        self.wait(1.03)
        self.play(FadeOut(title, shift=UP * 0.16), run_time=0.45)
        self.wait(0.10)


class S02Intercom(SpokenScene):
    def construct(self):
        deck, cutout, focal, neighbor, far = street(after_hook=True)
        room, speaker = booth(), intercom()
        self.add(tabletop(), deck, cutout, focal, neighbor, far)
        self.at("tested helping", lead=1.52)
        self.play(ReplacementTransform(deck, room), FadeOut(neighbor, shift=RIGHT * 0.50),
                  FadeOut(far, shift=RIGHT * 0.45), run_time=2.10)
        self.play(focal.animate.shift(pt(*BOOTH_SEAT) - pt(*FOCAL)), run_time=1.58)
        self.at("Each student heard")
        self.play(ReplacementTransform(cutout, speaker), run_time=1.45)
        sound = waveform()
        self.at("sounded like a seizure")
        self.play(Create(sound), run_time=0.83)
        self.play(sound.animate.shift(RIGHT * 2.65 + DOWN * 0.50).scale(1.36), run_time=1.64)
        self.play(FadeOut(sound), run_time=0.40)
        imagined = listener_outlines()
        self.at("believed more people")
        self.play(LaggedStart(*(FadeIn(person, shift=LEFT * 0.22) for person in imagined),
                              lag_ratio=0.35), run_time=1.47)
        self.at("fewer sought help")
        self.play(focal.animate.shift(DOWN * 0.49), run_time=1.38)
        self.play(lean(focal, 0.13, 0.48))
        self.at("seizure ended", lead=0.06)
        self.play(FadeOut(imagined), run_time=0.54)
        self.at("Responses also took longer")
        self.play(focal.animate.shift(DOWN * 0.93), run_time=1.72)
        self.finish()


class S03Diffusion(SpokenScene):
    def construct(self):
        room, speaker = booth(), intercom()
        focal = pawn(TEAL, BOOTH_EXIT)
        others = listener_outlines()
        tile = boxed_label("Responsibility", color=PURPLE, size=30, fill_opacity=0.22)
        tile.move_to(pt(1.11, -2.82))
        result = pooled_result()
        self.add(tabletop(), room, speaker, focal)
        self.at("listeners think others", lead=0.85)
        self.play(LaggedStart(*(FadeIn(person, shift=UP * 0.24) for person in others),
                              lag_ratio=0.37), run_time=1.73)
        self.at("each feels less responsible")
        self.play(FadeIn(tile, shift=RIGHT * 0.23), run_time=0.93)
        self.play(tile.animate.move_to(pt(2.17, -2.82)), run_time=1.34)
        diffusion = T("Diffusion of responsibility", size=34, color=PURPLE).move_to(pt(3.40, 2.82))
        self.at("diffusion of responsibility")
        self.play(FadeIn(diffusion), tile.animate.move_to(pt(3.65, -2.82)), run_time=1.75)
        self.at("This drop in one person's")
        self.play(FadeOut(diffusion), focal.animate.shift(pt(*BOOTH_WAIT) - pt(*BOOTH_EXIT)), run_time=1.65)
        self.play(lean(focal, -0.17, 0.58))
        effect = boxed_label("Bystander effect", color=TEAL, size=39, pad=0.28).move_to(pt(3.40, -0.68))
        effect.box.set_fill(TEAL_INK, opacity=1)
        effect.label.set_color(TEXT)
        self.at("is called the bystander effect")
        self.play(FadeIn(effect, shift=UP * 0.14), run_time=1.10)
        self.at("Across studies")
        sound = waveform()
        self.play(FadeOut(effect), FadeOut(tile), FadeOut(others), Create(sound), run_time=1.06)
        self.at("effect was smaller", lead=0.18)
        self.play(FadeIn(result[1]), sound.animate.shift(RIGHT * 2.07), run_time=1.04)
        self.at("dangerous emergencies")
        self.play(FadeIn(result[0], shift=DOWN * 0.17), FadeOut(sound, shift=RIGHT * 0.53), run_time=0.90)
        self.finish()


class S04StreetCameras(SpokenScene):
    def construct(self):
        room, speaker = booth(), intercom()
        result = pooled_result()
        focal = pawn(TEAL, BOOTH_WAIT, -0.17)
        deck, cutout = curb(), conflict()
        neighbor = pawn(GOLD, NEIGHBOR)
        far = pawn(GOLD, FAR, 0.13)
        finder = viewfinder()
        rate = street_result()
        self.add(tabletop(), room, speaker, focal, result)
        self.at("Street cameras", lead=0)
        self.play(FadeOut(result), run_time=0.34)
        self.play(ReplacementTransform(room, deck), ReplacementTransform(speaker, cutout), run_time=1.36)
        self.play(focal.animate.shift(pt(*FOCAL) - pt(*BOOTH_WAIT)),
                  FadeIn(neighbor, shift=UP * 0.44), FadeIn(far, shift=LEFT * 0.42), run_time=1.18)
        self.at("a view of the crowd")
        self.play(Create(finder), run_time=0.88)
        self.at("nine out of ten")
        self.play(swap(finder, rate, run_time=1.16))
        self.at("recorded public conflicts", lead=0)
        self.play(lean(neighbor, 0.18, 1.04))
        self.at("bystander intervened")
        self.play(neighbor.animate.shift(pt(0.63, 0.55) - pt(*NEIGHBOR)), run_time=1.77)
        record = incident_record()
        self.at("Each incident counted once")
        self.play(neighbor.animate.shift(pt(*INTERVENER) - pt(0.63, 0.55)),
                  ReplacementTransform(cutout, record.box), run_time=0.98)
        self.play(FadeIn(record.label), run_time=0.55)
        self.at("several people helped", lead=0.48)
        self.play(far.animate.shift(LEFT * 0.85 + UP * 0.54),
                  neighbor.animate.shift(UP * 0.22), run_time=1.74)
        self.finish()


class S05PredictCounting(SpokenScene):
    def construct(self):
        deck, focal, other = counting_world()
        focal.shift(pt(*FOCAL) - pt(*PAIR[0]))
        focal.figure.rotate(-0.17, about_point=focal.pivot.get_center())
        other.shift(pt(FAR[0] - 0.85, FAR[1] + 0.54) - pt(*PAIR[1]))
        other.figure.rotate(0.13, about_point=other.pivot.get_center())
        rate = street_result()
        record = incident_record()
        intervened = pawn(GOLD, (INTERVENER[0], INTERVENER[1] + 0.22), 0.18)
        question = counting_question()
        self.add(tabletop(), deck, focal, other, rate, record, intervened)
        self.at("To see how", lead=0)
        self.play(FadeOut(record, shift=UP * 0.22), FadeOut(rate),
                  FadeOut(intervened, shift=UP * 0.33), run_time=1.03)
        self.at("start with just", lead=0.74)
        self.play(
            focal.animate.become(pawn(TEAL, PAIR[0])),
            other.animate.become(pawn(GOLD, PAIR[1])),
            run_time=1.37,
        )
        self.at("chance that somebody")
        self.play(focal.animate.shift(UP * 0.84), run_time=1.94, rate_func=there_and_back)
        self.at("several ways")
        self.play(other.animate.shift(UP * 0.80), run_time=1.93, rate_func=there_and_back)
        self.at("Which is simpler", lead=0.33)
        self.play(FadeIn(question.question, shift=DOWN * 0.17), run_time=0.80)
        self.at("the ways somebody")
        self.play(FadeIn(question.chips[0], shift=UP * 0.11), other.animate.shift(UP * 1.03), run_time=0.91)
        self.at("the ways nobody", lead=0)
        self.play(FadeIn(question.chips[1], shift=RIGHT * 1.18, rate_func=linear),
                  other.animate(rate_func=linear).shift(DOWN * 1.03), run_time=2.00)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(tabletop(), *counting_world(), counting_question())
        self.wait(4.5)


class S07Complement(SpokenScene):
    def construct(self):
        deck, focal, other = counting_world()
        outline = outcome_outline()
        formula, some, none = complement_equation()
        self.add(tabletop(), deck, focal, other)
        self.at("Nobody helps only", lead=0)
        self.play(Create(outline), run_time=1.35)
        self.at("Every other outcome", lead=0.70)
        self.play(FadeOut(outline), focal.animate.shift(UP * 2.57), run_time=0.65)
        self.play(focal.animate.shift(DOWN * 2.57), run_time=0.42)
        self.play(other.animate.shift(UP * 2.57), run_time=0.61)
        self.play(other.animate.shift(DOWN * 2.57), run_time=0.42)
        self.play(focal.animate.shift(UP * 2.57), other.animate.shift(UP * 2.57), run_time=0.67)
        self.play(focal.animate.shift(DOWN * 2.57), other.animate.shift(DOWN * 2.57), run_time=0.49)
        self.at("The chance somebody helps")
        self.play(FadeIn(outline), run_time=0.33)
        self.play(outline.animate.stretch(0.14, 1).move_to(pt(0, 1.66)).set_stroke(INK), run_time=0.53)
        self.at("one minus", lead=0.28)
        self.play(swap(outline, formula, run_time=0.72))
        self.play(FadeIn(some), run_time=0.38)
        self.at("chance nobody helps", lead=0)
        self.play(FadeIn(none), run_time=0.58)
        focus = foot_focus(focal)
        self.at("To understand a group", lead=0.08)
        self.play(GrowFromCenter(focus), run_time=1.02)
        self.at("track each person's choices", lead=0.14)
        self.play(lean(focal, -0.48, 1.28), rate_func=there_and_back)
        self.at("across the group", lead=0.73)
        self.play(FadeOut(focus), GrowFromCenter(outcome_outline(GOLD, fill=0.24)), run_time=1.42)
        self.finish()


class S08IndependentModel(SpokenScene):
    def construct(self):
        deck, focal, other = counting_world()
        prior, some, none = complement_equation()
        outline = outcome_outline(GOLD, fill=0.24)
        board, title = model_slate()
        positions, people = model_positions(), model_bystanders()
        count = model_label(f"{BYSTANDERS} bystanders")
        self.add(tabletop(), deck, focal, other, prior, some, none, outline)
        self.at("Suppose 10 bystanders", lead=0)
        self.play(FadeOut(VGroup(prior, some, none, outline)), run_time=0.29)
        self.play(ReplacementTransform(deck[0], board), FadeOut(VGroup(*deck[1:])),
                  ReplacementTransform(focal, people[0]), FadeOut(other), FadeIn(positions),
                  FadeIn(VGroup(*people[1:])), run_time=0.74)
        self.play(FadeIn(title), FadeIn(count), run_time=0.43)
        self.at("decide independently", lead=0)
        independence = T("Independent decisions", size=45, color=INK).move_to(pt(0, 0.88))
        self.play(FadeIn(independence), run_time=0.79)
        self.at("one person's choice")
        self.play(people[0].animate.shift(UP * 0.60), run_time=0.89)
        self.at("odds unchanged")
        unchanged = T("Other odds unchanged", size=45, color=INK).move_to(independence)
        self.play(swap(independence, unchanged, run_time=0.85))
        chance = M(f"p = {HELP:.2f}", size=74, color=TEAL_INK).move_to(pt(0, 0.88))
        self.at("20 % chance", lead=0.22)
        self.play(swap(unchanged, chance, run_time=1.07), people[0].animate.shift(DOWN * 0.60),
                  run_time=1.07)
        subtraction = M(f"1 − {HELP:.2f}", size=68, color=TEAL_INK)
        stays = M(f"= {STAY:.2f}", size=68, color=TEAL_INK)
        complement = VGroup(subtraction, stays).arrange(RIGHT, buff=0.24).move_to(pt(0, 0.88))
        self.at("1 minus", lead=0.14)
        self.play(swap(chance, subtraction, run_time=1.07))
        self.at("gives 0", lead=0)
        self.play(Write(stays), run_time=1.08)
        factors = model_odds(STAY)
        self.play(FadeIn(factors[0]), run_time=0.48)
        self.at("Nobody helps only", lead=0.06)
        self.play(FadeOut(count),
                  LaggedStart(*(FadeIn(factor) for factor in factors[1:]), lag_ratio=0.28),
                  run_time=2.34)
        power = model_expression()
        self.at("multiply 10 copies", lead=0)
        self.play(swap(complement, power, run_time=1.53))
        self.finish()


class S09ModelResult(SpokenScene):
    def construct(self):
        board, title = model_slate()
        positions, people = model_positions(), model_bystanders()
        factors, chances = model_odds(STAY), model_odds(HELP)
        power = model_expression()
        no_help = model_expression(right=f"≈ {NONE:.3f}")
        none_label = model_label(OPTIONS[1])
        subtraction = model_expression(left="1 −")
        decimal = model_expression(left="1 −", right=f"≈ {ANY:.3f}")
        percent, any_label = result_percent(), model_label(OPTIONS[0], GOLD_INK)
        self.add(tabletop(), board, title, positions, people, factors, power)
        self.at("That gives about", lead=0)
        self.play(swap(power, no_help, run_time=1.20))
        self.at("nobody helping")
        self.play(FadeIn(none_label, shift=UP * 0.14), run_time=0.71)
        self.at("Subtract it from")
        self.play(swap(no_help, subtraction, run_time=0.98), FadeOut(none_label), FadeOut(factors),
                  run_time=0.98)
        self.at("get about .893", lead=0.06)
        self.play(swap(subtraction, decimal, run_time=1.07))
        self.at("or 89", lead=0.08)
        self.play(swap(decimal, percent, run_time=1.24))
        self.play(FadeIn(any_label), run_time=0.58)
        self.at("low odds per person")
        self.play(LaggedStart(*(FadeIn(chance) for chance in chances), lag_ratio=0.21), run_time=1.83)
        self.at("the crowd can produce")
        group_rail = model_positions(group=True)[0]
        self.play(Transform(positions[0], group_rail), run_time=2.12)
        self.finish()


class S10Polarization(SpokenScene):
    def construct(self):
        board, title = model_slate()
        positions, people = model_positions(group=True), model_bystanders()
        chances = model_odds(HELP)
        deck = curb()
        focal, other = pawn(TEAL, PAIR[0]), pawn(GOLD, PAIR[1])
        discussion_deck, scale = discussion_board(), discussion_scale()
        discussing_focal, discussing_other = discussion_pawns()
        endpoints = discussion_endpoints()
        schematic = polarization_label("Schematic")
        percent, any_label = result_percent(), model_label(OPTIONS[0], GOLD_INK)
        self.add(tabletop(), board, title, positions, people, chances, percent, any_label)
        self.at("Real bystanders", lead=0)
        self.play(FadeOut(VGroup(title, percent, any_label, chances)), run_time=0.39)
        self.play(FadeOut(positions), FadeOut(VGroup(*people[1:])), ReplacementTransform(board, deck[0]),
                  FadeIn(VGroup(*deck[1:])), ReplacementTransform(people[0], focal),
                  FadeIn(other, shift=LEFT * 0.35), run_time=2.06)
        self.at("Seeing someone step")
        self.play(other.animate.shift(UP * 1.75), run_time=1.46)
        self.at("can prompt others", lead=0)
        self.play(lean(focal, -0.46, 1.33))
        self.at("Discussion also gives")
        self.play(ReplacementTransform(deck[0], discussion_deck), FadeOut(VGroup(*deck[1:])), Create(scale),
                  ReplacementTransform(focal, discussing_focal), ReplacementTransform(other, discussing_other),
                  run_time=1.68)
        self.play(FadeIn(schematic), FadeIn(endpoints), run_time=0.55)
        bracket = VMobject(color=GOLD, stroke_width=5).set_points_as_corners([
            pt(-4.65, 1.44), pt(-4.65, 1.78), pt(4.65, 1.78), pt(4.65, 1.44),
        ])
        ingroups = boxed_label("In-groups", color=INK, size=36, pad=0.15).move_to(pt(0, 2.32))
        ingroups.box.set_fill(GOLD, opacity=1).set_stroke(GOLD)
        self.at("follow the shared", lead=0)
        self.play(FadeIn(bracket), run_time=0.65)
        self.at("called in")
        self.play(FadeIn(ingroups), run_time=0.68)
        start = initial_view()
        average = group_average(INITIAL_VIEW)
        argument = discussion_argument()
        self.at("New arguments", lead=0.57)
        self.play(FadeOut(ingroups), FadeOut(bracket), FadeIn(start), FadeIn(average), run_time=0.86)
        self.play(FadeIn(argument, shift=LEFT * 0.70), run_time=1.35)
        self.at("When discussion strengthens")
        self.play(average.animate.shift(RIGHT * (FINAL_VIEW - INITIAL_VIEW)), run_time=2.37)
        self.at("group polarization")
        self.play(swap(schematic, polarization_label(), run_time=0.93))
        self.finish()


class S11Groupthink(SpokenScene):
    def construct(self):
        board, scale = discussion_board(), discussion_scale()
        focal, other = discussion_pawns()
        argument = discussion_argument()
        prior = polarization_label()
        endpoints, start, average = discussion_endpoints(), initial_view(), group_average(FINAL_VIEW)
        alternative, option = option_card(-0.40), option_card(2.50)
        folded = alternative.copy().stretch(0.09, 1, about_point=alternative.get_bottom())
        lifted = alternative.copy()
        preferred = boxed_label("Preferred option", color=PURPLE, size=30, fill_opacity=0.22)
        preferred.box.set_fill("#352849", opacity=1)
        preferred.move_to(pt(1.26, 2.16))
        self.add(tabletop(), board, scale, endpoints, start, focal, other, argument, prior, average)
        self.at("Feeling pushed to agree", lead=0)
        self.play(FadeOut(VGroup(scale, endpoints, start, prior, average, argument.label)), run_time=0.41)
        self.play(ReplacementTransform(argument.box, option), FadeIn(alternative, shift=DOWN * 0.18),
                  run_time=1.23)
        self.at("drop alternatives")
        self.play(Transform(alternative, folded), run_time=1.08)
        groupthink = T("Groupthink", size=42, weight=BOLD).move_to(pt(0, 2.09))
        debated = T("Debated model", size=30).move_to(pt(0, 1.30))
        self.at("That's groupthink")
        self.play(FadeIn(groupthink), run_time=0.72)
        self.at("debated model")
        self.play(FadeIn(debated), run_time=0.63)
        self.at("A leader who pushes")
        self.play(FadeOut(groupthink), FadeOut(debated), lean(other, -0.38, 0.91), run_time=0.91)
        self.play(FadeIn(preferred, shift=LEFT * 0.30), run_time=0.74)
        self.at("make it harder")
        self.play(Transform(alternative, lifted.copy().stretch(0.53, 1, about_point=lifted.get_bottom())),
                  lean(focal, -0.23, 0.64), run_time=0.64)
        self.at("speak up")
        self.play(Transform(alternative, folded), run_time=1.05)
        outside = boxed_label("Outside reviewer", color=INK, size=28, pad=0.22)
        outside.box.set_fill(PAPER, opacity=1).set_stroke(PAPER_EDGE)
        outside.set_x(-2.08, direction=RIGHT).set_y(-0.72)
        self.at("outside reviewer", lead=0.24)
        flat = outside.box.copy()
        outside.box.stretch(0.08, 1, about_point=outside.box.get_bottom())
        self.add(outside.box)
        self.play(FadeOut(preferred), Transform(outside.box, flat), run_time=0.96)
        self.play(FadeIn(outside.label), run_time=0.47)
        self.at("bring back an option", lead=0)
        edge, bottom = lifted.get_left()[0], lifted.get_bottom()[1]
        prop_tip = pt(edge - 0.23, bottom - 0.09)
        prop = Polygon(prop_tip, pt(edge + 0.03, bottom), pt(edge + 0.03, bottom - 0.09),
                       stroke_width=0, fill_color=TEXT, fill_opacity=0.8)
        self.play(GrowFromPoint(prop, prop_tip), Transform(alternative, lifted),
                  lean(focal, 0.23, 1.52), run_time=1.52)
        self.finish()


class S12End(EndCard):
    LINE = "Measure individual choices and group outcomes separately."
