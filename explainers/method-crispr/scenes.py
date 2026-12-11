"""CRISPR-Cas9 gene knockout, illustrated with schematic DNA and blot examples.

Purple: chosen DNA and unchanged three-letter groups. Blue: guide RNA.
Cyan: the matching part of the guide. Gold: Cas9. Orange: the adjacent marker.
Red: shifted reading frame. Green: assay comparisons. Gray: uncertainty.
"""
import os

from bp_parts import *  # noqa: F401,F403

PURPLE = "#B58CD9"
ORANGE = "#F29E4C"
GUIDE = "#367FAD"
SLATE = "#2B3240"
ROW = "#363F50"
BAND = "#232933"
ORIGINAL = "ATGGACTTACCG"


def point(x, y):
    return np.array([x, y, 0.0])


def plate(x, y, w, h, fill=SLATE, border=None, opacity=1):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.12, fill_color=fill,
        fill_opacity=opacity, stroke_color=border or fill,
        stroke_width=2 if border else 0,
    ).move_to(point(x, y))


def rule(x1, y1, x2, y2, color=GREY, width=3):
    return Line(point(x1, y1), point(x2, y2), color=color, stroke_width=width)


def strands(x, y, width, gap=0.20):
    """Two DNA strands in a single purple strip."""
    return VGroup(
        plate(x, y, width, 0.63, PURPLE, opacity=0.23),
        rule(x - width / 2, y + gap, x + width / 2, y + gap, PURPLE, 5),
        rule(x - width / 2, y - gap, x + width / 2, y - gap, PURPLE, 5),
    )


def unknown(text, x, y):
    return boxed_label(text, GREY, size=28, pad=0.15).move_to(point(x, y))


class S01Question(TitleCard, SpokenScene):
    TITLE = "CRISPR-Cas9 Gene Knockout"
    LESSON = "Forward and Reverse Genetics: Screens, RNAi and CRISPR"

    def construct(self):
        title = T(self.TITLE, 52, font=TITLE_FONT).move_to(point(0, 2.95))
        title_rule = rule(-1.15, 2.44, 1.15, 2.44, GOLD, 4)
        bed = plate(0, -0.45, 12.55, 4.62)
        dna = strands(-2.12, -0.76, 6.85)
        gene = T("chosen gene", 34, PURPLE).move_to(point(-2.12, -1.58))
        enzyme = plate(-2.12, 0.96, 2.25, 0.95, GOLD, GOLD, 0.25)
        enzyme_name = T("Cas9", 36, GOLD, weight=BOLD).move_to(enzyme)
        cas9 = VGroup(enzyme, enzyme_name)
        check = unknown("still works?", 4.1, -0.76)
        link = DashedLine(point(1.44, -0.76), check.get_left() + LEFT * 0.18,
                          color=GREY, stroke_width=3)
        tip = Triangle(color=GREY, fill_opacity=1, stroke_width=0).scale(0.085)
        tip.rotate(-PI / 2).move_to(link.get_end())
        cut = rule(-2.12, -1.17, -2.12, -0.35, GOLD, 6)
        self.at("How does")
        self.add(bed, dna, gene, cas9)
        self.play(FadeIn(title), Create(title_rule), run_time=0.85)
        self.at("test what it does")
        self.play(Create(link), FadeIn(tip), FadeIn(check), run_time=1.0)
        self.at("Cas9 is a")
        self.play(FadeOut(title), FadeOut(title_rule), run_time=0.45)
        self.play(cas9.animate.shift(DOWN * 1.02), run_time=1.35)
        self.play(Create(cut), dna[0].animate.set_fill(PURPLE, 0.53),
                  run_time=1.7, rate_func=linear)
        self.at("A cut alone")
        self.finish()


class S01bTitle(TitleCard):
    TITLE = "CRISPR-Cas9 Gene Knockout"
    LESSON = "Forward and Reverse Genetics: Screens, RNAi and CRISPR"

    def construct(self):
        brand = T(SITE_NAME, 22, TEAL, weight=BOLD).set_opacity(0.9)
        lesson = T(self.LESSON.upper(), 22, GREY)
        title = fit(T(self.TITLE, 54, font=TITLE_FONT), max_w=11.5)
        underline = Line(LEFT * 1.2, RIGHT * 1.2, color=GOLD, stroke_width=4)
        card = VGroup(brand, lesson, title, underline).arrange(DOWN, buff=0.32)
        self.play(FadeIn(card), run_time=0.2)
        self.finish()


def cut_world():
    """The targeting diagram and inset, shared by the aiming and repair scenes."""
    field = plate(-3.15, 1.38, 6.52, 3.07)
    dna = strands(-3.15, 0.99, 5.82, gap=0.16)
    marker = plate(-1.47, 0.99, 0.43, 0.61, ORANGE)
    marker_name = T("required marker", 28, ORANGE).move_to(point(-1.94, 0.28))
    leader = rule(-1.47, 0.65, -1.47, 0.5, ORANGE, 2)
    target = VGroup(marker, marker_name, leader)
    enzyme = plate(-3.7, 2.14, 4.32, 1.27, GOLD, GOLD, 0.23)
    cas = T("Cas9", 34, GOLD, weight=BOLD).move_to(point(-3.7, 2.46))
    guide = plate(-3.7, 1.94, 3.96, 0.44, GUIDE)
    guide_name = T("guide RNA", 28, TEXT).move_to(point(-4.72, 1.94))
    match = plate(-2.70, 1.94, 1.96, 0.44, BLUE)
    boundary = rule(-3.68, 1.73, -3.68, 2.15, BG, 3)
    match_name = T("short part", 28, BLUE).move_to(point(-2.6, 3.18))
    match_leader = rule(-2.56, 2.95, -2.56, 2.80, BLUE, 2)
    match_pointer = rule(-2.56, 2.73, -2.56, 2.20, BLUE, 2)
    parked = VGroup(enzyme, cas, guide, guide_name, match, boundary)
    docked = DOWN * 0.39
    pairs = VGroup(*[rule(x, 1.34, x, 1.19, BLUE, 2) for x in
                     np.linspace(-3.45, -1.92, 8)])
    inset = plate(3.33, 1.55, 5.72, 2.46)
    break_link = Arrow(point(0.23, 1.05), point(0.44, 1.05), buff=0, color=GREY, stroke_width=3)
    left_half = strands(1.99, 1.59, 2.24, gap=0.16)
    right_half = strands(4.68, 1.59, 2.24, gap=0.16)
    break_view = VGroup(inset, break_link, left_half, right_half)
    return (field, dna, target, parked, docked, pairs, match_name, match_leader, match_pointer, break_view)


class S02AimCut(SpokenScene, MovingCameraScene):
    def construct(self):
        field, dna, target, unit, down, pairs, note, leader, pointer, inset = cut_world()
        enzyme, cas, guide, guide_name, match, boundary = unit
        camera_frame = self.camera.frame
        camera_frame.save_state()
        camera_frame.scale(0.66).move_to(point(-3.15, 1.50))
        self.at("First you aim")
        self.add(field, dna[0])
        self.play(Create(dna[1]), Create(dna[2]), run_time=2.55)
        self.play(FadeIn(enzyme), FadeIn(cas), run_time=0.85)
        self.at("Cas9 carries")
        self.play(GrowFromCenter(guide), enzyme.animate.set_fill(GOLD, 0.42), run_time=1.15)
        self.play(FadeIn(guide_name), run_time=0.45)
        self.at("A short part")
        self.play(FadeIn(match), Create(boundary), enzyme.animate.set_fill(GOLD, 0.23), run_time=1.1)
        self.play(FadeIn(note), Create(leader), Create(pointer), run_time=0.7)
        self.at("matches the chosen")
        self.play(dna[0].animate.set_fill(PURPLE, 0.68), run_time=1.6)
        self.at("The guide and", lead=0.65)
        self.play(dna[0].animate.set_fill(PURPLE, 0.43), run_time=1.3)
        self.at("a required marker", lead=0.55)
        self.play(FadeIn(target), run_time=0.9)
        self.at("beside the target")
        self.play(unit.animate.shift(down), pointer.animate.shift(down),
                  leader.animate.stretch(3.6, 1, about_edge=UP), run_time=1.55)
        self.play(LaggedStart(*(Create(tick) for tick in pairs), lag_ratio=0.16),
                  run_time=0.85)
        self.at("Cas9 can cut")
        together_left = inset[2].copy().shift(RIGHT * 0.225)
        together_right = inset[3].copy().shift(LEFT * 0.225)
        self.play(Restore(camera_frame), FadeIn(inset[0]), GrowArrow(inset[1]),
                  FadeIn(together_left), FadeIn(together_right), run_time=1.2)
        self.play(Transform(together_left, inset[2]), Transform(together_right, inset[3]),
                  run_time=1.0)
        self.finish()


def triplets(sequence, x, y, step=1.03, box_width=0.92, height=0.54, shifted=False):
    """Group actual surviving letters; leave the final border open for a partial triplet."""
    cells = VGroup()
    for offset in range(0, len(sequence), 3):
        letters = sequence[offset:offset + 3]
        cx = x + (offset // 3) * step
        color = RED if shifted and offset > 0 else PURPLE
        if len(letters) == 3:
            outline = plate(cx, y, box_width, height, color, color, 0.14)
        else:
            left, right, half = cx - box_width / 2, cx + box_width / 2, height / 2
            outline = VGroup(
                rule(right, y + half, left, y + half, color, 2),
                rule(left, y + half, left, y - half, color, 2),
                rule(left, y - half, right, y - half, color, 2),
            )
        label = M(letters, 28, TEXT).move_to(point(cx, y))
        cells.add(VGroup(outline, label))
    return cells


def strike(cell, positions):
    """The deletion marks intentionally cross the deleted letter shapes."""
    marks = VGroup()
    for index in positions:
        glyph = cell[1][index]
        center = glyph.get_center()
        half = glyph.width / 2 + 0.015
        line = rule(center[0] - half, center[1], center[0] + half, center[1], TEXT, 5)
        line.layout_ok = "covered"
        marks.add(line)
    return marks


def repair_track(y, deleted, status):
    panel = plate(-0.115, y, 12.60, 1.29)
    tag = boxed_label("−" + str(len(deleted)), TEXT, 28, pad=0.14).move_to(point(-5.81, y))
    source = triplets(ORIGINAL, -4.71, y, step=0.86, box_width=0.80)
    surviving = "".join(letter for i, letter in enumerate(ORIGINAL) if i not in deleted)
    repaired = triplets(surviving, 0.03, y, step=0.94, box_width=0.87,
                        shifted=len(deleted) == 1)
    arrow = Arrow(point(-1.63, y), point(-0.52, y), color=GREY, buff=0.08, stroke_width=3)
    label = T(status, 32, TEXT, weight=BOLD).move_to(point(4.56, y))
    return panel, tag, source, repaired, arrow, label


class S03RepairFrame(SpokenScene):
    def construct(self):
        field, dna, target, unit, down, pairs, note, leader, pointer, inset = cut_world()
        dna[0].set_fill(PURPLE, 0.43)
        leader.stretch(3.6, 1, about_edge=UP)
        pointer.shift(down)
        self.add(field, dna, target, unit.shift(down), pairs, note, leader, pointer, inset)
        repair = T("cell rejoins the break", 29, TEXT).move_to(point(3.31, 0.07))
        joint = VGroup(rule(3.33, 1.15, 3.33, 0.95),
                       rule(3.11, 0.95, 3.55, 0.95),
                       rule(3.11, 0.95, 3.11, 1.07),
                       rule(3.55, 0.95, 3.55, 1.07))
        fork_top = VMobject(color=GREY, stroke_width=2).set_points_as_corners(
            [point(3.31, -0.18), point(3.31, -0.34), point(-6.61, -0.34),
             point(-6.61, -1.10), point(-6.42, -1.10)])
        fork_bottom = VMobject(color=GREY, stroke_width=2).set_points_as_corners(
            [point(-6.61, -1.10), point(-6.61, -2.57), point(-6.42, -2.57)])
        code = VGroup(*triplets(ORIGINAL[:6], 1.48, 1.59),
                      *triplets(ORIGINAL[6:], 4.18, 1.59))
        self.at("the cell rejoins")
        self.play(Create(joint), inset[0].animate.set_fill("#414052"), run_time=1.5)
        self.play(FadeIn(repair), run_time=0.75)
        self.at("codes for a protein")
        self.play(FadeOut(inset[2]), FadeOut(inset[3]), inset[0].animate.set_fill(SLATE), run_time=0.75)
        self.play(LaggedStart(*(FadeIn(cell) for cell in code), lag_ratio=0.4), run_time=2.35)
        top, minus_one, raw_one, shifted, arrow_one, frame = repair_track(
            -1.10, (5,), "frameshift")
        self.at("Minus 1")
        self.play(FadeIn(top), FadeIn(raw_one), Create(fork_top), run_time=0.7)
        self.play(FadeIn(minus_one), Create(strike(raw_one[1], (2,))[0]),
                  raw_one[1][1][2].animate.set_color(GREY), run_time=1.25)
        self.at("Losing one letter")
        self.play(GrowArrow(arrow_one), top.animate.set_fill("#47343D"), run_time=0.8)
        self.play(LaggedStart(*(FadeIn(cell, shift=LEFT * 0.16) for cell in shifted),
                              lag_ratio=0.6), run_time=2.7)
        self.at("That shift")
        self.play(FadeIn(frame), top.animate.set_fill(SLATE), run_time=1.15)
        bottom, minus_three, raw_three, aligned, arrow_three, kept = repair_track(
            -2.57, (3, 4, 5), "stays aligned")
        self.at("Minus 3")
        self.play(FadeIn(bottom), FadeIn(raw_three), Create(fork_bottom), run_time=0.6)
        self.play(FadeIn(minus_three), LaggedStart(
            *(Create(line) for line in strike(raw_three[1], (0, 1, 2))), lag_ratio=0.45),
            raw_three[1][1].animate.set_color(GREY), run_time=1.4)
        self.at("every group after them")
        self.play(GrowArrow(arrow_three), LaggedStart(
            *(FadeIn(cell) for cell in aligned), lag_ratio=0.45), run_time=0.7)
        self.play(FadeIn(kept), run_time=0.25)
        self.finish()


ALIGN_X = -3.8
ALIGN_STEP = 1.95
BASE_STEP = 0.51


def aligned_letters(sequence, y):
    """Place each original letter or deletion dash on a fixed alignment grid."""
    columns = VGroup()
    for i, letter in enumerate(sequence):
        x = ALIGN_X + (i // 3) * ALIGN_STEP + (i % 3) * BASE_STEP
        glyph = M(letter, 32, TEXT).move_to(point(x, y))
        columns.add(glyph)
    for i in range(1, 4):
        x = ALIGN_X + i * ALIGN_STEP - (ALIGN_STEP - 2 * BASE_STEP) / 2
        columns.add(rule(x, y - 0.23, x, y + 0.23, GREY, 1.5))
    return columns


def copy_row(label, missing, y):
    alignment = "".join("-" if i in missing else letter for i, letter in enumerate(ORIGINAL))
    survivors = "".join(letter for letter in alignment if letter != "-")
    shifted = len(missing) == 1
    color = RED if shifted else PURPLE
    background = plate(0, y, 11.9, 0.69, ROW)
    name = T(label, 28, TEXT).move_to(point(-5.23, y))
    bases = aligned_letters(alignment, y)
    result = triplets(survivors, ALIGN_X + BASE_STEP, y,
                      step=ALIGN_STEP, box_width=1.53, shifted=shifted)
    if not shifted:
        # Leave the missing codon's column open under the reference.
        result[1:].shift(RIGHT * ALIGN_STEP)
    tag = boxed_label(f"−{len(missing)}", TEXT, 29, pad=0.11).move_to(point(5.35, y))
    tag.box.set_fill(BAND, 1)
    source = VGroup(background, name, bases)
    dashes = VGroup(*(bases[i] for i in missing))
    return source, result, tag, dashes, color


def clone_panel(name, center, deletions):
    panel = plate(0, center, 12.6, 2.24)
    title = T(name, 33, PURPLE, weight=BOLD).move_to(point(-5.22, center + 0.78))
    rows = tuple(copy_row(f"Copy {i}", missing, center + dy)
                 for i, (missing, dy) in enumerate(zip(deletions, (0.12, -0.70)), 1))
    return VGroup(panel, title), rows


def clone_world():
    """Same grid, panels, and grouping before, during, and after the prediction."""
    a = clone_panel("Clone A", 0.91, ((3, 4, 5), (5,)))
    b = clone_panel("Clone B", -1.56, ((5,), (4,)))
    reference = VGroup(plate(0, 2.49, 12.6, 0.66),
                       T("Original", 29, TEXT, weight=BOLD).move_to(point(-5.25, 2.49)),
                       aligned_letters(ORIGINAL, 2.49))
    tag = scope_tag("Made-up DNA check", color=TEXT)
    question = question_card("Which clone has both copies frameshifted?", y=3.34,
                             color=GOLD, size=36, max_w=11.4)
    underline = rule(-4.30, 2.99, 3.30, 2.99, GOLD, 5)
    question_back = plate(-0.50, 3.33, 11.50, 0.63)
    return a, b, reference, tag, question, underline, question_back


def full_clone_panel(panel, rows):
    return VGroup(panel, *(VGroup(source, tag) for source, _, tag, _, _ in rows))


def emphasize(mob, color):
    return Circumscribe(mob, color=color, buff=0.12, stroke_width=4, fade_out=True)


def band_outline(panel, color, width=4):
    return RoundedRectangle(width=panel.width + 0.13, height=panel.height + 0.10,
                            corner_radius=0.16, color=color,
                            stroke_width=width).move_to(panel[0])


def regroup_copies(scene, *rows):
    scene.play(*(FadeOut(source[2]) for source, *_ in rows), run_time=0.25)
    scene.play(*(LaggedStart(*(FadeIn(cell) for cell in result),
                             lag_ratio=0.4) for _, result, *_ in rows),
               *(tag.label.animate.set_color(color) for _, _, tag, _, color in rows),
               run_time=1.25)


def show_copy_counts(scene, *rows):
    scene.play(*(FadeIn(row[2]) for row in rows),
               *(row[0][0].animate.set_fill("#686477") for row in rows), run_time=0.7)
    scene.play(*(row[0][0].animate.set_fill(ROW) for row in rows), run_time=0.75)


class S04ClonesPredict(SpokenScene):
    def construct(self):
        (panel_a, a), (panel_b, b), reference, tag, question, underline, question_back = clone_world()
        self.at("In cells")
        self.add(reference)
        self.at("two gene copies")
        self.play(FadeIn(panel_a), FadeIn(a[0][0]), run_time=1.1)
        self.at("each copy can repair")
        self.play(FadeIn(a[1][0]), run_time=1.15)
        self.at("We check both")
        self.play(FadeIn(panel_b), *(FadeIn(row[0]) for row in b), run_time=1.4)
        self.at("a made up")
        self.play(FadeIn(tag), reference[0].animate.set_fill("#454454"), run_time=0.8)
        self.at("Each dash marks")
        for rows in (a, b):
            self.play(*(row[0][0].animate.set_fill("#535060") for row in rows),
                      *(Indicate(row[3], color=WHITE, scale_factor=1.10) for row in rows),
                      run_time=0.85)
            self.play(*(row[0][0].animate.set_fill(ROW) for row in rows),
                      reference[0].animate.set_fill(SLATE),
                      run_time=0.65)
        self.at("minus 3 on copy")
        show_copy_counts(self, a[0])
        self.at("and minus 1")
        show_copy_counts(self, a[1])
        self.at("shows minus 1")
        show_copy_counts(self, *b)
        self.at("Which clone")
        self.add(question_back.set_fill("#192029"))
        self.play(FadeIn(question), run_time=0.75)
        self.play(Create(underline), run_time=2.62, rate_func=linear)
        self.play(question_back.animate.set_fill(SLATE), run_time=0.27, rate_func=linear)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        (panel_a, a), (panel_b, b), reference, tag, question, underline, question_back = clone_world()
        self.camera.background_color = BG
        self.add(full_clone_panel(panel_a, a), full_clone_panel(panel_b, b),
                 reference, tag, question_back, question, underline)
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S06RevealSelect(SpokenScene):
    def construct(self):
        (panel_a, a), (panel_b, b), reference, tag, q, underline, question_back = clone_world()
        b_border = band_outline(panel_b, GREEN)
        a_border = band_outline(panel_a, GREY, 2.5)
        self.add(full_clone_panel(panel_a, a), full_clone_panel(panel_b, b),
                 reference, tag, question_back, q, underline)
        self.at("The answer is")
        self.play(FadeOut(q), FadeOut(underline), FadeOut(question_back), run_time=0.25)
        self.at("clone B", lead=0)
        self.play(Create(b_border), panel_b[0].animate.set_fill("#32463D"),
                  *(row[0][0].animate.set_fill("#3D514A") for row in b), run_time=1.15)
        self.at("Both copies lost")
        self.play(*(emphasize(row[2], RED) for row in b),
                  *(row[0][0].animate.set_fill("#50404A") for row in b), run_time=1.45)
        self.at("shifting every")
        regroup_copies(self, *b)
        self.play(*(LaggedStart(*(emphasize(group, RED) for group in row[1][1:]),
                                 lag_ratio=0.45) for row in b),
                  *(row[0][0].animate.set_fill(ROW) for row in b), run_time=1.3)
        self.at("Clone A has")
        regroup_copies(self, a[1])
        self.play(emphasize(a[1][2], RED),
                  a[1][0][0].animate.set_fill("#50404A"), run_time=0.75)
        self.at("Its minus three")
        self.play(emphasize(a[0][2], PURPLE), a[1][0][0].animate.set_fill(ROW),
                  a[0][0][0].animate.set_fill("#4C405D"), run_time=0.8)
        self.at("keeps groups")
        regroup_copies(self, a[0])
        self.at("can leave partial")
        self.play(LaggedStart(*(emphasize(group, PURPLE) for group in a[0][1][1:]),
                              lag_ratio=0.6), a[0][0][0].animate.set_fill(ROW), run_time=1.25)
        self.at("passes this DNA")
        self.play(b_border.animate.set_stroke(GREEN, width=6),
                  *(row[0][0].animate.set_fill("#3D514A") for row in b), run_time=1.1)
        self.at("we keep")
        self.play(Create(a_border), panel_a[0].animate.set_fill("#3C4654"),
                  *(row[0][0].animate.set_fill("#404B5C") for row in a), run_time=1.15)
        self.finish()


BLOT_X = (-4.0, 0, 4.0)
BAND_Y = 0.40
BLOT_Y = -0.34
BLOT_HEIGHT = 4.58
BLOT_WIDTH = 12.18
BLOT_GUIDE = "#4B5058"


def blot_membrane():
    """A continuous schematic membrane with paper grain and faint vertical lanes."""
    rng = np.random.default_rng(30)
    y, x = np.mgrid[-1:1:260j, -1:1:700j]
    lane_stain = sum(np.exp(-((x - center / (BLOT_WIDTH / 2)) / 0.24) ** 8)
                     for center in BLOT_X)
    grain = rng.normal(0, 2.9, x.shape)
    background = 215 + 4 * lane_stain - 5 * x**2 + 3 * np.sin(2 * x + 4 * y) + grain
    gray = np.clip(background, 0, 255).astype(np.uint8)
    pixels = np.repeat(gray[..., None], 3, axis=2)
    image = ImageMobject(pixels).stretch_to_fit_width(BLOT_WIDTH)
    return image.stretch_to_fit_height(BLOT_HEIGHT).move_to(point(0, BLOT_Y))


def blot_band(center, seed):
    """One dark band with a feathered edge and uneven density, at the shared level."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[-1:1:74j, -1:1:300j]
    width = 0.29 + 0.045 * np.cos(11 * x + seed) + 0.04 * np.sin(19 * x)
    ridge = 0.10 * np.sin(3 * x + seed)
    ridge -= ridge.mean()
    profile = np.exp(-((y - ridge) / width) ** 2)
    ends = np.exp(-(x / 0.85) ** 8)
    density = 0.85 + 0.12 * np.cos(10 * x + seed) + rng.normal(0, 0.06, x.shape)
    pixels = np.empty((*x.shape, 4), dtype=np.uint8)
    pixels[..., :3] = 30
    pixels[..., 3] = (255 * np.clip(profile * ends * density, 0, 1)).astype(np.uint8)
    band = ImageMobject(pixels).stretch_to_fit_width(3.06)
    return band.stretch_to_fit_height(0.65).move_to(point(center, BAND_Y)).set_z_index(1)


def blot_guide(start, end):
    return DashedLine(point(start, BAND_Y), point(end, BAND_Y),
                      color=BLOT_GUIDE, stroke_width=2,
                      dash_length=0.16, dashed_ratio=0.56)


def empty_spot_bracket():
    bracket = VGroup()
    for sign in (-1, 1):
        x = 1.57 * sign
        bracket.add(rule(x, BAND_Y - 0.25, x, BAND_Y + 0.25, BAND, 4),
                    rule(x, BAND_Y - 0.25, x - 0.18 * sign, BAND_Y - 0.25, BAND, 4),
                    rule(x, BAND_Y + 0.25, x - 0.18 * sign, BAND_Y + 0.25, BAND, 4))
    return bracket


def blot_world():
    """Same blot, band heights, mask, and guide geometry on both sides of the cut."""
    membrane = blot_membrane()
    mask_left = 2.0
    mask_right = BLOT_WIDTH / 2
    mask = Rectangle(width=mask_right - mask_left, height=BLOT_HEIGHT,
                     fill_color="#373E4A", fill_opacity=1, stroke_width=0)
    mask.move_to(point((mask_left + mask_right) / 2, BLOT_Y)).set_z_index(2)
    bands = (blot_band(BLOT_X[0], 3), blot_band(BLOT_X[2], 7))
    index = VGroup(*(T(f"Lane {i}", 34, TEXT, weight=BOLD).move_to(point(x, 2.91))
                     for i, x in enumerate(BLOT_X, 1)))
    names = VGroup(*(T(text, 28, color).move_to(point(x, 2.32))
                     for text, color, x in zip(("Uncut cells", "Clone B (−1 / −1)", "Clone A (−3 / −1)"),
                                               (GREEN, PURPLE, PURPLE), BLOT_X)))
    compare = T("normal comparison", 28, GREEN).move_to(point(-4.0, -2.98))
    tag = scope_tag("Example blot", color=TEXT).shift(DOWN * 0.20).set_z_index(3)
    left_guide = blot_guide(-5.91, -5.52)
    first_guide = blot_guide(-2.48, -2.12)
    scan = blot_guide(-1.99, -1.71)
    onward = blot_guide(1.71, 2.48)
    right_guide = blot_guide(5.52, 5.91)
    absent = T("no band", 28, TEXT).move_to(point(0, -2.98))
    return (membrane, mask, bands, index, names, compare, tag,
            left_guide, first_guide, scan, onward, right_guide, absent)


class S07BlotControl(SpokenScene, MovingCameraScene):
    def construct(self):
        (membrane, mask, bands, index, names, compare, tag,
         left, first, scan, _, _, absent) = blot_world()
        view = self.camera.frame
        view.save_state()
        view.scale(1.13)
        self.at("Next test")
        self.add(membrane, bands[0], mask)
        self.play(Restore(view), run_time=2.6, rate_func=linear)
        self.at("protein blot", lead=-1.1)
        self.play(FadeIn(tag), run_time=1.25)
        self.at("On this example blot")
        self.play(FadeIn(index[0]), view.animate.scale(1.055).shift(LEFT * 0.40),
                  run_time=0.95)
        self.at("start with Lane 1")
        self.play(Create(left), run_time=1.4)
        self.at("These uncut cells")
        self.play(FadeIn(names[0]), run_time=0.7)
        self.at("normal comparison")
        self.play(FadeIn(compare), view.animate.shift(LEFT * 0.24), run_time=0.95)
        self.at("show a dark band")
        self.play(Create(first), run_time=1.45)
        self.at("scan straight across")
        self.play(Create(scan), Restore(view), run_time=2.05, rate_func=linear)
        self.play(FadeIn(index[1]), FadeIn(names[1]), run_time=0.65)
        self.at("shows no band")
        self.play(FadeIn(absent), run_time=1.0)
        self.finish()


class S08BlotMislead(SpokenScene, MovingCameraScene):
    def construct(self):
        (membrane, mask, bands, index, names, compare, tag,
         left, first, scan, onward, right, absent) = blot_world()
        present = T("still shows a band", 28, TEXT).move_to(point(4.0, -2.98))
        check = T("Gene function?", 32, TEXT).move_to(point(0, -2.98))
        view = self.camera.frame
        view.save_state()
        self.add(membrane, bands[0], index[0], index[1], names[0], names[1],
                 compare, tag, left, first, scan, absent)
        self.add(bands[1], mask)
        self.at("uncover Lane 3", lead=0.6)
        self.play(mask.animate.stretch(0.003, 0, about_edge=RIGHT), run_time=1.5)
        self.remove(mask)
        self.play(FadeIn(index[2]), run_time=0.45)
        self.at("edited Clone A")
        self.play(FadeIn(names[2]), run_time=0.85)
        self.at("changed clone A's")
        self.play(emphasize(names[2], PURPLE), view.animate.scale(1.075).shift(RIGHT * 0.58),
                  run_time=1.7)
        self.at("sample still shows")
        self.play(Create(onward), Create(right), FadeOut(absent),
                  view.animate.scale(0.95).shift(LEFT * 0.27), run_time=1.25)
        self.play(FadeIn(present), run_time=0.7)
        self.at("only shows changes")
        self.play(FadeOut(present), FadeOut(right), FadeOut(onward),
                  view.animate.scale(1.04).move_to(ORIGIN), run_time=1.35)
        self.at("empty spot")
        self.play(FadeOut(scan), run_time=0.3)
        self.play(Create(empty_spot_bracket()), Restore(view), run_time=1.45)
        self.at("You still need")
        self.play(FadeIn(check), view.animate.scale(1.08), run_time=1.75)
        self.finish()


class S09Limit(SpokenScene):
    def construct(self):
        xs = (-4.75, -2.37, 0.01, 2.39, 4.77)
        stage = plate(0, -0.15, 12.66, 4.55)
        blocks = VGroup(*[
            plate(x, 0.35, 2.23, 1.65, PURPLE if i == 0 else ROW,
                  PURPLE if i == 0 else GREY, 0.30 if i == 0 else 1)
            for i, x in enumerate(xs)
        ])
        chosen = T("chosen\ngene", 31, TEXT, weight=BOLD).move_to(blocks[0])
        questions = VGroup(*(T("?", 43, GREY).move_to(block) for block in blocks[1:]))
        bracket = VGroup(rule(-3.47, -0.72, 5.87, -0.72, GREY, 4),
                         rule(-3.47, -0.72, -3.47, -0.57, GREY, 4),
                         rule(5.87, -0.72, 5.87, -0.57, GREY, 4))
        not_tested = T("not tested", 34, TEXT).move_to(point(1.2, -1.27))
        self.at("CRISPR Cas9")
        self.add(stage, blocks)
        self.play(FadeIn(questions), run_time=1.55)
        self.at("tests the gene")
        self.play(blocks[0].animate.set_fill(PURPLE, 0.43), FadeIn(chosen), run_time=1.25)
        self.at("chose to target")
        self.play(emphasize(blocks[0], PURPLE), blocks[0].animate.set_fill(PURPLE, 0.55), run_time=1.4)
        self.at("stays completely silent")
        self.play(Create(bracket), *(block.animate.set_fill("#282E3B") for block in blocks[1:]),
                  blocks[0].animate.set_fill(PURPLE, 0.30), run_time=1.85)
        self.play(FadeIn(not_tested), run_time=0.75)
        self.finish()


class S10End(EndCard):
    LINE = "Cas9 cuts DNA. Testing checks whether gene function is lost."
