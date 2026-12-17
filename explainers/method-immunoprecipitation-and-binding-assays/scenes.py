"""Immunoprecipitation: follow the catch from the tube to the blot.

Color map: gold is X, teal is Y, gray is other extract proteins,
silver is the bead, white is the antibody, and red marks the warning.
"""

import os

import numpy as np
from manim import (
    BOLD, DEGREES, DOWN, LEFT, ORIGIN, RIGHT, UP, Arrow, Circle, Create,
    DashedLine, FadeIn, FadeOut, Line, ManimColor, Polygon, RoundedRectangle,
    Scene, Succession, Transform, VGroup, VMobject, interpolate_color, smooth,
    there_and_back,
)

from bp_parts import caption, place_label
from bp_style import EndCard, GOLD, GREY, RED, SITE_NAME, TEAL, TEXT, TITLE_FONT, SpokenScene, T, TitleCard


SLATE = ManimColor("#29303C")
GLASS = "#9DACC0"
EXTRACT = "#4E6076"
SILVER = "#E3E9F0"
DARK_INK = "#263043"
MEMBRANE = "#C8D0D8"
LANE = "#DBE1E6"
FOCUS = "#CBDFEF"
LANE_X = (-2.57, 2.57)
TUBE_TOP = 0.44
TUBE_BOTTOM = -3.35
PAIR_Y = -1.45
PAIR_WIDTH = 1.38
PAIR_HEIGHT = 0.96
BAND_Y = -0.88
BEAD_RADIUS = 0.75
GRIP_X = -0.23  # From the X/Y seam, toward the center of X.
GRIP_Y = PAIR_Y + PAIR_HEIGHT / 2
LIFT_Y = 0.37  # Bottom of the lifted pair clears the liquid.
PARALLEL_DIP_Y = -2.05
PARALLEL_LIFT = LIFT_Y - PARALLEL_DIP_Y
CONTROL_LIFT = 1.62


def point(x, y):
    return np.array([x, y, 0.0])


class Slate:
    def setup(self):
        super().setup()
        self.camera.background_color = SLATE


def protein(name, x, y):
    color = GOLD if name == "X" else TEAL
    block = RoundedRectangle(
        width=PAIR_WIDTH, height=PAIR_HEIGHT, corner_radius=0.15,
        stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=1,
    ).move_to(point(x, y))
    return VGroup(block, T(name, 36, DARK_INK, weight=BOLD).move_to(block))


def protein_pair(x=0, y=PAIR_Y, *, gap=0):
    offset = (PAIR_WIDTH + gap) / 2
    return VGroup(protein("X", x - offset, y), protein("Y", x + offset, y))


def tube(x=0, width=5.0):
    """Open rim, curved base, and a single fill showing the extract."""
    left, right = x - width / 2, x + width / 2
    base = TUBE_BOTTOM
    wall = VMobject(stroke_color=GLASS, stroke_width=4)
    fluid = VMobject(stroke_width=0, fill_color=EXTRACT, fill_opacity=1)
    for path, top in ((wall, TUBE_TOP), (fluid, TUBE_TOP - 1.0)):
        path.start_new_path(point(left, top))
        path.add_line_to(point(left, base + 0.72))
        path.add_cubic_bezier_curve_to(point(left, base + 0.15), point(left + 0.46, base), point(left + 0.93, base))
        path.add_line_to(point(right - 0.93, base))
        path.add_cubic_bezier_curve_to(point(right - 0.46, base), point(right, base + 0.15), point(right, base + 0.72))
        path.add_line_to(point(right, top))
    fluid.close_path()
    return VGroup(fluid, wall)


def spare_proteins():
    return VGroup(
        RoundedRectangle(width=0.82, height=0.49, corner_radius=0.11,
                         stroke_width=0, fill_color=GREY, fill_opacity=1)
        .rotate(-0.24).move_to(point(-1.52, -2.70)),
        Polygon(point(-0.63, -2.93), point(-0.36, -2.43), point(0.03, -2.81),
                stroke_width=0, fill_color=GREY, fill_opacity=1),
        RoundedRectangle(width=0.78, height=0.50, corner_radius=0.08,
                         stroke_width=0, fill_color=GREY, fill_opacity=1)
        .rotate(0.31).move_to(point(1.19, -2.66)),
    )


def coated_bead(grip_x, grip_y):
    """Tilt an upright Y and anchor one arm tip at the given contact point."""
    rim = ManimColor("#8192A8")
    bead = VGroup()
    for fraction in np.linspace(0, 0.96, 25):
        shade = interpolate_color(rim, ManimColor(SILVER), fraction ** 0.63)
        bead.add(Circle(radius=BEAD_RADIUS * (1 - fraction), stroke_width=0,
                        fill_color=shade, fill_opacity=1).shift(point(-0.17, 0.20) * fraction))

    fork = point(0, 1.11)
    antibody = VGroup(
        Line(point(0, BEAD_RADIUS - 0.025), fork),
        Line(fork, fork + point(-0.50, 0.42)),
        Line(fork, fork + point(0.65, 0.54)),
    ).set_stroke(TEXT, 7).rotate(-103 * DEGREES, about_point=ORIGIN)
    return VGroup(bead, antibody).shift(point(grip_x, grip_y) - antibody[2].get_end())


def rig_labels(bead):
    center = bead[0][0].get_center()
    bead_name = T("Bead", 28, DARK_INK, weight=BOLD).move_to(center)
    antibody_name = T("Antibody", 28, weight=BOLD).move_to(center + point(2.57, 0.51))
    return VGroup(bead_name, antibody_name)


def pair_headers(y):
    return VGroup(
        T("Antibody to X", 30, weight=BOLD).move_to(point(LANE_X[0], y)),
        T("Unrelated antibody (control)", 30, weight=BOLD).move_to(point(LANE_X[1], y)),
    )


def parallel_tubes(*, final=False):
    tubes = VGroup(*(tube(x, width=4.64) for x in LANE_X))
    pairs = VGroup(*(protein_pair(x + 0.26, PARALLEL_DIP_Y) for x in LANE_X))
    grip_y = PARALLEL_DIP_Y + PAIR_HEIGHT / 2
    beads = VGroup(coated_bead(LANE_X[0] + 0.26 + GRIP_X, grip_y),
                   coated_bead(LANE_X[1] + 0.26 + GRIP_X, grip_y + 0.62))
    labels = VGroup(*(rig_labels(bead) for bead in beads))
    headers = pair_headers(3.22)
    if final:
        VGroup(beads[0], pairs[0], labels[0]).shift(UP * PARALLEL_LIFT)
        VGroup(beads[1], labels[1]).shift(UP * CONTROL_LIFT)
    return tubes, pairs, beads, headers, labels


def blot_band(x):
    """Layer soft, irregular edges around a dense stripe at the same Y level."""
    band = VGroup()
    for width, height, opacity in [(2.77, 0.52, 0.17), (2.66, 0.43, 0.47), (2.55, 0.34, 0.97)]:
        stripe = VMobject(stroke_width=0, fill_color=DARK_INK, fill_opacity=opacity)
        stripe.set_points_smoothly([
            point(x - width / 2, BAND_Y),
            point(x - width * 0.41, BAND_Y + height * 0.35),
            point(x - width * 0.12, BAND_Y + height * 0.45),
            point(x + width * 0.35, BAND_Y + height * 0.39),
            point(x + width / 2, BAND_Y - height * 0.05),
            point(x + width * 0.40, BAND_Y - height * 0.37),
            point(x + width * 0.04, BAND_Y - height * 0.45),
            point(x - width * 0.38, BAND_Y - height * 0.34),
            point(x - width / 2, BAND_Y),
        ])
        band.add(stripe)
    return band


def blot_title():
    return VGroup(
        T("Western blot for Y", 46, font=TITLE_FONT),
        T("(Example)", 46, font=TITLE_FONT),
    ).arrange(RIGHT, buff=0.23).move_to(point(0, 2.93))


def blot():
    frame = RoundedRectangle(
        width=10.46, height=4.25, corner_radius=0.19,
        stroke_color=GLASS, stroke_width=3, fill_color=MEMBRANE, fill_opacity=1,
    ).move_to(point(0, -0.90))
    lanes = VGroup(*(
        RoundedRectangle(width=3.66, height=3.73, corner_radius=0.10,
                         stroke_width=0, fill_color=LANE, fill_opacity=1).move_to(point(x, -0.90))
        for x in LANE_X
    ))
    title = blot_title()
    headers = pair_headers(1.88)
    tick = Line(point(-5.27, BAND_Y), point(-4.72, BAND_Y), stroke_width=4, color=DARK_INK)
    tick_label = T("Y size", 28, weight=BOLD).move_to(point(-6.02, BAND_Y))
    bands = VGroup(*(blot_band(x) for x in LANE_X))
    return VGroup(frame, lanes), title, headers, VGroup(tick, tick_label), bands


def outline(x, y, width, height, color=FOCUS, stroke=4):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.14,
        stroke_color=color, stroke_width=stroke, fill_opacity=0,
    ).move_to(point(x, y))


def no_band_bracket():
    arms = VGroup()
    for side in (-1, 1):
        edge = LANE_X[1] + side * 1.47
        arm = VMobject(stroke_color=DARK_INK, stroke_width=9)
        arm.set_points_as_corners([
            point(edge - side * 0.48, BAND_Y + 0.51), point(edge, BAND_Y + 0.51),
            point(edge, BAND_Y - 0.51), point(edge - side * 0.48, BAND_Y - 0.51),
        ])
        arms.add(arm)
    return arms


def band_pointer(x):
    return Arrow(point(x, BAND_Y - 1.55), point(x, BAND_Y - 0.36), buff=0,
                 color=DARK_INK, stroke_width=9, tip_length=0.32)


def lane_bracket(first_x, last_x):
    """An open bracket outside the membrane, aligned with the columns above it."""
    left, right = first_x - 1.60, last_x + 1.60
    bracket = VMobject(stroke_color=TEXT, stroke_width=12)
    bracket.set_points_as_corners([
        point(left, -3.12), point(left, -3.47),
        point(right, -3.47), point(right, -3.12),
    ])
    return bracket


def hook_picture():
    x, y = protein_pair(gap=1.32)
    question = T("?", 44, weight=BOLD).move_to(point(0, PAIR_Y))
    return VGroup(tube(), spare_proteins(), x, y, question)


def title_picture(title):
    method, question_text = title.split(": ", 1)
    heading = VGroup(
        T(method + ":", 56, font=TITLE_FONT),
        T(question_text, 56, font=TITLE_FONT),
    ).arrange(DOWN, buff=0.21).move_to(point(0, 1.32))
    brand = T(SITE_NAME, 28, weight=BOLD).next_to(heading, UP, buff=0.38)
    x, y = protein_pair(y=-0.75, gap=2.1)
    question = T("?", 64, weight=BOLD).move_to(point(0, -0.75))
    return VGroup(brand, heading, x, question, y)


class S01Title(Slate, TitleCard):
    LESSON = "Binding assays: immunoprecipitation, pull-down and gel shift"
    TITLE = "Immunoprecipitation: Does Protein Y Come Out With X?"

    def construct(self):
        # Start with the hook picture across the silent opening and the spoken question.
        self.add(hook_picture())
        self.wait(self.narration_s)


class S02Hook(Slate, SpokenScene):
    def construct(self):
        picture = hook_picture()
        _, _, x, y, _ = picture
        self.at("How do you test")
        self.add(picture)
        self.at("protein Y comes")
        self.play(y[0].animate.set_fill("#B7F3F5").set_stroke("#B7F3F5", 14), run_time=0.65)
        self.at("with protein X")
        self.play(
            y[0].animate.set_fill(TEAL).set_stroke(TEAL, 3),
            x[0].animate.set_fill("#FDE5A7").set_stroke("#FDE5A7", 14),
            run_time=0.80,
        )
        self.play(x[0].animate.set_fill(GOLD).set_stroke(GOLD, 3), run_time=1.20)
        self.at("Immunoprecipitation pulls out")
        self.remove(picture)
        self.add(title_picture(S01Title.TITLE))
        self.finish()


class S03Trick(Slate, SpokenScene):
    def construct(self):
        vessel, other = tube(), spare_proteins()
        pair = protein_pair(gap=1.32)
        question = T("?", 44, weight=BOLD).move_to(point(0, PAIR_Y))
        self.add(vessel, other, pair, question)
        self.at("Suppose Y is already")
        self.play(FadeOut(question), run_time=0.32)
        self.play(pair[0].animate.shift(RIGHT * 0.66),
                  pair[1].animate.shift(LEFT * 0.66), run_time=1.35)

        bead = coated_bead(GRIP_X, GRIP_Y + 2.35)
        bead_label, antibody_label = rig_labels(bead)
        self.at("A Y shaped grabber")
        self.play(FadeIn(bead), run_time=0.80)
        self.at("antibody attaches")
        self.play(FadeIn(antibody_label), run_time=0.40)
        self.at("a bead", lead=0.28)
        self.play(FadeIn(bead_label), run_time=0.40)
        grabber = VGroup(bead, bead_label, antibody_label)

        self.at("Lower the bead in")
        self.play(grabber.animate.shift(DOWN * 2.35), run_time=2.85)
        self.at("Lift the bead out")
        lift = UP * (LIFT_Y - PAIR_Y)
        self.play(grabber.animate.shift(lift), pair.animate.shift(lift), run_time=3.45, rate_func=smooth)
        self.finish()


class S04Extract(Slate, SpokenScene):
    def construct(self):
        vessel, pair = tube(), protein_pair()
        self.at("Start with an unheated")
        self.add(vessel, spare_proteins(), pair)
        label = place_label(T("Unheated extract", 32, weight=BOLD), vessel, dirs=(RIGHT,), buff=0.30)
        self.at("called an extract")
        self.play(FadeIn(label), run_time=1.10)
        self.at("partners stay attached")
        self.play(FadeIn(outline(0, PAIR_Y, 3.35, 1.58, stroke=8)), run_time=1.25)
        self.finish()


class S05ParallelControl(Slate, SpokenScene):
    def construct(self):
        tubes, pairs, beads, headers, labels = parallel_tubes()
        vessel, pair, other = tube(), protein_pair(), spare_proteins()
        label = place_label(T("Unheated extract", 32, weight=BOLD), vessel, dirs=(RIGHT,), buff=0.30)
        callout = outline(0, PAIR_Y, 3.35, 1.58, stroke=8)
        self.add(vessel, pair, other, label, callout)
        self.at("Next split the extract")
        self.play(FadeOut(label), FadeOut(other), FadeOut(callout), run_time=0.80)
        self.play(Transform(vessel, tubes[0]), Transform(pair, pairs[0]), run_time=1.00)
        self.play(FadeIn(tubes[1]), FadeIn(pairs[1]), run_time=0.82)
        pairs[0] = pair
        self.at("One gets a bead")
        self.play(FadeIn(beads[0]), run_time=0.62)
        self.at("a bead with")
        self.play(FadeIn(labels[0][0]), run_time=0.35)
        self.at("antibody to X")
        self.play(FadeIn(labels[0][1]), FadeIn(headers[0]), run_time=0.60)
        self.at("The second is a comparison")
        self.play(tubes[1][1].animate.set_stroke(FOCUS, 7), run_time=1.9, rate_func=there_and_back)
        self.at("Its bead carries")
        self.play(FadeIn(beads[1]), FadeIn(labels[1][0]), run_time=0.75)
        self.at("unrelated antibody that")
        self.play(FadeIn(labels[1][1]), FadeIn(headers[1]), run_time=0.65)
        self.at("This control checks")
        self.play(beads[1][0][0].animate.set_stroke(FOCUS, 5), run_time=2.5, rate_func=there_and_back)
        self.at("Here the first bead")
        self.play(VGroup(beads[0], pairs[0], labels[0]).animate.shift(UP * PARALLEL_LIFT), run_time=2.18)
        self.at("the control bead brings")
        self.play(VGroup(beads[1], labels[1]).animate.shift(UP * CONTROL_LIFT), run_time=1.78)
        self.finish()


class S06WesternBlot(Slate, SpokenScene):
    def construct(self):
        tubes, pairs, beads, tube_headers, labels = parallel_tubes(final=True)
        frame, title, headers, tick, bands = blot()
        heading, qualifier = title
        self.add(tubes, pairs, beads, tube_headers, labels)
        self.at("Now check what each")
        frame.set_z_index(-1)
        self.play(FadeOut(VGroup(tubes, pairs, beads, tube_headers, labels)),
                  FadeIn(frame), run_time=1.85)
        self.at("a western blot uses")
        self.play(FadeIn(heading), run_time=1.30)
        self.at("This example blot")
        self.play(FadeIn(qualifier), run_time=0.85)

        self.at("The left column checks")
        self.play(FadeIn(headers[0]), run_time=0.76)
        self.play(self.pairing_arrow(LANE_X[0]))
        self.at("The right column checks")
        self.play(FadeIn(headers[1]), run_time=0.76)
        self.play(self.pairing_arrow(LANE_X[1]))

        self.at("Look for a stripe")
        self.play(Create(tick[0]), run_time=0.60)
        self.at("mark labeled Y size")
        self.play(FadeIn(tick[1]), run_time=0.72)
        self.at("If the blot detects")
        self.play(FadeIn(bands[0]), run_time=2.35)
        self.at("That stripe is called")
        pointer = band_pointer(LANE_X[0])
        self.play(FadeIn(pointer, shift=UP * 0.23), run_time=0.55)
        self.at("a band", lead=0)
        self.play(FadeOut(pointer), run_time=0.60)
        self.finish()

    def pairing_arrow(self, x):
        arrow = Arrow(point(x, 1.41), point(x, 0.08), buff=0, color=DARK_INK,
                      stroke_width=4, max_tip_length_to_length_ratio=0.22)
        return Succession(FadeIn(arrow, shift=DOWN * 0.14, run_time=0.68),
                          FadeOut(arrow, run_time=0.72))


class S07CleanOutcome(Slate, SpokenScene):
    def construct(self):
        frame, title, headers, tick, bands = blot()
        bands[0].set_z_index(1)
        self.add(frame, title, headers, tick, bands[0])
        guide = DashedLine(point(-4.67, BAND_Y), point(4.74, BAND_Y), dash_length=0.18,
                           dashed_ratio=0.48, color="#637187", stroke_width=3.8)
        both = lane_bracket(*LANE_X)
        self.at("compare both columns")
        self.play(Create(guide), FadeIn(both, shift=UP * 0.14), run_time=2.05)
        self.at("Here the left column")
        self.play(FadeOut(guide), FadeOut(both), run_time=0.40)
        self.at("left column gives")
        pointer = band_pointer(LANE_X[0])
        self.play(FadeIn(pointer, shift=UP * 0.23), run_time=0.60)
        self.at("the control shows")
        bracket = no_band_bracket()
        self.play(FadeOut(pointer), Create(bracket), run_time=0.72)
        self.at("That pattern supports")
        self.play(FadeOut(bracket), FadeIn(both), run_time=0.75)
        self.at("came out together")
        self.play(FadeOut(both), run_time=0.65)
        self.finish()


class S08Predict(Slate, SpokenScene):
    def construct(self):
        frame, title, headers, tick, bands = blot()
        self.add(frame, title, headers, tick, bands[0])
        self.at("gives a Y band")
        self.play(FadeIn(bands[1]), run_time=2.35)
        self.at("Can this run support")
        self.finish()


class S09PredictHold(Slate, Scene):
    def construct(self):
        self.add(*blot())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S10Reveal(Slate, SpokenScene):
    def finish(self):
        # Preserve the original cut point so the following audio starts on the same frame.
        self.wait(self.narration_s + 1 / 3 - self.elapsed() + 1e-6)

    def construct(self):
        self.add(*blot())
        right = LANE_X[1]
        warning = outline(right, -0.90, 3.32, 3.32, RED, stroke=12)
        self.at("check the control", lead=0)
        self.play(Create(warning), run_time=0.60)
        self.at("shows Y in the control")
        self.play(Transform(warning, outline(right, BAND_Y, 3.18, 1.15, RED, stroke=12)), run_time=1.12)
        self.at("With Y in the control")
        control = lane_bracket(right, right)
        self.play(FadeIn(control, shift=UP * 0.14), run_time=0.75)
        self.at("this run cannot tell")
        self.play(FadeOut(control), run_time=0.60)
        self.at("came out together", lead=0)
        self.play(FadeOut(warning), run_time=0.45)
        self.finish()


class S11Limit(Slate, SpokenScene):
    def construct(self):
        frame, title, headers, tick, bands = blot()
        clean_blot = VGroup(frame, title, headers, tick, bands[0])
        self.add(clean_blot)
        x = protein("X", -1.16, -1.49)
        y = protein("Y", 1.22, -1.49)
        bead = coated_bead(x.get_x() + PAIR_WIDTH / 2 + GRIP_X, x.get_y() + PAIR_HEIGHT / 2)
        complex_outline = outline(0.03, -1.46, 4.52, 1.70, GLASS)
        group = VGroup(complex_outline, bead, x, y, rig_labels(bead))
        self.at("there's a limit")
        self.remove(clean_blot)
        self.add(group)
        self.at("Coming out together")
        self.play(group.animate.shift(UP * 1.99), run_time=3.55)
        self.at("the same complex")
        name = place_label(T("Complex", 34, weight=BOLD), complex_outline, dirs=(DOWN,), buff=0.25)
        self.play(FadeIn(name), complex_outline.animate.set_stroke(FOCUS, 10), run_time=1.65)
        self.at("whose exact contacts")
        self.play(FadeIn(caption("Contacts unknown", size=40).set_x(0)), run_time=1.22)
        self.finish()


class S12End(Slate, EndCard):
    LINE = "Check the control before trusting X and Y came out together."
