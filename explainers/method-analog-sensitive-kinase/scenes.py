"""Schematic film for the analog-sensitive kinase lesson."""

from bp_parts import *
import kx_manim

# Blue: edited kinase. Gray: normal kinases and proteins. Orange: pocket piece.
# Teal: ATP. Purple: ATP bulk. Yellow P: phosphate. Green/red: band decisions.
SLATE = "#29303C"
kx_manim.BG = SLATE
PURPLE = "#B58CE0"
ORANGE = "#FFAD66"
PALE = "#CFD8E5"
BAND_INK = "#303A4C"
LEFT_KINASE = -3.2
RIGHT_KINASE = 3.2
CONTROL_LANE = -2.65
EDITED_LANE = 2.65
GEL_SOLO = 0.7
ROWS = (1.23, -0.10, -1.53)


def point(x, y):
    return np.array([x, y, 0.0])


def block(x, y, width, height, color, opacity=0.54, radius=0.12):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius, stroke_color=color,
        stroke_width=2.5, fill_color=color, fill_opacity=opacity,
    ).move_to(point(x, y))


def phosphate(starred=False):
    shape = block(0, 0, 0.74, 0.56, YELLOW, 1, 0.23)
    mark = T("P*" if starred else "P", 28, SLATE, weight=BOLD).move_to(shape)
    return VGroup(shape, mark)


def ink_label(text, x, y, size=30, color=TEXT):
    return T(text, size, color, weight=BOLD).move_to(point(x, y))


def schematic():
    return scope_tag("Schematic", size=24, color=PALE)


class S02Hook(SpokenScene):
    def construct(self):
        kinase = block(-3.75, 1.52, 3.75, 1.3, BLUE, 0.74)
        kinase_label = ink_label("Your kinase", -3.75, 1.52, 32, SLATE)
        others = VGroup(*[
            block(-3.75, y, 3.75, 0.66, GREY, 0.65)
            for y in (0.18, -0.75, -1.68)
        ])
        others_label = ink_label("Other kinases", -3.75, -2.55, 31)
        proteins = VGroup(*[
            block(3.55, y, 3.75, 0.93, GREY, 0.65) for y in (1.38, 0.0, -1.38)
        ])
        proteins_label = ink_label("Proteins", 3.55, -2.55, 31)
        tags = [phosphate().move_to(point(-1.54, y)) for y in (1.52, 0.18, -1.68)]
        question = question_card("Which proteins does one kinase tag?", y=2.94, size=37, color=YELLOW)
        edited = ink_label("Analog-sensitive\nkinase", -3.75, 1.52, 28, SLATE)
        outline = SurroundingRectangle(kinase, buff=0.12, color=BLUE, stroke_width=4, corner_radius=0.18)
        self.add(schematic(), kinase, others, proteins)
        self.at("hundreds of kinases", lead=1.35)
        self.play(FadeIn(kinase_label), FadeIn(others_label), run_time=0.65)
        self.at("enzymes that add", lead=0.42)
        self.play(FadeIn(proteins_label), run_time=0.42)
        self.at("phosphate tags", lead=0.50)
        self.play(LaggedStart(*[FadeIn(tag) for tag in tags], lag_ratio=0.33), run_time=0.69)
        self.play(LaggedStart(*[
            tag.animate.move_to(point(4.77, protein.get_y()))
            for tag, protein in zip(tags, proteins)
        ], lag_ratio=0.37), run_time=2.18)
        self.at("Which proteins")
        prompts = VGroup(*[ink_label("?", 3.55, p.get_y(), 37, YELLOW) for p in proteins])
        self.play(others.animate.set_opacity(0.27), FadeOut(others_label), run_time=0.81)
        self.play(FadeIn(prompts), FadeIn(question), run_time=1.05)
        self.at("An edited")
        self.play(Create(outline), swap(kinase_label, edited), run_time=1.12)
        self.at("helps find candidates")
        self.play(kinase.animate.set_fill(BLUE, 0.98), run_time=0.94)
        self.finish()


class S01bTitle(TitleCard):
    LESSON = "Analog-Sensitive Kinase"
    TITLE = "Analog-Sensitive Kinase: Which Proteins One Kinase Tags"

    def construct(self):
        brand = T(SITE_NAME, size=22, color=TEAL, weight=BOLD).set_opacity(0.9)
        lesson = T(self.LESSON.upper(), size=22, color=GREY)
        title = fit(T(self.TITLE, size=54, font=TITLE_FONT), max_w=11.5)
        rule = Line(LEFT * 1.2, RIGHT * 1.2, color=GOLD, stroke_width=4)
        self.add(VGroup(brand, lesson, title, rule).arrange(DOWN, buff=0.32))
        self.finish()


def comparison_panels():
    panels = TwoPanel(
        "Normal kinase", "Analog-sensitive kinase", colors=(PALE, BLUE),
        width=12.35, gap=0.46, top=2.75, bottom=-2.80, size=32,
    )
    panels.left_head.set_color(TEXT)
    panels.right_head.set_color(TEXT)
    return panels


def kinase_body(x, color):
    corners = (
        (-2.35, -1.33), (2.35, -1.33), (2.35, 1.38),
        (1.12, 1.38), (1.12, -0.06), (-1.12, -0.06),
        (-1.12, 1.38), (-2.35, 1.38),
    )
    return Polygon(*[point(x + dx, y) for dx, y in corners], color=color,
                   stroke_width=3.5, fill_color=color, fill_opacity=0.65)


def pocket_piece(x, small=False):
    if small:
        return block(x + 1.00, 0.12, 0.22, 0.34, ORANGE, 0.93, 0.05)
    return block(x + 0.74, 0.285, 0.75, 0.67, ORANGE, 0.93, 0.08)


def opening(x):
    space = RoundedRectangle(
        width=0.61, height=0.72, corner_radius=0.07,
        stroke_color=ORANGE, stroke_width=2.5,
    ).move_to(point(x + 0.57, 0.45))
    return DashedVMobject(space, num_dashes=14)


def atp_tile(x, bulky=False):
    base = boxed_label("ATP", SLATE, size=29, box=(1.16, 0.62), pad=0.10)
    base.box.set_stroke(TEAL).set_fill(TEAL, 0.95)
    base.move_to(point(x - 0.36, 0.45))
    bulk = block(x + 0.54, 0.45, 0.55, 0.56, PURPLE, 0.96, 0.08)
    tile = VGroup(base, bulk) if bulky else VGroup(base)
    tag = phosphate(bulky).move_to(point(x - 0.35, 1.12))
    return tile, tag


def target_protein(x):
    shape = block(x, -2.10, 4.55, 0.84, GREY, 0.76)
    name = ink_label("Target protein", x - 0.54, -2.10, 29, SLATE)
    return VGroup(shape, name)


def chamber_label():
    return ink_label("Broken-open cells", 0, 3.29, 32)


class S03PocketEdit(SpokenScene):
    def construct(self):
        panels = comparison_panels()
        normal = kinase_body(LEFT_KINASE, GREY)
        edited = kinase_body(RIGHT_KINASE, BLUE)
        normal_piece = pocket_piece(LEFT_KINASE)
        big = pocket_piece(RIGHT_KINASE)
        small = pocket_piece(RIGHT_KINASE, small=True)
        hole = opening(RIGHT_KINASE)
        pocket_label = ink_label("ATP pocket", LEFT_KINASE, -0.83, 28, SLATE)
        piece_label = T("Bulky piece", 28, SLATE, weight=BOLD).next_to(normal_piece, DOWN, buff=0.48)
        piece_leader = Line(normal_piece.get_bottom() + DOWN * 0.06,
                            piece_label.get_top() + UP * 0.10, color=ORANGE, stroke_width=2.5)
        small_label = T("Small piece", 28, SLATE, weight=BOLD).next_to(small, DOWN, buff=0.48)
        small_leader = Line(small.get_bottom() + DOWN * 0.06,
                            small_label.get_top() + UP * 0.10, color=ORANGE, stroke_width=2.5)
        hole_label = ink_label("Hole", RIGHT_KINASE + 0.55, 1.05, 28)
        tile, tag = atp_tile(LEFT_KINASE)
        incoming = VGroup(tile, tag).shift(UP * 0.52)
        self.add(schematic(), panels.left_frame, normal)
        self.at("has a pocket", lead=0.65)
        self.play(FadeIn(pocket_label, shift=UP * 0.17), run_time=0.72)
        self.at("the molecule", lead=0.53)
        self.play(FadeIn(tile), run_time=0.70)
        self.at("the phosphate tag", lead=0.40)
        self.play(FadeIn(tag), run_time=0.66)
        self.at("In the normal kinase", lead=0.41)
        self.play(FadeIn(panels.left_head), FadeOut(pocket_label), run_time=0.70)
        self.at("a bulky piece", lead=0.35)
        self.play(FadeIn(normal_piece, shift=LEFT * 0.25), run_time=0.88)
        self.play(Create(piece_leader), FadeIn(piece_label), run_time=0.55)
        self.at("Ordinary ATP still fits", lead=0.45)
        self.play(incoming.animate.shift(DOWN * 0.52), run_time=1.46)
        self.at("Now edit", lead=0.43)
        self.play(FadeIn(panels.right_frame), FadeIn(edited), run_time=0.94)
        self.play(FadeIn(big), FadeIn(panels.right_head), run_time=0.70)
        self.at("Swap the bulky piece", lead=0.36)
        self.play(Transform(big, small), edited.animate.set_fill(BLUE, 0.91), run_time=1.54)
        self.play(Create(small_leader), FadeIn(small_label), run_time=0.48)
        self.at("and a hole opens", lead=0.27)
        self.play(Create(hole), FadeIn(hole_label), run_time=1.05)
        self.finish()


class S04SelectiveFit(SpokenScene):
    def construct(self):
        panels = comparison_panels()
        normal = kinase_body(LEFT_KINASE, GREY)
        edited = kinase_body(RIGHT_KINASE, BLUE).set_fill(BLUE, 0.91)
        ordinary = VGroup(*atp_tile(LEFT_KINASE))
        targets = VGroup(target_protein(LEFT_KINASE), target_protein(RIGHT_KINASE))
        left = VGroup(*atp_tile(LEFT_KINASE, bulky=True)).shift(UP * 0.63)
        right = VGroup(*atp_tile(RIGHT_KINASE, bulky=True)).shift(UP * 0.51)
        hole = opening(RIGHT_KINASE)
        hole_label = ink_label("Hole", RIGHT_KINASE + 0.57, 0.99, 28)
        poor = ink_label("Poor fit", LEFT_KINASE, -0.77, 31, SLATE)
        fits = ink_label("Fits", RIGHT_KINASE, -0.77, 31, SLATE)
        key = caption("P*  Radioactive phosphate", size=29, color=YELLOW, y=-3.29)
        self.add(schematic(), panels, normal, edited, pocket_piece(LEFT_KINASE),
                 pocket_piece(RIGHT_KINASE, small=True), ordinary, hole, hole_label)
        self.at("Mix the edited kinase")
        self.play(FadeIn(chamber_label()), run_time=0.90)
        self.play(FadeIn(targets, shift=UP * 0.22), run_time=1.34)
        self.at("Add a bulky form", lead=0.43)
        self.play(FadeOut(ordinary), run_time=0.46)
        self.play(FadeOut(hole_label), FadeIn(left), run_time=0.84)
        self.play(FadeIn(right), run_time=0.80)
        self.at("a radioactive phosphate", lead=0.32)
        self.play(FadeIn(key, shift=UP * 0.13), run_time=0.77)
        self.at("marked here with a star")
        self.play(
            left[1].animate.scale(1.14), right[1].animate.scale(1.14),
            rate_func=there_and_back, run_time=1.60,
        )
        self.at("The bulky form fits normal kinases", lead=0.27)
        self.play(left.animate.shift(DOWN * 0.09 + LEFT * 0.12),
                  run_time=1.27)
        self.play(FadeIn(poor), run_time=0.57)
        self.at("they usually keep using", lead=0.27)
        self.play(FadeOut(left, shift=UP * 0.27), FadeOut(poor), run_time=0.88)
        self.play(FadeIn(ordinary, shift=DOWN * 0.35), run_time=1.26)
        self.at("In your edited kinase")
        self.play(FadeOut(key), run_time=0.55)
        self.play(right.animate.shift(DOWN * 0.51), FadeOut(hole), run_time=2.03)
        self.at("fits right into the hole", lead=0.19)
        self.play(FadeIn(fits), run_time=0.83)
        self.finish()


def transfer_world():
    left_tile, plain = atp_tile(LEFT_KINASE)
    right_tile, starred = atp_tile(RIGHT_KINASE, bulky=True)
    edited_target = target_protein(RIGHT_KINASE)
    base = VGroup(
        comparison_panels(), chamber_label(), kinase_body(LEFT_KINASE, GREY),
        kinase_body(RIGHT_KINASE, BLUE).set_fill(BLUE, 0.91), pocket_piece(LEFT_KINASE),
        pocket_piece(RIGHT_KINASE, small=True), target_protein(LEFT_KINASE),
        edited_target, schematic(),
    )
    return base, left_tile, plain, right_tile, starred, edited_target


class S05Transfer(SpokenScene):
    def construct(self):
        base, left_tile, plain, right_tile, starred, edited_target = transfer_world()
        fits = ink_label("Fits", RIGHT_KINASE, -0.77, 31, SLATE)
        end = point(RIGHT_KINASE + 1.64, -2.10)
        self.add(base, left_tile, plain, right_tile, starred, fits)
        self.at("Only the starred phosphate")
        self.play(FadeOut(fits), run_time=0.50)
        self.at("moves onto the target", lead=0.30)
        route = CubicBezier(starred.get_center(), point(5.75, 1.25), point(5.71, -1.51), end)
        self.play(MoveAlongPath(starred, route), run_time=2.15)
        self.at("The bulky part")
        self.play(right_tile[0].label.animate.set_opacity(0), run_time=0.40)
        self.play(right_tile.animate.shift(UP * 0.85), run_time=1.62)
        self.at("Normal kinases keep adding")
        left_end = point(LEFT_KINASE + 1.64, -2.10)
        route = CubicBezier(plain.get_center(), point(-1.8, 1.20), point(-0.4, -1.34), left_end)
        self.play(MoveAlongPath(plain, route), run_time=2.66)
        self.play(left_tile[0].label.animate.set_opacity(0), run_time=0.32)
        self.play(left_tile.animate.shift(UP * 0.77), run_time=0.77)
        self.at("So the star marks")
        halo = Circle(radius=0.43, color=YELLOW, stroke_width=3.4).move_to(end)
        self.play(Create(halo), edited_target[0].animate.set_fill(YELLOW, 0.71), run_time=1.50)
        self.finish()


def gel(x):
    return block(x, -0.17, 2.60, 4.86, PALE, 1, 0.11)


def band(x, y, width=1.43):
    return block(x, y, width, 0.19, BAND_INK, 1, 0.06).set_stroke(width=0).set_z_index(2)


def lane_band(x, row):
    return band(x, ROWS[row])


def lane_heading(text, x):
    return ink_label(text, x, 2.71, 31)


def band_label(band_shape):
    label = boxed_label("Band", SLATE, size=30, pad=0.18)
    label.box.set_fill(PALE, 1).set_stroke(PALE)
    return label.next_to(band_shape, RIGHT, buff=0.91)


def paired_gels():
    return VGroup(
        gel(CONTROL_LANE), gel(EDITED_LANE),
        lane_heading("Normal kinase (control)", CONTROL_LANE),
        lane_heading("Edited kinase", EDITED_LANE),
    )


def comparison_guide(y, color=PALE):
    return DashedLine(point(CONTROL_LANE + 1.44, y), point(EDITED_LANE - 1.44, y),
                      color=color, stroke_width=2, dash_length=0.14)


def strip_outline(strip):
    return SurroundingRectangle(strip, buff=0.13, color=PALE, stroke_width=6, corner_radius=0.16)


def predict_picture():
    lanes = paired_gels()
    edited = VGroup(*[lane_band(EDITED_LANE, row) for row in range(3)])
    numbers = VGroup(*[
        ink_label(str(i), EDITED_LANE + 1.63, y, 31) for i, y in enumerate(ROWS, 1)
    ])
    control = lane_band(CONTROL_LANE, 1)
    question = question_card("Which bands remain candidates?", size=38, y=3.36, color=YELLOW)
    return lanes, edited, numbers, control, question


class S06SizeBands(SpokenScene):
    def construct(self):
        strip = gel(GEL_SOLO)
        arrow = Arrow(point(-2.18, 1.45), point(-2.18, -1.64), buff=0,
                      color=PALE, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        large = ink_label("Larger", -3.32, 1.45)
        small = ink_label("Smaller", -3.32, -1.64)
        top_band = lane_band(GEL_SOLO, 0).shift(UP * 0.39)
        lower_band = lane_band(GEL_SOLO, 2).shift(UP * 1.61)
        plain = VGroup(band(GEL_SOLO, 0.90, 1.20), band(GEL_SOLO, 0.49, 1.07))
        top_tag = phosphate(True).move_to(point(GEL_SOLO + 0.90, top_band.get_y()))
        lower_tag = phosphate(True).move_to(point(GEL_SOLO + 0.90, lower_band.get_y()))
        heading = lane_heading("Labeled bands", GEL_SOLO)
        top_tag.set_z_index(3)
        lower_tag.set_z_index(3)
        self.add(strip, schematic(), top_band, top_tag)
        self.at("sort the proteins by size")
        self.play(FadeIn(plain, shift=DOWN * 0.15), run_time=0.79)
        self.play(FadeIn(lower_band, shift=DOWN * 0.15), FadeIn(lower_tag, shift=DOWN * 0.15),
                  run_time=1.12)
        self.at("Larger ones stay")
        self.play(Create(arrow), FadeIn(large), top_band.animate.shift(DOWN * 0.39),
                  top_tag.animate.shift(DOWN * 0.39), run_time=1.45)
        self.at("and smaller ones move")
        self.play(FadeIn(small), lower_band.animate.shift(DOWN * 1.61),
                  lower_tag.animate.shift(DOWN * 1.61),
                  plain[0].animate.shift(DOWN * 1.00),
                  plain[1].animate.shift(DOWN * 1.36), run_time=2.40)
        self.at("detect only the radioactive label", lead=0.42)
        self.play(FadeOut(plain), FadeIn(heading), run_time=1.42)
        self.play(FadeOut(top_tag), FadeOut(lower_tag), run_time=0.66)
        self.at("Each labeled band")
        self.play(FadeIn(band_label(lower_band), shift=LEFT * 0.16), run_time=0.75)
        self.finish()


class S07Control(SpokenScene):
    def construct(self):
        strip = gel(GEL_SOLO)
        edited_bands = VGroup(lane_band(GEL_SOLO, 0), lane_band(GEL_SOLO, 2))
        gel_picture = VGroup(strip, edited_bands)
        heading = lane_heading("Labeled bands", GEL_SOLO)
        old_label = band_label(edited_bands[1])
        control = gel(CONTROL_LANE)
        control_outline = strip_outline(control)
        edited_title = lane_heading("Edited kinase", EDITED_LANE)
        control_title = lane_heading("Normal kinase (control)", CONTROL_LANE)
        contents = boxed_label("Same cell mixture + bulky ATP", TEXT, size=29, pad=0.16, fill_opacity=0.08)
        contents.move_to(point(0, -3.32))
        self.add(schematic(), gel_picture, heading, old_label)
        self.at("Now you need a control")
        self.play(FadeOut(old_label), FadeOut(heading), run_time=0.38)
        self.play(gel_picture.animate.shift(RIGHT * (EDITED_LANE - GEL_SOLO)), run_time=1.28)
        self.play(FadeIn(edited_title), run_time=0.58)
        self.at("Use the same cell mixture", lead=0.38)
        self.play(FadeIn(contents), run_time=1.22)
        self.play(FadeIn(control, shift=UP * 0.33), run_time=1.30)
        self.at("This time put in the normal kinase")
        self.play(FadeIn(control_title), run_time=1.04)
        self.play(FadeOut(contents), run_time=0.68)
        self.at("Check that control first")
        guide = comparison_guide(ROWS[0])
        self.play(Create(control_outline), Create(guide), run_time=1.82, rate_func=linear)
        self.at("In a clean run")
        self.play(guide.animate.shift(UP * (ROWS[2] - ROWS[0])),
                  control_outline.animate.set_stroke(width=3), run_time=1.52)
        self.at("Skip any height")
        self.play(guide.animate.shift(UP * (ROWS[0] - ROWS[2])),
                  FadeOut(control_outline), run_time=1.76)
        self.play(FadeOut(guide), run_time=0.62)
        self.at("bands that appear only", lead=0.32)
        brace = BraceBetweenPoints(point(3.90, ROWS[2] - 0.22), point(3.90, ROWS[0] + 0.22),
                                   direction=RIGHT, color=GREEN)
        candidates = T("Candidates", 28, GREEN, weight=BOLD).next_to(brace, RIGHT, buff=0.19)
        edited_outline = strip_outline(strip)
        self.play(Create(edited_outline), run_time=0.55)
        self.play(FadeOut(edited_outline), run_time=0.35)
        self.play(Create(brace), run_time=0.72)
        self.play(FadeIn(candidates), run_time=0.72)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        lanes, edited, numbers, control, question = predict_picture()
        self.add(schematic(), lanes)
        self.at("three bands", lead=0.20)
        self.play(FadeIn(edited), run_time=0.40)
        self.at("one two and three", lead=0.33)
        self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.10) for m in numbers], lag_ratio=0.39),
                  run_time=1.38)
        self.at("The control also has")
        control_outline = strip_outline(lanes[0])
        self.play(GrowFromCenter(control), Create(control_outline), run_time=1.35)
        self.at("at the same height")
        guide = comparison_guide(ROWS[1])
        self.play(Create(guide), FadeOut(control_outline), run_time=1.60)
        self.at("Which bands remain", lead=0.40)
        self.play(FadeIn(question, shift=DOWN * 0.20), FadeOut(guide), run_time=1.08)
        self.finish()


class S09Hold(Scene):
    def construct(self):
        self.camera.background_color = SLATE
        self.add(schematic(), *predict_picture())
        self.wait(4.5)


class S10Resolve(SpokenScene):
    def construct(self):
        lanes, edited, numbers, control, question = predict_picture()
        self.add(schematic(), lanes, edited, numbers, control, question)
        guide = comparison_guide(ROWS[1], RED)
        discard = boxed_label("Discard", SLATE, size=32, pad=0.18)
        discard.box.set_fill(RED, 1).set_stroke(RED)
        discard.move_to(point(0, 0.57))
        candidates = ink_label("Candidates", 5.59, -0.15, 29, GREEN)
        cross = ink_label("×", 0, -0.71, 39, RED)
        checks = VGroup(*[
            ink_label("✓", EDITED_LANE + 2.24, ROWS[row], 38, GREEN) for row in (0, 2)
        ])
        leaders = VGroup(*[
            Line(check.get_right() + RIGHT * 0.12,
                 end, color=GREEN, stroke_width=2.5)
            for check, end in zip(checks, (candidates.get_top() + UP * 0.12,
                                          candidates.get_bottom() + DOWN * 0.12))
        ])
        clean_rows = VGroup(*[comparison_guide(ROWS[row]) for row in (0, 2)])
        control_outline = strip_outline(lanes[0])
        self.at("If you kept band 2")
        self.play(FadeOut(question), run_time=0.65)
        self.at("drop it")
        self.play(FadeIn(discard), GrowFromCenter(cross), run_time=1.25)
        self.at("That height has a band")
        self.play(Create(guide), run_time=1.70, rate_func=linear)
        self.at("you cannot tell which kinase")
        self.play(cross.animate.scale(1.18), rate_func=there_and_back, run_time=1.52)
        self.at("If you chose 1 and 3")
        self.play(FadeOut(discard), FadeOut(cross), FadeOut(guide), FadeOut(numbers[1]),
                  run_time=0.57)
        self.at("you're right", lead=0.18)
        self.play(LaggedStart(*[GrowFromCenter(tick) for tick in checks], lag_ratio=0.35),
                  run_time=0.84)
        self.at("They appear only")
        self.play(Create(clean_rows), Create(control_outline), run_time=1.45)
        self.at("remain candidates", lead=0.46)
        self.play(FadeOut(clean_rows), FadeOut(control_outline), Create(leaders),
                  FadeIn(candidates), run_time=1.05)
        self.finish()


class S11Limit(SpokenScene):
    def construct(self):
        tube = VMobject(stroke_color=PALE, stroke_width=4, fill_color=GREY, fill_opacity=0.34)
        tube.set_points_as_corners([
            point(-5.16, 2.15), point(-5.16, -1.05), point(-4.49, -1.83),
            point(-2.82, -1.83), point(-2.15, -1.05), point(-2.15, 2.15),
        ])
        fragments = VGroup(*[
            block(x, y, w, 0.33, GREY, 0.88).rotate(angle)
            for x, y, w, angle in (
                (-4.36, 0.32, 0.79, 0.32), (-3.17, 0.90, 1.0, -0.36),
                (-3.55, -0.58, 0.84, 0.21), (-4.30, -1.06, 0.51, -0.30),
                (-2.80, -0.20, 0.54, 0.38),
            )
        ])
        broken = ink_label("Broken-open cells", -3.66, -2.36, 31)
        cell = Ellipse(width=4.30, height=4.36, color=PALE, stroke_width=4,
                       fill_color=GREY, fill_opacity=0.48).move_to(point(3.84, 0.08))
        cell.set_z_index(-1)
        living = ink_label("Living cell", 3.84, 1.65, 31)
        protein = boxed_label("Candidate", SLATE, size=30, box=(2.20, 0.76), pad=0.12)
        protein.box.set_stroke(PALE).set_fill(PALE, 0.96)
        protein.move_to(point(3.84, -0.03))
        route = Arrow(point(-1.76, 0.02), point(1.43, 0.02), buff=0,
                      color=GREEN, stroke_width=5, max_tip_length_to_length_ratio=0.14)
        confirm = place_label(T("Confirm", 31, GREEN), route, dirs=(UP,), buff=0.20)
        self.add(schematic(), tube)
        self.at("this tagging happened", lead=0.36)
        self.play(LaggedStart(*[FadeIn(fragment, shift=DOWN * 0.24) for fragment in fragments],
                              lag_ratio=0.26), run_time=1.10)
        self.at("broken open cells", lead=0.16)
        self.play(FadeIn(broken), run_time=0.36)
        self.at("Each candidate", lead=0.20)
        self.play(FadeIn(protein), run_time=0.43)
        self.at("be confirmed", lead=0.26)
        self.play(GrowArrow(route), FadeIn(confirm), run_time=0.72)
        self.at("living cells", lead=0.18)
        self.play(FadeIn(cell), FadeIn(living), run_time=0.38)
        self.finish()


class S12End(EndCard):
    LINE = "Enlarge one kinase's pocket to mark its candidate proteins."
