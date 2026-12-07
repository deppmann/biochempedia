"""From an informative marker on chromosome 21 to parentage in Darwin's finches."""

import base64
from io import BytesIO

from PIL import Image

from bp_parts import *
from bp_style import EndCard


# Grey: chromosome structure. Yellow: an active locus or centromere.
# Alleles 1–4: blue, teal, purple, orange. Green: match. Red: mismatch.
# In the finch plot, blue is the social father, teal the genetic father,
# and purple the mother. Gold marks the question and the study result.
PURPLE = "#B58CD9"
ORANGE = "#F29E4C"
ALLELE = (GREY, BLUE, TEAL, PURPLE, ORANGE)
BOARD = "#354357"
CELL = "#202C3D"
ACTIVE = "#4A6278"
MATERNAL = "#594869"
EDGE = "#768BA3"
BODY = "#758AA4"

PARENT_X = (-4.58, -2.00, 2.00, 4.58)
PARENT_Y = 0.86
CHILD_X = (-1.48, 0, 1.48)
QUESTION = "Which parent supplied the extra chromosome,\nand which classical division failed?"
QUESTION_STYLE = dict(y=-3.09, size=32, max_w=11.9)

FINCH_LOCI = (
    (1, 4, 2, 1, 2, 3, 4, 1),
    (3, 2, 4, 3, 1, 4, 2, 3),
    (1, 3, 2, 1, 4, 3, 4, 1),
)
MISMATCH = (1, 4)


def pt(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=32, color=TEXT):
    return T(text, size, color, weight=MEDIUM).move_to(pt(x, y))


def panel(x, y, width, height, fill=BOARD):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.18,
        fill_color=fill, fill_opacity=1, stroke_color=EDGE, stroke_width=1.8,
    ).move_to(pt(x, y))


def tile(x, y, width, height, color):
    return RoundedRectangle(
        width=width, height=height, corner_radius=min(width, height) * .22,
        fill_color=color, fill_opacity=1, stroke_width=0,
    ).move_to(pt(x, y))


def outline(target, color=YELLOW, buff=.09):
    return SurroundingRectangle(target, color=color, buff=buff,
                                corner_radius=.08, stroke_width=3.5)


def route(points, color):
    """Curve between pictures, with a straight final approach for the arrowhead."""
    path = VMobject(stroke_color=color, stroke_width=4.2)
    path.set_points_smoothly([pt(*p) for p in points[:-1]])
    approach = pt(*points[-1]) - path.get_end()
    path.add_line_to(pt(*points[-1]))
    tip = ArrowTriangleFilledTip(length=.16, color=color)
    tip.rotate(angle_of_vector(approach) - angle_of_vector(tip.tip_point - tip.base))
    tip.shift(path.get_end() - tip.tip_point)
    path.add(tip)
    return path


def finch_image(crop, x, y, width):
    # The three views are crops of one commissioned illustration.
    image = Image.open(BytesIO(base64.b64decode(FINCH_PLATE)))
    box = tuple(round(f * n) for f, n in zip(crop, (*image.size, *image.size)))
    return ImageMobject(np.array(image.crop(box))).set_width(width).move_to(pt(x, y))


def finch_strip(x, y, row, mode, scale=1):
    body = tile(x, y, .72 * scale, 2.12 * scale, BODY)
    bands = VGroup()
    if mode == "eight":
        for index, value in enumerate(FINCH_LOCI[row]):
            y_at = y + (.82 - .23 * index) * scale
            bands.add(tile(x, y_at, .58 * scale, .13 * scale, ALLELE[value]))
    else:
        for off, value in zip((.52, .0, -.52), FINCH_LOCI[row]):
            color = ALLELE[value] if mode == "color" else GREY
            bands.add(tile(x, y + off * scale, .58 * scale, .17 * scale, color))
    return body, bands


def finch_world(mode, show_labels=True):
    parents = TwoPanel("Social father", "Mother", colors=(BLUE, PURPLE),
                       top=3.25, bottom=-.50, width=12.65, size=34)
    for frame in (parents.left_frame, parents.right_frame):
        frame.set_fill(BOARD, 1).set_stroke(EDGE, 1.8)
    chick_back = panel(0, -2.16, 6.47, 2.82)
    chick_name = label("Chick", -2.23, -1.02, 32)
    plates = Group(
        finch_image((.015, .16, .493, .74), -3.92, 1.04, 4.2),
        finch_image((.529, .174, .971, .74), 2.62, 1.04, 3.94),
        finch_image((.294, .53, .672, .975), -.45, -2.40, 3.20),
    )
    bodies, bands = zip(*(finch_strip(x, y, i, mode, scale)
                          for i, (x, y, scale) in enumerate(
                              ((-1.03, 1.03, 1), (5.43, 1.03, 1), (2.17, -2.15, 1)))))
    if not show_labels:
        parents.remove(parents.left_head, parents.right_head)
    names = VGroup(chick_name) if show_labels else VGroup()
    return (Group(parents, chick_back, names, plates),
            VGroup(*bodies), VGroup(*bands), parents)


def chromosome(x, y, allele, scale=1, locus=.72, pinched=False):
    """A marker band on an independently shaped chromosome bar."""
    if pinched:
        profile = [(-.34, 1.55), (.34, 1.55), (.36, .30), (.22, 0),
                   (.36, -.30), (.34, -1.55), (-.34, -1.55), (-.36, -.30),
                   (-.22, 0), (-.36, .30)]
        body = Polygon(*[pt(x + a * scale, y + b * scale) for a, b in profile],
                       fill_color=BODY, fill_opacity=1, stroke_color=EDGE, stroke_width=1.6)
        body.round_corners(.075 * scale)
    else:
        body = tile(x, y, .72 * scale, 3.12 * scale, BODY)
    band = tile(x, y + locus * scale, .61 * scale, .24 * scale, ALLELE[allele])
    return VGroup(body, band)


def sister_pair(x, y, allele, scale=.76, locus=.43):
    dx = .40 * scale
    left = chromosome(x - dx, y, allele, scale, locus, True)
    right = chromosome(x + dx, y, allele, scale, locus, True)
    join = Line(pt(x - dx, y), pt(x + dx, y), color=YELLOW, stroke_width=5 * scale)
    return VGroup(left, right, join)


def parent_picture(large=False, paired=False, pinched=False, neutral=False):
    bottom, y, scale = (-2.87, .09, 1.56) if large else (-1.02, PARENT_Y, .76)
    back = TwoPanel("Father", "Mother", colors=(BLUE, PURPLE), top=3.22,
                    bottom=bottom, width=12.65, size=36)
    for frame in (back.left_frame, back.right_frame):
        frame.set_fill(BOARD, 1).set_stroke(EDGE, 1.8)
    builder = sister_pair if paired else chromosome
    kwargs = dict(locus=.43 if pinched or paired else .72)
    if not paired:
        kwargs["pinched"] = pinched
    bars = VGroup(*[builder(x, y, 0 if neutral else a, scale, **kwargs)
                    for a, x in enumerate(PARENT_X, 1)])
    digit_y = -2.62 if large else (-.58 if paired else -.66)
    labels = VGroup(*[label(f"{a} · {a}" if paired else str(a), x, digit_y, 33, ALLELE[a])
                      for a, x in enumerate(PARENT_X, 1)])
    return back, bars, labels


def child_picture():
    frame = panel(0, -1.93, 6.64, 1.38)
    name = label("Child A", -2.49, -1.93, 30)
    bars = VGroup(*[chromosome(x, -1.93, a, .34, .43, True)
                    for x, a in zip(CHILD_X, (1, 3, 4))])
    digits = VGroup(*[label(str(a), x + .43, -1.93, 30, ALLELE[a])
                      for x, a in zip(CHILD_X, (1, 3, 4))])
    return VGroup(frame, name), bars, digits


def transmission_routes():
    receiving = panel(0, -2.02, 6.2, 1.74, fill=CELL)
    name = label("Offspring", 0, -2.02, 30)
    arrows = VGroup(*[route([(source, -.93), (source, -1.12), (target, -1.39), (target, -1.56)],
                            ALLELE[allele])
                      for source, target, allele in ((PARENT_X[1], -1.83, 2), (PARENT_X[2], 1.83, 3))])
    inherited = VGroup(chromosome(-1.83, -2.11, 2, .28), chromosome(1.83, -2.11, 3, .28))
    return VGroup(receiving, name), arrows, inherited


def repeat_tracks():
    tracks, repeats = VGroup(), VGroup()
    for allele, (x, y) in enumerate(((-3.25, 1.17), (-3.25, -.77),
                                     (3.25, 1.17), (3.25, -.77)), 1):
        tracks.add(panel(x, y, 4.94, 1.56, fill=CELL))
        repeat = VGroup(*[tile(0, 0, .48, .83, ALLELE[allele]) for _ in range(allele + 1)])
        repeat.arrange(RIGHT, buff=.16).move_to(pt(x, y)).align_to(pt(x - 2, y), LEFT)
        repeats.add(repeat)
    tracks.set_z_index(1)
    repeats.set_z_index(2)
    return tracks, repeats


class S01Hook(SpokenScene):
    def construct(self):
        birds, rods, bands, parents = finch_world("neutral")
        self.add(birds, rods, bands)
        self.at("who is its")
        question = label("?", -1.03, 2.40, 46, YELLOW)
        self.play(FadeIn(question, shift=UP * .14), parents.left_frame.animate.set_fill(ACTIVE), run_time=1.15)
        self.at("watching a nest")
        self.play(parents.left_frame.animate.set_fill(MATERNAL).set_stroke(GOLD, 4), run_time=1.25)
        self.at("passed on its")
        self.play(parents.left_frame.animate.set_fill(BOARD).set_stroke(EDGE, 1.8), run_time=1.4)
        self.at("genotyping with dna", lead=.55)
        _, _, colors, _ = finch_world("color")
        self.play(FadeOut(question), run_time=.65)
        self.at("variable stretches")
        self.play(Transform(bands[0], colors[0]), parents.left_frame.animate.set_fill(ACTIVE), run_time=1.05)
        self.play(Transform(bands[1], colors[1]), parents.right_frame.animate.set_fill(MATERNAL), run_time=1.12)
        self.at("parent to offspring", lead=.65)
        self.play(Transform(bands[2], colors[2]), birds[1].animate.set_fill(ACTIVE),
                  parents.left_frame.animate.set_fill(BOARD),
                  parents.right_frame.animate.set_fill(BOARD), run_time=1.30)
        self.finish()


class S02Title(TitleCard):
    TITLE = "Genotyping with DNA Markers"
    LESSON = "DNA Marker Genotyping"

    def construct(self):
        birds, rods, bands, _ = finch_world("color", show_labels=False)
        birds[1].set_fill(ACTIVE)
        dim = Rectangle(width=config.frame_width, height=config.frame_height,
                        fill_color=BG, fill_opacity=.85, stroke_width=0)
        heading = T(self.TITLE, 58, TEXT, font=TITLE_FONT)
        self.add(birds, rods, bands, dim, heading)
        self.wait(self.narration_s)


class S03Mechanism(SpokenScene):
    def construct(self):
        back, rods, _ = parent_picture(large=True, neutral=True)
        self.add(back, *rods[1:])
        self.at("a locus")
        self.play(GrowFromCenter(rods[0]), back.left_frame.animate.set_fill(ACTIVE), run_time=.75)
        focus = outline(rods[0][1])
        self.play(Create(focus), run_time=.49)
        locus = label("Locus", -3.29, 1.24, 32, YELLOW)
        self.play(FadeIn(locus), run_time=.55)
        self.at("its versions")
        versions = label("Alleles", -3.29, 1.24, 28, YELLOW)
        self.play(swap(locus, versions, .70),
                  rods[0][1].animate.set_fill(BLUE),
                  back.left_frame.animate.set_fill(BOARD), run_time=.85)
        self.at("microsatellites are", lead=.90)
        tracks, repeats = repeat_tracks()
        self.play(FadeOut(versions), FadeOut(focus), run_time=.32)
        self.play(FadeOut(rods), FadeIn(tracks), run_time=.70)
        self.at("short repeated stretches", lead=.70)
        self.play(LaggedStart(*[GrowFromEdge(block, LEFT) for row in repeats for block in row],
                              lag_ratio=.16), run_time=3.17)
        microsatellites = label("Microsatellite alleles (schematic)", 0, -3.28, 34)
        self.play(FadeIn(microsatellites), run_time=.52)
        self.at("an informative dna")
        self.play(LaggedStart(*[frame.animate.set_stroke(col, 3.6)
                                for frame, col in zip(tracks, ALLELE[1:])],
                              lag_ratio=.45), run_time=2.2)
        self.at("distinguishable parental alleles")
        _, colored, digits = parent_picture(large=True)
        self.play(FadeOut(microsatellites), FadeOut(tracks), FadeOut(repeats), run_time=.62)
        self.play(LaggedStart(*[GrowFromCenter(r) for r in colored], lag_ratio=.22), run_time=1.65)
        self.at("here the father")
        self.play(LaggedStart(*[FadeIn(n, shift=UP * .12) for n in digits[:2]],
                              lag_ratio=.65), back.left_frame.animate.set_fill(ACTIVE), run_time=1.65)
        self.at("and the mother carries")
        self.play(LaggedStart(*[FadeIn(n, shift=UP * .12) for n in digits[2:]],
                              lag_ratio=.65), back.left_frame.animate.set_fill(BOARD),
                  back.right_frame.animate.set_fill(MATERNAL), run_time=1.65)
        self.at("informative markers reveal", lead=.25)
        compact, bars, numbers = parent_picture()
        self.play(Transform(back, compact), Transform(colored, bars), Transform(digits, numbers),
                  run_time=1.1)
        receiving, arrows, inherited = transmission_routes()
        self.play(FadeIn(receiving), run_time=.56)
        self.at("passed a chromosome", lead=.6)
        self.play(LaggedStart(*[Succession(Create(arrow, run_time=.9), FadeIn(bar, run_time=.5))
                                for arrow, bar in zip(arrows, inherited)], lag_ratio=.35), run_time=2.1)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        back, bars, numbers = parent_picture()
        receiving, arrows, inherited = transmission_routes()
        self.add(back, bars, numbers, receiving, arrows, inherited)
        self.at("to test one")
        self.play(FadeOut(receiving), FadeOut(arrows), FadeOut(inherited), run_time=.42)
        chr21 = label("Chromosome 21", 0, -1.69, 36)
        self.play(FadeIn(chr21), run_time=1.0)
        self.at("place it tightly", lead=.25)
        _, notched, _ = parent_picture(pinched=True)
        self.play(Transform(bars, notched), run_time=1.3)
        centromere_marks = VGroup(*[Line(pt(x - .15, PARENT_Y), pt(x + .15, PARENT_Y),
                                             color=YELLOW, stroke_width=4) for x in PARENT_X])
        self.play(Create(centromere_marks), run_time=.75)
        centroid_label = label("Centromere", 0, -2.30, 32, YELLOW)
        self.play(FadeIn(centroid_label), run_time=.55)
        self.at("paired homologs can", lead=.55)
        a = outline(bars[0][1], BLUE)
        b = outline(bars[1][1], TEAL)
        self.play(Create(a), Create(b), back.left_frame.animate.set_fill(ACTIVE), run_time=1.35)
        self.at("while sister copies", lead=.4)
        _, pairs, pair_names = parent_picture(paired=True)
        self.play(FadeOut(a), FadeOut(b), FadeOut(centromere_marks),
                  FadeOut(numbers), FadeOut(centroid_label), back.left_frame.animate.set_fill(BOARD), run_time=.55)
        self.play(LaggedStart(*[AnimationGroup(Transform(source, target[0]),
                                               TransformFromCopy(source, target[1]),
                                               GrowFromCenter(target[2]))
                                for source, target in zip(bars, pairs)], lag_ratio=.29),
                  run_time=2.35)
        self.play(FadeIn(pair_names), run_time=.55)
        self.at("predict this case")
        frame, child, child_labels = child_picture()
        self.play(FadeOut(chr21), run_time=.45)
        self.play(FadeIn(frame), run_time=.55)
        self.at("child a carries", lead=.55)
        self.play(LaggedStart(*[FadeIn(bar, shift=UP * .16) for bar in child],
                              lag_ratio=.54), run_time=1.52)
        self.play(LaggedStart(*[FadeIn(n) for n in child_labels], lag_ratio=.65), run_time=1.15)
        self.at("which parent supplied", lead=.27)
        self.play(FadeIn(question_card(QUESTION, **QUESTION_STYLE)), run_time=1.16)
        self.at("which classical division", lead=.12)
        self.play(frame[0].animate.set_fill(CELL), run_time=1.00)
        self.finish()


class S05Pause(NarratedScene):
    def construct(self):
        frame, bars, digits = child_picture()
        frame[0].set_fill(CELL)
        self.add(*parent_picture(paired=True), frame, bars, digits,
                 question_card(QUESTION, **QUESTION_STYLE))
        track = tile(0, -3.68, 11.9, .13, CELL)
        progress = tile(0, -3.68, 11.9, .13, GOLD)
        self.add(track)
        self.play(GrowFromEdge(progress, LEFT), run_time=self.narration_s, rate_func=linear)


def mother_egg(x, y, width=4.6, height=3.15, color=PURPLE):
    return Ellipse(width=width, height=height, color=color, stroke_width=3,
                   fill_color=CELL, fill_opacity=.68).move_to(pt(x, y))


def offspring_traces():
    father, mother_a, mother_b = (PARENT_X[i] for i in (0, 2, 3))
    return VGroup(
        route([(CHILD_X[0], -1.24), (-3.7, -1.14), (father, -1.09), (father, -.93)], BLUE),
        route([(CHILD_X[1], -1.24), (1.5, -1.14), (mother_a, -1.09), (mother_a, -.93)], PURPLE),
        route([(CHILD_X[2], -1.24), (2.4, -1.21), (4.32, -1.19),
               (mother_b, -1.09), (mother_b, -.93)], ORANGE),
    )


class S06Answer(SpokenScene):
    def construct(self):
        back, pairs, names = parent_picture(paired=True)
        child_frame, child, child_names = child_picture()
        question = question_card(QUESTION, **QUESTION_STYLE)
        child_frame[0].set_fill(CELL)
        self.add(back, pairs, names, child_frame, child, child_names, question)
        traces = offspring_traces()
        self.at("follow the alleles")
        self.play(FadeOut(question), run_time=.60)
        self.at("allele 1 came", lead=.95)
        self.play(Create(traces[0]), back.left_frame.animate.set_fill(ACTIVE), run_time=1.75)
        self.at("while alleles 3", lead=.22)
        self.play(LaggedStart(Create(traces[1]), Create(traces[2]), lag_ratio=.55),
                  back.left_frame.animate.set_fill(CELL), back.right_frame.animate.set_fill(MATERNAL), run_time=2.75)
        self.at("so the mother")
        self.play(back.right_frame.animate.set_stroke(PURPLE, 4), run_time=.85)
        self.play(FadeOut(VGroup(traces[0], back.left_frame, back.left_head, pairs[:2], names[:2])),
                  run_time=1.22)
        self.at("4 sit on", lead=1.08)
        self.play(FadeOut(VGroup(traces[1:], child_frame, child, child_names)),
                  names[2].animate.shift(DOWN * .12), names[3].animate.shift(DOWN * .12),
                  back.right_frame.animate.set_fill(BOARD), run_time=.73)
        distinguish = VGroup(outline(pairs[2], PURPLE), outline(pairs[3], ORANGE))
        self.play(LaggedStart(*[Create(box) for box in distinguish], lag_ratio=.55), run_time=1.7)
        self.at("different homologs", lead=.55)
        hom = label("Different homologues", -3.18, .95, 34)
        self.play(FadeIn(hom), run_time=.80)
        self.at("matching sister copies", lead=.40)
        ghost = VGroup(*[sister_pair(x, -.62, a, .71) for x, a in ((-4.08, 3), (-2.28, 4))])
        self.play(FadeOut(distinguish), FadeOut(names[2:]), run_time=.65)
        self.play(FadeIn(ghost), run_time=1.2)
        self.at("homologs normally separate", lead=.25)
        egg = mother_egg(3.24, -.76)
        egg.set_z_index(-1)
        self.play(FadeOut(back.right_frame), FadeOut(back.right_head),
                  FadeIn(egg), ghost[0].animate.shift(LEFT * .55),
                  ghost[1].animate.shift(RIGHT * .55), run_time=1.35)
        self.at("so meiosis 1 failed", lead=.08)
        main = label("Mother — meiosis I", 3.24, 2.50, 37, PURPLE)
        into_egg = VGroup(*[sister_pair(x, -.67, a, .66)
                            for x, a in ((2.49, 3), (4.02, 4))])
        self.play(Transform(pairs[2], into_egg[0]), Transform(pairs[3], into_egg[1]),
                  FadeOut(hom), FadeOut(ghost), run_time=1.6)
        self.play(FadeIn(main), run_time=.48)
        self.at("sister copies separate", lead=.1)
        alt_egg = mother_egg(-3.21, -.76, color=EDGE)
        alt_egg.set_z_index(-1)
        a3a = chromosome(-3.61, 1.36, 3, .55, .43, True)
        a3b = chromosome(-2.81, 1.36, 3, .55, .43, True)
        self.play(FadeIn(alt_egg), FadeIn(a3a), FadeIn(a3b), run_time=.65)
        self.play(a3a.animate.move_to(pt(-3.61, -.63)), a3b.animate.move_to(pt(-2.81, -.63)),
                  FadeOut(VGroup(pairs[2][1], pairs[2][2], pairs[3][1], pairs[3][2])),
                  run_time=1.25)
        self.at("that error gives", lead=.10)
        alternate = label("Meiosis II error: 3 and 3", -3.21, 2.50, 32)
        result = label("3 and 4", 3.24, -1.97, 33, TEXT)
        self.play(FadeIn(result), FadeIn(alternate), run_time=.69)
        self.wait(2.0)
        self.play(FadeOut(VGroup(a3a, a3b, alt_egg, alternate)), run_time=.33)
        self.finish()


EXCHANGE_X = (-2.92, -1.76, 1.76, 2.92)
EXCHANGE_Y = -.05


def crossover_chromatid(x, allele, locus):
    lower = chromosome(x, EXCHANGE_Y, allele, 1.5, locus, True)
    band = lower[1]
    # The shaded upper tip is the segment distal to the crossing point.
    cap = tile(x, 1.52, .96, 1.48,
               interpolate_color(ManimColor(BODY), ManimColor(ALLELE[allele]), .42))
    return lower[0], VGroup(cap, band)


def crossover_picture(locus=1.07):
    frame = panel(0, .03, 12.65, 6.68)
    frame.set_color(EDGE).set_fill(BOARD, 1)
    title = label("Mother’s chromosome 21 homologues", 0, 3.03, 36)
    rods, tips = zip(*(crossover_chromatid(x, a, locus)
                       for x, a in zip(EXCHANGE_X, (3, 3, 4, 4))))
    joins = VGroup(*[Line(pt(a, EXCHANGE_Y), pt(b, EXCHANGE_Y),
                                color=YELLOW, stroke_width=7)
                       for a, b in (EXCHANGE_X[:2], EXCHANGE_X[2:])])
    names = VGroup(*[label(str(a), x, -2.70, 33, ALLELE[a])
                     for x, a in zip(EXCHANGE_X, (3, 3, 4, 4))])
    return VGroup(frame, title, *rods, joins), VGroup(*tips), names


def one_crossover_path(left, right, lift):
    return ArcBetweenPoints(pt(left, 1.52), pt(right, 1.52), angle=lift)


class S07Controls(SpokenScene):
    def construct(self):
        back, tips, digits = crossover_picture()
        self.add(back, tips, digits)
        self.at("one limit can")
        active = VGroup(outline(tips[1], YELLOW), outline(tips[2], YELLOW))
        self.play(LaggedStart(*[Create(o) for o in active], lag_ratio=.4), run_time=1.75)
        self.at("a crossover exchanges", lead=.30)
        self.play(FadeOut(active), run_time=.38)
        second, third = EXCHANGE_X[1:3]
        self.play(MoveAlongPath(tips[1], one_crossover_path(second, third, 2.50)),
                  MoveAlongPath(tips[2], one_crossover_path(third, second, .55)), run_time=2.58)
        changes = [label(str(a), x, -2.70, 33, ALLELE[a])
                   for x, a in ((second, 4), (third, 3))]
        self.play(swap(digits[1], changes[0], .58), swap(digits[2], changes[1], .58))
        self.at("between marker and")
        interval = BraceBetweenPoints(pt(-3.77, EXCHANGE_Y + .14), pt(-3.77, 1.30),
                                      direction=LEFT, color=YELLOW)
        gap = label("Gap", 0, 0, 30, YELLOW).next_to(interval, LEFT, buff=.18)
        window = Rectangle(width=2.93, height=1.22, stroke_width=0,
                           fill_color=YELLOW, fill_opacity=.21).move_to(pt(-2.34, .73))
        self.play(GrowFromEdge(window, DOWN), GrowFromCenter(interval), run_time=.87)
        self.play(FadeIn(gap), run_time=.48)
        self.at("makes sister copies", lead=.30)
        mismatched = VGroup(*[outline(VGroup(*(tips[j][1] for j in pair)), PURPLE, .11)
                              for pair in ((0, 2), (1, 3))])
        self.play(LaggedStart(*[Create(o) for o in mismatched], lag_ratio=.4),
                  back[0].animate.set_fill(MATERNAL), run_time=1.7)
        self.at("a meiosis ii error", lead=.25)
        ambiguity = label("Meiosis I\n↕\nMeiosis II", 0, -.78, 28, YELLOW)
        self.play(FadeIn(ambiguity), run_time=1.1)
        self.at("and the reverse", lead=.28)
        self.play(FadeOut(ambiguity), FadeOut(mismatched),
                  FadeOut(VGroup(interval, gap, window)), back[0].animate.set_fill(BOARD), run_time=.80)
        self.at("markers as close", lead=.40)
        close_bands = VGroup(*[tile(x, EXCHANGE_Y + .37, .90, .29, ALLELE[a])
                              for x, a in zip(EXCHANGE_X, (3, 3, 4, 4))])
        self.play(FadeOut(VGroup(tips, digits[0], digits[3], *changes)), run_time=.48)
        reference_bands = VGroup(*[tile(x, EXCHANGE_Y + 1.07 * 1.5, .90, .29, ALLELE[a])
                                  for x, a in zip(EXCHANGE_X, (3, 3, 4, 4))])
        self.play(FadeIn(reference_bands), run_time=.45)
        self.play(Transform(reference_bands, close_bands), run_time=1.68)
        self.at("reduce that risk", lead=.15)
        reduced = label("Smaller\ngap", 0, -.77, 33, YELLOW)
        self.play(FadeIn(reduced), run_time=.59)
        self.at("human eggs also", lead=.38)
        self.play(FadeOut(reduced), FadeOut(back), FadeOut(reference_bands), run_time=.65)
        egg = mother_egg(-3.10, 0, 4.8, 5.34)
        self.play(DrawBorderThenFill(egg), run_time=1.35)
        model = label("Errors beyond the\nclassical two-step model", 2.85, 0, 35)
        self.at("patterns beyond the", lead=.55)
        self.play(FadeIn(model, shift=UP * .14), run_time=1.29)
        self.finish()


def proportion_graph():
    frame = panel(0, -.08, 12.4, 6.56)
    fraction = label("20%", 0, 1.43, 104, GOLD)
    heading = label("Extra-pair young", 0, .29, 40)
    blocks = VGroup(*[tile((i - 2) * 1.85, -1.05, 1.73, 1.06, BODY)
                      for i in range(5)])
    credit = label("Keller, Grant, Grant and Petren (2001)", 0, -2.46, 32)
    return frame, fraction, heading, blocks, credit


class S08UnlockedPaternity(SpokenScene):
    def construct(self):
        birds, rods, bands, parents = finch_world("color")
        self.add(birds, rods, bands)
        self.at("the same marker logic")
        self.play(parents.left_frame.animate.set_fill(ACTIVE),
                  parents.right_frame.animate.set_fill(MATERNAL), run_time=1.35)
        self.at("answers our opening", lead=.18)
        self.play(birds[1].animate.set_fill(ACTIVE),
                  parents.left_frame.animate.set_fill(BOARD),
                  parents.right_frame.animate.set_fill(BOARD), run_time=1.85)
        self.at("on daphne major")
        island = label("Daphne\nMajor", -4.94, -1.51, 30, GOLD)
        island_back = panel(-4.94, -2.14, 3.15, 2.62, fill=CELL)
        self.play(FadeIn(island_back), FadeIn(island, shift=UP * .13), run_time=1.03)
        self.at("the birds feeding")
        self.play(parents.left_frame.animate.set_stroke(GOLD, 4).set_fill(ACTIVE),
                  parents.right_frame.animate.set_stroke(GOLD, 4).set_fill(MATERNAL), run_time=1.55)
        self.at("were its genetic parents")
        qmark = label("?", 4.68, -2.12, 58, YELLOW)
        self.play(FadeIn(qmark), run_time=.85)
        self.at("in 2001")
        credit = label("Keller, Grant,\nGrant and Petren\n(2001)", 4.78, -2.07, 26, GOLD)
        self.play(swap(qmark, credit, 1.22),
                  parents.left_frame.animate.set_stroke(EDGE, 1.8).set_fill(BOARD),
                  parents.right_frame.animate.set_stroke(EDGE, 1.8).set_fill(BOARD), run_time=1.4)
        self.at("checked parentage at", lead=1.0)
        _, _, eight, _ = finch_world("eight")
        self.play(FadeOut(bands), run_time=.38)
        self.play(LaggedStart(*[AnimationGroup(*[GrowFromCenter(row[i]) for row in eight])
                                for i in range(8)], lag_ratio=.19), run_time=1.42)
        loci = label("8 microsatellite\nloci (schematic)", -4.94, -2.68, 28)
        self.play(FadeIn(loci), run_time=.45)
        mismatches = VGroup(*[outline(row[i], RED, .043)
                              for i in MISMATCH for row in (eight[0], eight[2])])
        self.play(LaggedStart(*[Create(m) for m in mismatches], lag_ratio=.4), run_time=1.05)
        self.at("twenty percent", lead=.35)
        frame, percent, heading, blocks, citation = proportion_graph()
        self.play(FadeOut(Group(birds, rods, eight, island_back, island, credit, loci, mismatches)), run_time=.58)
        self.play(FadeIn(frame), run_time=.42)
        self.play(FadeIn(percent), FadeIn(heading),
                  LaggedStart(*[GrowFromEdge(b, LEFT) for b in blocks], lag_ratio=.23),
                  run_time=1.75)
        self.play(blocks[0].animate.set_fill(GOLD), run_time=1.05)
        self.at("whose social father", lead=.10)
        self.play(FadeIn(citation), run_time=.57)
        self.finish()


# Illustrative observations for the schematic. Only the x coordinate changes
# for the two reassigned chicks. The line is fitted to the displayed dots.
# The relative slope ordering follows Keller et al. (2001), Table 2, BD.
CHICK_DEPTH = np.array([-.64, -.31, -.49, -.20, -.04, .18, .02, .37, .53, .66])
GENETIC_DEPTH = np.array([-.84, -.67, -.55, -.35, -.16, .08, .27, .48, .68, .83])
SOCIAL_DEPTH = GENETIC_DEPTH.copy()
REASSIGNED = (0, 9)
SOCIAL_DEPTH[list(REASSIGNED)] = (.18, -.23)
MOTHER_DEPTH = np.array([-.72, -.41, -.55, -.27, -.13, .24, .04, .42, .57, .74])


def beak_plot(parent="Father"):
    background = panel(1.51, -.12, 9.65, 6.88)
    plot = Plot(box=(-2.84, 5.97, -2.37, 2.18), xr=(-1, 1), yr=(-1, 1),
                xlabel=f"{parent} beak depth", ylabel="Chick adult beak depth",
                color=TEXT, label_size=31, stroke=2.3)
    grid = VGroup(*[Line(plot.pt(-1, y), plot.pt(1, y), color=EDGE,
                         stroke_width=1.35, stroke_opacity=.50) for y in (-.5, 0, .5)],
                  *[Line(plot.pt(x, -1), plot.pt(x, 1), color=EDGE,
                         stroke_width=1.35, stroke_opacity=.50) for x in (-.5, 0, .5)])
    tag = scope_tag("Schematic", 29, TEXT).move_to(pt(4.92, 2.74))
    return VGroup(background, grid, tag), plot


def dots_for(plot, xs):
    return VGroup(*[Dot(plot.pt(x, y), radius=.145, color=TEXT,
                        stroke_color=CELL, stroke_width=1.7) for x, y in zip(xs, CHICK_DEPTH)])


def fit_line(plot, xs, color, dashed=False):
    slope, intercept = np.polyfit(xs, CHICK_DEPTH, 1)
    line = plot.curve(lambda x: slope * x + intercept, -.9, .9, color=color, width=5.3)
    return DashedVMobject(line, num_dashes=19, dashed_ratio=.58) if dashed else line


def legend(text, y, color, dashed=False):
    sample = (DashedLine if dashed else Line)(pt(-5.58, y - .26), pt(-4.42, y - .26),
                                              color=color, stroke_width=4.4)
    tag = label(text, -5.00, y + .06, 28, color)
    return VGroup(sample, tag)


def study_badge():
    return VGroup(label("20%", -5.0, 2.63, 55, GOLD),
                  label("Extra-pair young", -5.0, 1.99, 26, GOLD))


class S09UnlockedSlopes(SpokenScene):
    def construct(self):
        back, plot = beak_plot()
        badge = study_badge()
        self.add(back, plot, badge)
        dots = dots_for(plot, SOCIAL_DEPTH)
        self.at("narrow sense heritability")
        meaning = label("Trait\nresemblance", -5.0, .60, 30)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots],
                              lag_ratio=.3), run_time=3.1)
        self.at("from parents to", lead=.58)
        self.play(FadeIn(meaning), back[0].animate.set_fill(ACTIVE), run_time=1.18)
        self.at("from how steeply", lead=.35)
        expected = fit_line(plot, SOCIAL_DEPTH, BLUE, True)
        self.play(Create(expected), back[0].animate.set_fill(BOARD), run_time=2.9)
        self.at("parent beak depth", lead=.20)
        self.play(FadeOut(meaning), plot.xlabel.animate.set_color(BLUE), run_time=.62)
        self.at("plotting chicks against")
        social = legend("Social father", .44, BLUE, True)
        self.play(FadeIn(social), run_time=.70)
        self.at("the wrong fathers", lead=.08)
        rings = VGroup(*[Circle(radius=.26, color=RED, fill_opacity=.22, stroke_width=4)
                          .move_to(dots[i]) for i in REASSIGNED])
        self.play(LaggedStart(*[DrawBorderThenFill(r) for r in rings], lag_ratio=.72),
                  back[0].animate.set_fill(MATERNAL), run_time=2.05)
        self.at("less inherited than", lead=.45)
        self.play(expected.animate.set_stroke(width=7), back[0].animate.set_fill(BOARD), run_time=.94)
        self.at("dna markers assign", lead=.35)
        guides = VGroup()
        for i in REASSIGNED:
            source, target = dots[i].get_center(), plot.pt(GENETIC_DEPTH[i], CHICK_DEPTH[i])
            guide = Line(source, target, color=TEAL, stroke_width=7, stroke_opacity=.66)
            guides.add(guide)
        self.play(FadeOut(rings), run_time=.32)
        self.play(LaggedStart(*[AnimationGroup(Create(guide),
                                               dots[i].animate.move_to(guide.get_end()).set_color(TEAL))
                                for i, guide in zip(REASSIGNED, guides)], lag_ratio=.36),
                  back[0].animate.set_fill(ACTIVE), run_time=2.60)
        self.at("father offspring line", lead=.30)
        genetic = fit_line(plot, GENETIC_DEPTH, TEAL)
        self.play(Create(genetic), FadeOut(guides), back[0].animate.set_fill(BOARD),
                  plot.xlabel.animate.set_color(TEXT), run_time=2.16)
        self.play(FadeIn(legend("Genetic father", -.35, TEAL)), run_time=.46)
        self.finish()


def food_icon(x, y):
    seeds = VGroup(*[Ellipse(width=.22, height=.46, color=GOLD, stroke_width=1.5,
                              fill_color=GOLD, fill_opacity=.82).rotate(angle).move_to(pt(x + dx, y + dy))
                    for dx, dy, angle in ((-.25, .02, -.54), (.04, .16, .22), (.29, -.04, .72))])
    return seeds


def maternal_examples():
    egg = Ellipse(width=.58, height=.82, color=TEXT, stroke_width=2,
                  fill_color=TEXT, fill_opacity=.79).rotate(-.14).move_to(pt(-5.70, -2.00))
    food = food_icon(-4.25, -2.00)
    return VGroup(egg, label("Egg size", -5.70, -2.72, 26)), VGroup(food, label("Food", -4.25, -2.72, 27))


def summary_world():
    side = TwoPanel("Chromosome 21", "Daphne Major", colors=(PURPLE, GOLD),
                    width=12.7, top=3.28, bottom=-3.31, size=36)
    for background in (side.left_frame, side.right_frame):
        background.set_fill(BOARD, 1).set_stroke(EDGE, 1.8)
    meiosis = label("Mother — meiosis I", -3.28, -2.53, 34, PURPLE)
    egg = mother_egg(-3.3, -.33, 4.28, 3.30)
    rods = VGroup(chromosome(-4.13, -.22, 3, .71, .43, True),
                  chromosome(-2.47, -.22, 4, .71, .43, True))
    numbers = VGroup(label("3", -4.64, -1.22, 33, PURPLE),
                     label("4", -1.94, -1.22, 33, ORANGE))
    plate = finch_image((0, .14, 1, .98), 3.30, .65, 4.95)
    finch_bars = VGroup()
    for row, x in enumerate((2.62, 3.30, 3.98)):
        chassis, bands = finch_strip(x, -1.39, row, "eight", scale=.62)
        finch_bars.add(VGroup(chassis, bands))
    outcomes = VGroup(label("Genetic fathers identified", 3.29, -2.33, 30),
                      label("Maternal effects", 3.29, -2.90, 29, PURPLE))
    return side, VGroup(egg, rods, numbers, meiosis), Group(plate, finch_bars, outcomes)


class S10MaternalReturn(SpokenScene):
    def construct(self):
        back, plot = beak_plot()
        badge = study_badge()
        social = fit_line(plot, SOCIAL_DEPTH, BLUE, True).set_stroke(width=7)
        genetic = fit_line(plot, GENETIC_DEPTH, TEAL)
        dots = dots_for(plot, GENETIC_DEPTH)
        for i in REASSIGNED:
            dots[i].set_color(TEAL)
        old_legend = legend("Social father", .44, BLUE, True)
        genetic_legend = legend("Genetic father", -.35, TEAL)
        self.add(back, plot, badge, dots, social, genetic, old_legend, genetic_legend)
        self.at("even with true")
        self.play(FadeOut(old_legend), FadeOut(social), FadeOut(dots), run_time=1.10)
        self.at("resembled their mothers", lead=.85)
        mother = fit_line(plot, MOTHER_DEPTH, PURPLE)
        x_label = label("Parent beak depth", plot.xlabel.get_x(), plot.xlabel.get_y(), 31)
        self.play(Create(mother), swap(plot.xlabel, x_label, .86),
                  back[0].animate.set_fill(MATERNAL), run_time=2.10)
        plot.remove(plot.xlabel)
        mother_legend = legend("Mother", .44, PURPLE)
        self.play(FadeIn(mother_legend), run_time=.65)
        self.at("as maternal effects", lead=.25)
        effects = label("Maternal effects", -5.00, -1.26, 27, PURPLE)
        effect_back = panel(-5.00, -2.10, 3.11, 2.22, fill=CELL)
        self.play(FadeIn(effect_back), FadeIn(effects), run_time=.80)
        self.at("beyond her genes")
        egg, food = maternal_examples()
        self.play(DrawBorderThenFill(egg[0]), run_time=1.04)
        self.at("like egg size", lead=.25)
        self.play(FadeIn(egg[1]), LaggedStart(*[GrowFromCenter(seed) for seed in food[0]],
                                              lag_ratio=.35), run_time=1.22)
        self.play(FadeIn(food[1]), run_time=.44)
        self.at("effects can make", lead=.23)
        self.play(mother.animate.set_stroke(width=8.2), back[0].animate.set_fill(ACTIVE), run_time=1.35)
        self.at("look more inherited")
        self.play(mother.animate.set_stroke(width=5.3), back[0].animate.set_fill(BOARD), run_time=.89)
        self.at("from chromosome 21", lead=.48)
        self.play(FadeOut(VGroup(back, plot, x_label, badge, mother, genetic,
                                 mother_legend, genetic_legend, effect_back, effects, egg, food)), run_time=.64)
        panels, human, finches = summary_world()
        self.play(FadeIn(panels.left_frame), FadeIn(panels.left_head),
                  FadeIn(human[0]), run_time=.64)
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * .21) for r in human[1]], lag_ratio=.5),
                  FadeIn(human[2]), run_time=.88)
        self.at("to wild parentage", lead=.21)
        self.play(FadeIn(panels.right_frame), FadeIn(panels.right_head),
                  FadeIn(finches[0]), run_time=.86)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * .15) for b in finches[1]], lag_ratio=.37),
                  run_time=1.23)
        self.at("which parent really", lead=.58)
        self.play(FadeIn(human[3]), FadeIn(finches[2]), run_time=1.05)
        self.finish()


class S11End(EndCard):
    LINE = "Informative markers reveal which parent passed\na chromosome, and which division failed."


# Embedded JPEG so scenes.py can be rendered without a separate asset.
FINCH_PLATE = (
    "/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAYEBQUFBAYFBQUHBgYHCQ8KCQgICRMNDgsPFhMXFxYTFRUYGyMeGBohGhUVHikfISQl"
    "JygnGB0rLismLiMmJyb/2wBDAQYHBwkICRIKChImGRUZJiYmJiYmJiYmJiYmJiYmJiYmJiYmJiYmJiYmJiYmJiYmJiYmJiYmJiYm"
    "JiYmJiYmJib/wAARCAI+A/wDASIAAhEBAxEB/8QAHAABAAIDAQEBAAAAAAAAAAAAAAEFAwQGAgcI/8QARxAAAQMCBAQEAwYFAwMD"
    "AwMFAQACAwQRBRIhMRNBUWEGInGBFDKRI0KhscHRFVJi4fAkM3IHgvFDU5IWJTRkosJEY7LS4v/EABoBAQADAQEBAAAAAAAAAAAA"
    "AAABAgMEBQb/xAAuEQEBAAICAgEEAwABAwQDAAAAAQIRAyESMUEEEyJRMmFxQhSBoVKRwfCx4fH/2gAMAwEAAhEDEQA/APiaBEXQ"
    "yEsiIAROSICIpQFCIghFKgoClQpQEREBERARSoQEUIgm6XRQglQilBCKUQERLICIiAEUKUBRZSiAiIgIgRARSoQEREBERBN+6XUI"
    "gIiFARFCCURQgFNERBKIiATdQiIAUqFKAiIgJdEQEREEqERBClQmqCUUKUEooTuglRdEQQilQiC6XRESlERAQoiApUIglFCICIiA"
    "pUIgIpRAUIiAiIgFERACm6hEEooRAREQTdFCICIiApUKUBQpRBClEQEREEIiIJREQFClEEKbKFKCEUIgIilAREQEREBQpRBCIpQQ"
    "pREAoiICIiAiIghSiICIiAihEEqVCIJUFSoQEREBERAREQEREBOSIgIihBKIiAgREBERAREQFCKUBQpUIJUIpQERQgIpUIClEQEU"
    "KUBERAUIiAiKUEInNCgIiIJRQpQEKIghFKICIoQSiIgIiICIiAiIgIilBHqiIgIiIAUqFKAiKEBERAREQERN0BERAREQEREBAiBB"
    "KIoQSihEE81CIgKVCIJRQiAiKUEIiIIUqEQFKIgIiICIiAiKEEpyREBERAREQEREBFClAREQEREBFClARQpQERQglFClAREQEREB"
    "EUIJRQpQFClEEKURAREQEREBEUICXT1RAREQECIgJqiICIiCUUIglQpUIClQpQFClEBERBCKVCALoiIJREQEREBERARFKCEUoghE"
    "RAREQEQogIiICIiAiKEEooRBKKEQSihEEoiICKFKAnJEKAiIgIiICKEQSihSgIiICIiApREEFFKhBKKEQERSg8opRAREQEREBERB"
    "ClEQQilQglFClAREQQpUIglQpRBCKUQQpRQgKURAREQEREEIilAUKUQERQgIiIClQpQEREBFCIJREQERQgIiIClEQEREEIpUICIi"
    "AiKEEoiICKVCAiIglFCIJRQiCVCIglERARFCCUREBERACIiCUUIglQpUICKUQQiIgIiICJyRAREQFClEEIiICKVCApUIglFCIJRF"
    "CCUUIglFCICIpQEREBERAKIiAiIglFCIJRFCAiIgIpKhAREQERSghEUoIRSiCFClEEKURAREQQpREBERAREQFClEBQpRAREQEREB"
    "ERARFCAiIgIiIClQpQQpREBERAREQEREBQiIJQoiAoUoghERAREQLIiICIiAiIglQpRBCIiAiIgKVClAREQQpREEKQoUoCIiAiIg"
    "BERAREQEREBSoUoIKKVBQERQglERARCiCEUqEBERAREQSiIgKFKIChSiCEUogIERAREQEREBERARFKCEUqED3REugIoUoCIiAiIg"
    "lFCICIiCVCIgIiICIiAiIgIiICIoQEREEoiICIiAoUogIoUoChSoQEREBERAREQFKhEEoiICIiCUUKUEIiICIoQSiIgIiIChSoQS"
    "oRSghERA5oiIB7IERBKKFKAoUqUHlFKICIiAiIgKFKIIUoiAiIghFKICIiCVClEEIpRBClEQERR6oCIiAiIgIiICIiAoRSgjmilE"
    "BERAREQEREBERARLIgIilBCIiAgUqEEooRAREQEREEJdCiCUREBERAREKAiIgIiICKVCAiIgIiICIiAoUoghSiICIiAiKEEooRBK"
    "IoQEREBFKhAREv01QEXoRyEgBjiTt5Ss7aGrJH+nfr2TZprotx+GVrAC6ncAdtRr+K8Po6lgBfC8A9lG4nVayL2Y5L24bv8A4leF"
    "KBFBKIJREQERO6AiKEEooUoCKEQSihCgKVCIJRQiAilEBQpRBClEQEREEqFKhARE9kBSiIChSiCEREBEUIJRQiCUREEoiICIoQSi"
    "hEAoihBKKFKAiIgIiICIiAiIgIiICIiAiIgInJEBERAREQEREBERAQoiAmilQgIiIBREQEREBFClAREQSoREEqERAREQEREBERAU"
    "KVCApREBQpUIJRQpQSoREBQpUICImqCUQL0GOdtoOpT0e3hemtc4gNBJ6BbEDKVrgZ+I/wDpbpf/AD2Vg3jSR/6HCW5R952v9vxW"
    "dznwvMK04cNqZCLhsY/qOv0WdmGwM/36gh38obb8VmLK7LaSKnZfcA6j6LEySnY608cJ7RlwP5qnnav4SMsRoaY3FIyoF9yHOP4r"
    "bFdSFo/074nbWaMvtaywBtA5ofDRk6bOmP1W1BUNDXARNseWrvzUbqdR4mkqchdT5wL6CVn6r3BDWuaW1FI0xkC7mC5HfReamrdE"
    "bxR5G21yk2v6LJBiM0rDGZG5SPmtt7jZEvH8NnveGZuTN8mZbcMMD2GKpAzt0J+W300WnO958rpS4/znn7heaeSWR5ZJJYWN5Gi9"
    "vVNnSzgohFII3iwd8kmhDu1+R91irKKkkJbI4F7flzt1Pvz91LnvhYJI5mEaA5Pld3y8j6LVkkhr4iwghzLkWdoLdOnogibB6UMD"
    "5WNex20jDYj/ADutOTAWtaJW1QMXM22WxSTzRSOi4hkB0yHW/wC/5+q9SyjhGopniN7TZ0TtnDnZT5X4V1FPLhlTG7yhsjf5mG4W"
    "q6GVtw6NwtqdPxXROp3uMdRT3DZdC2N2h7gn9V7npzExpla95GrZGb9xbkVbzqPCOXshXSyU1LJAHOEb43aCRosW/t7rTdhEDmmN"
    "s5jl+6XDyu7XUzOfKtwqlRb0+EV8A88JI5FpuD6LSLSDYgg9Cryyqa0hQpUEqQ5oiICIpQQiIgIpUWQFKhSgIiICIiAihSgIpUIC"
    "IiAgREEooRBKhEQFClQgIiIClQFKBdEUIJUIlkBFFx1CycGbh8TgycPbPkOX6oPCLIKectzCCXKPvZDb6rwQRe9xbdBCINUQSiIg"
    "Io5oglERAREQEREBERAREQERLICIiAilEEIiICIiApUKUBQpUIBREQEREBFCIClQpQEREBQiICIiCUUKUBERAREQFClQgIpRBCIi"
    "ApRQglFCICIpAJ2BugWUtY5xs0E+izNhcG5iwuPIXyj3K3KesjpYyS5pcNbRaD67rLLkk9NMcLfbxTUFQ1wdLExgOo4pt+CsIqim"
    "jvHlileeUbToFRVGISVMhaNAeQ/zVbNE7gNDWxi7jdxc65Kytt9tZqem9JWQNfnZTsJB0JFwF5NdV1LSQ51gLAcv7LODJLEM8RA+"
    "ixspJGyEsZYc7nkgx0ZaX2ns9w5POi3J8OppAJGREHnkuoc2+Uuha8/06/sobVNgJvAWj+ptgmxMMDYvLJKGt5hzDcKXRyRuvThk"
    "hG2RwB9l5dV8Q6FpA1vdYZBHLH53tBvoQbEfgp2aZojxiQ993DcZrEfTVa8sYgu6GUDnbr7rBFUPieWODnHYEOBuPdeZpxICHtcH"
    "HlyKIbMjy6ma7igO3OmgWKnnlbJZ2UgdDofRYqTPHnjcBY6tJGi8Rkmc5bDqDsUG7M4tBaHfZPGoPI91q4fKY6lrXFxbfUbnRbVS"
    "/hQ3zNI5XN/ZV0XEfM18QudjbU/+EFjiEIc900VxGN8upA5EFZ6WES0BeZAcwu5wPm9+qmGUlpZKzIbBrs+3ufyKiNt4iA4GPMWu"
    "Dfunrbv+YUoeqcVMUIjgNybnK42Dj2/vzWwKvMI52tIlBtI12gf/AH9Vio2TSTz0ZeJWAXBdrcfustLF8PUEyhssEgsWk63H6qdG"
    "2zHSR1EMs9K5tzq6A6OHUDr6L2WZIy4RF0diJNNWdCRzHcfRYTTwfENcyYwvte7RfY7Efst2Sqqqd8b4Mrmm5JFnhzbJpDC2HMzL"
    "HKWfykkn27rHVUkdTEDVRse0Gxc0EOae/wDn7rC+udG0sqIAI3bObsO7eo7ckdWSxBvBm4sbxcX1LffoiVdV4BKBxKSQSRE6XP6q"
    "oqaaemdlnidGe40XV01aWyZZGMjcRva7X+v7rO97J4nxua5rvut3a4eivMqpcY4ZSupqsEp6iMOphwJuTQLtf7fsuerKGqpNZYiG"
    "/wAw1CtMpVLjY11KjkisgUqFKAoUoghSihBKIiAiIgIiICIgQEREBERAREQEUIglQiICBEGuyAFK2aKgrKx4ZTU75NbXA0HqV0OF"
    "eD6yoHGr3fCQDYWu947Dl7/RUyzxx91aYZZeo5Wy3qTCK+qaZGQFkQ3llORo9zv7L6FQ+GIKd8YoYWse42484zOA7Dr6K9pqXBqW"
    "ZjnSmsnhHzyG7A7s0bn8PzXPn9TJ6dGP09vt87wzwnne12IVZiY75GRssX+52HsSrWow7AMPcI6bDBVzbGWukIjaeuXS/v8ARWPi"
    "TGxTh0eHuLqmRxDpyNbduiw+G/DclZIKrFZZXsLrkc3drnYLC8uVnllWs48ZdSNzCYMOiMbw9tZVyG7Y6SkDY4/qNfVbFccYqSDR"
    "Rx0rBp8RUvDneovo0dLalZPEOMxYHTNo8JgjjmkuHaA+5O5/ALh6w4xisl6yolc29gNQNeQAWWMyz/KtbZj1FxWCRjiJcdhnqBzk"
    "e5zW+jW6fVeo6WSpaWz+IGvNsxZT0+a6z4B4LkY34quppMjRdsTxlzepO3pqVdYhiWC4JR8KXD3iJ2hAjuD/APK1x7KLnq6x7Jjv"
    "uuVkh8OgEVdRUvto6T4djrfR2i1JMP8ACM2Ysra2MW0c2luD/wDu0W5WY74akmMjsJmk10DnZWj0GwWOmqfCFXM3jOq6cbZAAWj3"
    "Wkyyn7UuON/TQj8PYVUh3wWPNLh92WHKfzWhWeG8UpmiQRsqGHYwPzH6bruRg3gl8Bma98zQLueHm7fZaopfB4zsjxKVoIs0FxZl"
    "P0sVbH6nL+//AGVvBjf/AOvnMsb4nlkrHRvH3Xix/FebL6FVYPSuhcYosQroj99kjJQB6WXN1eE4eLiLETDJyjqYXNP4XXTh9Rjl"
    "7c+XBlPShRbFVR1FMM0jAY//AHGHM36j9Vrroll9MLNexQpRSCIiAoREBERBKKFKAiIgIiICIiAilQgKVF1KBdQiIHJERACJdCUE"
    "IhuiAiIgIilAREKCEUqEEqERAUqFKAiIgKERARE5ICIiAiKEEoi36LD3TMM8oc2IDytG7/2HdRbJ3UyW3UaUbC872HMlbNNKwOtF"
    "DnAPzu+92AUYhJBEAwvaGjQRM1HueaUTpJyAHNha45QbXJHsufLO1tjhIxVLZ5nkzycNvJo1stiCgjkAD8wbyvpdZz8Mx4iiZxH7"
    "GR2vsFldUQRuvnD3jUNve56+gVIu9HDKSAeRhcbbn81moxHF5yAxt/mAFz6KvbVSVEzi597nM4k6LzXVZJsxpIHtZTo3FtLVMfKD"
    "G0OI0F9gvM1eMtnAP7X0/BUMdU4gtdqTyC2JGu4dm21+Y23UyI22n1k73WjeI29R+ih1RFGBnzzv7usPwWhxuHYHc/kpIfIRe4B5"
    "BEbb2ZtQNI2s97W/VeoGOidbNxAfu2JXmleyD7oAOliQP7/gszq2V4DWzOjbsGx6fiE0naJmRzhzgzhkbCwBVfKHFuWxLm7hxurG"
    "MQvfmku97R959vzWN7I5SQWMuBqA8H30UDQcXPizNBbl3be4H+dlETiZDICAQNSddF71EhjIcOjgdQtc3bOMwBz6EjS/f1Uob1VJ"
    "mga1zgS3ctXrBoXOmklD7OABAAvm9DyK0pZnsj4Zc1wBsLrfwqV0MbuI3LyBt5gpFmS6WImNwfIBlkZbQjqOv73WjhNoZJGzN1z2"
    "tmNxYrPTF3HMxedDuBa9+Y79Qscgz1bWNIa9xLhlF91ZDeoftpJA9gc1xsLbtstqN7IZXOLBUNBBN/1/z6rDEwx8KxMbwNHM/JJq"
    "prbZhmabgyNGo9v03Qe6yKKolLqaQsd8+UgX726rQZViMyg5sjdwDsD/AJuoq58z2nNmLdWvGmnY9Vh1kkzygE2s48j37XUWmmVu"
    "ISWMWYSRO1FwNfVYckc0nEhaYnNOljpf15e6j+H+QmJ7mSMNw0m1xyN+vJYw2pY/PJGXMIsS02co2abrJnFjopLB4JuxwDXA/kVt"
    "UM3DaWvcQXcnC7f7eyqnPhnDHPeWyMFgCNx2KysjzNuyUA/dv+inZp0cTmXdmsY32u7l2J6HuPdZZ3RgZSWua7yuLwCQf6uoK5+G"
    "rlh1v5hoSNx7dOoW7TVED7l3leRca+V3ZTs018SwOKoD5aRogmb80JPlce3RctI18byyRpY5psWuFiF3kTyWWLmhzflk205eo5dl"
    "irKCDEaUyvjyvbbMB8zD26jp9FeZaUuO3DotiupJaOcwygdWuGzh1C11ozFKhEBERBKKFKAiIgKFKhBKKEQEREC6IiAgUKUBF6Y1"
    "z3BrWlzibAAXJXRUPheYHi4rL8JA35mtsXnt0HqVXLKY+0zG5enNgFxsASegF1a4fgOJ1pJjpnNjb80jhYDt69l3WGMwyCmthWFQ"
    "sp2f71dWOJzHoP5j/mi91XiNkMYhpqVtTJtd3kjYPb9PqufLnvrGOjHhnu1zVB4Sa9xdX1ojjYbuZCMxA7uOjVcweHsMycWmoJJ4"
    "mC/FlkyRDuTpf1uruifHX0zC51JLI3VrSPso++Qb+pWKtp6B7g/EMSfWvj14bjaNvYNH5LlvPlb7dE4cZ8MVHNUPhbDTVNLHSRtI"
    "zQNyxN12B0v6/msFRW4bTvLKvEavEal58sdMMgPYHf8AJZJfjMca2GnBgooNmtjyRj9/81W9g1Hg2Hte6SojM2QgzEWLetjb+ypc"
    "te15P0oZK/FXyOioMMcwagRuu4/jv+SxuosW4zm1FXBBdt5JC/yx/wBItufRdHU1+G0lA50FXFmk0sw+eQ8gCb2HUnXdc7T4VX4n"
    "VcIVjG8UFxksTYdB+5Knfz6Q2sLw3DoaiOulqjMyFty6Q3LndcuzR0vqravx0cEspQ2N7hYAnUX5uPJc9U4RV0zQ2OqNU7NlaWvs"
    "xo67WHr+azswiMQty1V2stxSzS5PJv7/APhVsmV3amXXWlXVxvrKzPK5wZbR2UjNrbS+/T/LLvvC+DGJraiobwWxgFjNi3TmTr+S"
    "56prI6aWKSANNW2MRxDLfIOQaOVtuu/MrqMJZDheHHE/EVa6R7wHcIuuB0Fh+QVeTK2ai2Ek7rHj/iE00ZFDSVM+Vtzw2lgt1LrX"
    "t9F81xCuqsUmdPPD5W7WBys9/wC66PxF48bWvdDBRtdTNOjJxdp6HINPrf1WPBPEOJVbxZrWRNBu0NDW222tZWxlwm9K2zK625yn"
    "oqWeSxIcXaHLrddFQ+CKSoOZ1Q9rDyYy35ro6bh/DtMdOxoaPM9rGi9u4BLjZadd4hgY00zJ5YmgG92FrnelxoqXPPK/itMcJO1b"
    "VUGD4JG+OjrYzUWsXG0rgfUgtb7arm58KmrTngkbISNQ0Bp/BXTq/CZtTUPiPVzT+i2KfFMHp3HPiLHPGzWgG9+mitLlj69ovjfb"
    "m6WHHsHl4lJNPFrqGH8wumo8ddWwfD+JsMDowAGzcAD9PyIW8MVo3U5fS0xqJvvZtCB1tzXN4ljFfNG6PyU7DewbEAPqnefuHWPp"
    "e1eA0bovj8FayWM6HJKWD0O49iFyeM+Hp2NdUtopaUDVwyhzPW7dB9AtHDMXxCirXSQ1OV+xAcMr+xGxXcUmKSV8V4JJKCsDbjhn"
    "yP8AzHsVaZZ8V9q3HDk+HzKWKSOxe3Q7OGoPusa7WsrYTUOgx/DI25jlNXTtyB3/ACA0PuFRYvhlJFITh9Q6QWuYZBZ4HUH7w/zV"
    "d3HzzLquPPhuPcU6hSoXSwEREEKURAROaIJREQET2RAREQEREBERBKKFKAhUIgIihAKIUQEshRBKIiAiJzQQUQogKURARQiCUUIg"
    "FEUIJREQERCgJZbbKGYW4rHNcRcR283v0W5SYZLKb8PMRra3las8uSRpjx2q2EPzB0cLZDyMg8t/TmrKoPwsbmVNRx8Re3QO+Rl+"
    "Q5X6/RWLKIUJfI+RhqMoEYcR5Sef7LQGHMdI+WeRjnN1e4uFm+uq58s/Kt5j4xWRYbIZT8QHSS31AFz/AGWy97KWN0TAGOO5Gpt0"
    "urwQ4fE1rH1bM51ytOa30WnNSMqH/YgjWzS4Bo+qidlmlE95awnOWuduegWnG5/mDb+Y2J7K6qsLc0nNYuvtm/FYf4fPG0PcwNBO"
    "lzbRWlVsrUgkMbHGS5F9uQ/demyPnIBZpuf2W9A2MxgGN5PZtx7L02mkmJEcdhYnzaW+imVGmmI7us0A9XbALbZ5haxJA2W5Fhrx"
    "EGMDpHWDi42A9F5FHWxnO3IGnQNOoTcTpXTwnPncCb7NA1KzxOAb5gLdBzVnFRZyWyS6gXdk0Db9TuVomike95icQNNTrb9/yTZr"
    "9sFVMI9LNJcLADUr1SSZ2jiEsYDsw2v6kKZcGmaRKXODXm2aT73oFk/hwjaM8ri8HTWwb7DmpRpmYaZxuGtYwbki5PusNRHFH52N"
    "81/S61J4eG0gTkuHJp2XgzPYLNLb8szrkdyhtkkLZWhzQMwOozX/ABWOreS25BuDo4bgrTZVTsqAXEvB77+i3H+Zt7aW5ft+ig9t"
    "SrcXljg75jqSLX/ZXVI2XKOINT5S5x0NvxBCrKRuZjmgB3Ddm8p1sfVW4dwQBCA7Y3N9un+a+qmIbULQ6GWHNcsNtRa/QheaXjmb"
    "jPawBhLLuGp0/wA/uscM5ZO+MsLhIL5gdF7OdxfCI3vDnbAj8eoVhtT1kYYPITY2Ja7MAel1XyvfnL4pM7XCzmkatWCYvjk31Jtc"
    "a39VillLmtu3hubfXa/9lW1LLxbNtqWu1HMBZIpYCOG8uY+2jrXBWjHNK2TLlP8A27+q9OcyYAtuHt2IOhVUuhjJMcb8/FdE7UEj"
    "MP8AO+6zS/Cue5zC+KObdsmrWu7H/OipaWXPC180VyzQOa6zgtuHzNElPNa+pjcLh3VSPNbQPa45MsgtmBafm+vNVzHxts0tcCDq"
    "3Y/VXb2vMZLdWgeZtrZe9lpTQSP85iEgy3zN5/soGO7w7M13EINi1ws4fuskU0RN5GljDqbbX6hV80uV4uHWtYN2KyxVrrcKa72/"
    "LfY2791ItqSokgkMbxxI9QDvcFWVJUtcW5rgWLC7YkdCufp3yhhbC/5Ddh7cwR+YW5DO5srWztyuGh05JsWNVRtnY6GqaH5TlJ2L"
    "Sdj77+q46tpX0szo3XLbnK624XYipAiYHC7LZSSSfY+35LTrqaKaNkM98ubR7eQOx/T6LSZaUyx25FSstXTyUtQ+GUeZp36jqsS2"
    "Yic0RBKIiAiJugIiIIREQEREBEXuON8rwyNjnvOzWi5KDGugwDw3LiEXx1ZIaPDmm3EIu+U/ysbzPc6BX2E+H6TBqQ1uLsbNW6EQ"
    "HVsF9gerz05fiN6llqcQmFQ/LDEw5Yri4YB/K3mfwC58+XXpvhxb9sRhw/BGs4VLkkcLx07Tml12L3cif/AWKQSSycfFA2WQaw0D"
    "DZrT/V+25WGeuE9WaLCG/auJElW45nE87H9R7LzLU0uGh0FM0Tyj5ppNbnmT+31uuXLK3/XTJP8As9VrsrW1GL1TnED7OliOVo7d"
    "h6fValHTVWKvLuB8PQt5MBu//OpWGna6rqxNUNfMXu1JGrlc4piT4KUUrQGPt8trBo9P3/sqW2XxntaSXu+mHGJ/go/gqHhQMA+1"
    "eJru9FV02INikEcbfiJSQA23l9+Z/BeafDpK2TJG0k3zOc5dJDQYfgcTH1JZ8Xa4j3cPZTuY9e6d5d/D1V/xmlw6OpqnOaJzlYHe"
    "UNbbkBsqdzJ52shjcHGQl3DbcDsT3W5LBj3ibFoQwfDQBmjpXWys69ge267KGn8P+HYWGrrPiKsssMoAI7C+yp5eP+p1v/HDYVgc"
    "9TinClaXxssCSbevoFeYxjVPQxmjoYwX2yvkYBb23J+pVnW+IMPioTT4bAyGqk+YuZxHNHXL+/0WnhuAthg+Or2G0hzukqvmPoOf"
    "5Kvlu7yW1rqOMa7EaufjkzGO9msaTa/6n6lbTYK59X8OI3yGIhxZns1ruhtuev0XUzYphPn+GqBEyJpzFmpP/dy9G2WpS4vh9PTu"
    "l4ETLCw4moA/4j9b+iv5W/CnjP2pcEwrEanFJquseQyI2+zdlA7X5D8VZ4p/qKeWoqntkhiGUFnytF7Wjvue9j6hVmL+JHzSMpKc"
    "g5rXIaNzyDRsrCqjfNTx0FM9zxlDppSLZzyA5kcgOxPdO97p1rUV2EUVNWzlopWsYDdl7ud7nQLqRhYjp2ulZHBTsGjnODQ49b/s"
    "pw3C4qGl41QY4Gkj7SoNiT0A3K0p4KitqHTvAna11o7ggW7A3sqa8rtf+M01a3E3Ss+Hw+SaSW1g5shAHoCFzdbHNLPaufODfVxa"
    "fou0YKuKcxnD2uLdfs3i5Hoba+hWeOupqnNGMvEYQHxSiz2ju12hCtL4/CNb+XJYZhNFK9ohdxNNjoVZYh4SY6JklOQJD90uBuvP"
    "iSGkYH1NNA2nIBIYLvb+7fUXHoqPD/Fs9IHR1Lnzw5bZXu1arat7xqvU6sbAwXE6OUcF4b5tG3sT7Lq8JZHXQhlZEWy6hswacruz"
    "v76qljxCHEaB4jmFzHppe3Ox6foqCLxDXYZiDBI5zo72JzEOcOjiN7dT+Kzsyz/1fcxdD4h8KtcOJDGLnm3muNEeI4PVhzC9mXoS"
    "F3Nbiss9M2ro3FsmW972bI3v37qmh8RU1aODicQffRrwBf8A8/mmGWWu+zKY2rzBa3D/ABDSupq4htSQAH6NJPr+4sqWvoYMMr20"
    "eLR5qQm0VSwZXR+ttvyWCowSWN3xuGPEsYGYFmunWysmO/idG5la0RVDAA9xPlkbyceh5X9LqOpevSe7O/apxPBYZJHRQzgVQGZn"
    "Es3ijlqND6j3XNzwywSuinjdHI3drhYhdZUUtVR8GJ0XGiiN2tP8p5X/ACIW1irsKxTDGkR1DXQC0j3AOfAe/Mt/D0K6uLmuPV7j"
    "m5OKZdzquFQrNVwGnmMZkZINw+M3Dh1Cwrvll7jis0IiKQREQSihEEoiICIiAiIgIiIClQiAiWRAREQQpsiIIUoiCEREEooRBKIi"
    "AoREBERAUIiAiIgIiyRRukva1mi7idgO6DwFu4dX0GHB80sD6msuBExoGWP+q559NNFXyvLjkg0bsZCN/RZaWl2s05j9SsMs99Nc"
    "cdXa3hxedzbRUcEUjnFziSZC71v+KyskrsQcYairc2JozvbHZrWgdhotWCjqHnIxlhvYLO58FFFLBUTBhkLSSDci3UBY3UnTab+V"
    "TilRJUymGJuSnafK0fmTzPdeaOgDiHFtxvqFZPFCwMdJOS06hrIze3Wx691glxXK0MoqXI7+eazrDsB+qnFFnayhhEUYcbNF9AVl"
    "47NQHukeNQ2Ll6u/ZUIlnqZuLVSOlcNr6Nb6DZWkDmRsLpHNjaNy429lZDczGSQPbC6xN8z3bfqVLqV9aRLVHK1w8rALXHL0C1vi"
    "nTnh04ys/mI3WSqkmqC2OoqDw9nEWbc9yq2X4Wlny2WRwSENjPkGhIHzdh2WaoyQU5DWgX3JH4LVE9DRRNe2XiWHludPW259FW4h"
    "XyVbQW3ykAW63SZfBZ8sNVis7QyGFx4bTqWjV19/dbUmISVFO0xtdw2tsPKRr6/qq6Knc92mgG1ua7CgggpqSPiM+UAFtrqdRHbR"
    "wuo+zLRG0gWL5HHS/utmoq3vjPwcHELj87W2aB2PNVGKVEbpnvsGjNfRtr914biD20rWtkzPIt5tAByCmRG1m+sJIjniJOU5Wh2p"
    "+iF9O4ZXRAOA1DRe3uudj/iEsrpiWcPYuc6y3HTCJrLlrmjVx6+qmI22pqeldIGNDXvF9bjKFhlw+FrSeIwtHMarzJWRVDGWjs1g"
    "0afLfuT+i2wx8keUNEUZbcODSQT3tewUjlq+Bsc7Y4wXPdz1JA/zotyR7jG1rgC7LoSbk/r9VuUlO4VD5DLHNb5SGgkfl9CFmqJI"
    "Wtyvp43O6tFgP2VaSKfDWvNdxGNy8nDurWRr3SgZbPGrcp36ix/JakYbFUF7LsDrf1D3/cbLbY90kwme0OBbZ5i0uP1SIepYZPjG"
    "Oa5zHDW7bi3v+91EzhES9uWQNH3RbXmvM0ruMDDm8mo1sbdlr1krn3cHOB7gXCkJ6hr3NeTla7+bkeV/3XhzZJz5sxsRqD/mq05P"
    "NpluHaWG3t+yuMOy08AaLkPHmjk/y36qqzxT0JyEukBsbtyjU/521W22OCVuSojFxtK3yuv0P9/qsT548hYAGW2HI+/7rFd7wHan"
    "MbA/p39Cp0MbqZ0MhdSy5w42yONnA+q0xVubOGuvG4Hcjn3W242dqLE7t5H0WtUvjlYY5wC9oOV43+qhC6o55JpQ4P4Y208wzend"
    "btHxxmNPKxxLvNGHfjbdvr+K5ejq3gaPcS3Qh2pHuNbK7pnsqg10sUnEafnjNnW/I/gpTt6xCgnIAsx7Du420PchV1VQ1Ac0g2e3"
    "Z4O/qugLqeQODqx7X2sA9mU+hGxCq5IyTl4rmOJsxx1aewPL0UJVLKqWKUZwWvJ0dbmrBuIl72xzMAPy66adL/l0WlVNexzmStu0"
    "m91E7Bl4jXZmnk7Uj+yIXkUoqPKPJINwNLjr/ndbokLo42ODdQW26nmL9xqFzFNWfd+9G7S/5XVpFWRzxcJxIvsQOX7jkm0s2N0f"
    "HiY+Il0jdBm59vyXNkFdhR3qGSwZhaNwBIO9xuPzVDjtN8PVFzbWebkD7ruY+oK2wy+GWc+VYnoihaskqVCIJREQFClQgKFKIIRF"
    "IuTYXv0CD3DFLNI2KGN0j3Gwa0XJX0vA8Jh8P0pa50b8Se3PPORdtOwbgen4u7BPCmFQ4Fh0dbVwGXEKjKWxD5m3+Vg6HmTy9lOM"
    "SySk0ws50kgfVGL77vuRN7D+65eTk31PTp48Nd321nTU9a41tZnZh8bssFMD553f3O59lOPPmMDKd7mQPkaHSCMZWxt5RjsOfUqD"
    "NSYVI501pa/ZrQfJAOg7rRlgrMamdVykQ0zALyP0aB26rm3u7vp0a118veGGF0LqbDwxlv8AenI1t/KOi1qt2GU8ojcySomvrzv6"
    "AaKwquDSUraWmnEUBb9pOd3k8mha1EKBrTLHTvnfcAZjZtuWg/dU3vtb10saJ74aJ1QI4qUZdLkF3a5O35qrgw+WtqDLC1zyTrK/"
    "fuRf810VJgVTiGWor3ilhGrBLZrR3sT+H1VjV4pgOBCOnoxLXVTz5Qw/MepNv85ALOZausfa1n7U1RT1GCYdEaeMiaZ2WO98xPMt"
    "G5Pc6DklDBh2D0DsTxCE11XK8hkbz5S783d+XqrmEmEvxnEqdslXN5IIXXIYOjQdT3OgVfPLNVVzHzvZPWAgiJouyH179lMqG5Qx"
    "+IK+J01RVRUAmOckgNbG3v1NuS13YFgkNaySTE6itlffNkF5H+g3asOK1dO8mOor3tYwgEtO46C36LWpsUwuDO2ioHTPcC1znk7d"
    "+yjHdTdRuVGLSUh/h+AYMIW5rOksLuPtcuPutPE6LHq9plxaufAxwu2E+Zx6ZuQHqrPDcUo8Kja6WFkc8wAa0eaQ36DkPw9Vm/j2"
    "EsmkqpKGRz2eZ0szs+V3bYXUzfxEX+65SqwWd0XwsEUsgbq940YPfmvEvh94h+0kAt12HYDr+Kujj9RVzy/C0srIw3M6Rw5e6qMT"
    "rcQq2uYGuyssCWgm/wCytvJGsUYRhFB8ZE9jiGRXLpX2APoNyuxiYC5sVFEItbvlOriOpJ59AuVwljo42vqAQ3dwPlt/dWWK4nNH"
    "hcvwbomMOr84tcbG391TLdy0tNSMtTMajEHSyl8zYvKxrdh11F7/AFW3HXcKJzWxzNfswtN235d1ysNbBHE0sawXGrrHI7tcatP+"
    "aLxV4xmgtDne0aPYXXt2Dt/quuYSRh5Xa5q8Sr46kR1UGSRxvHI4Zc3vtdU+KzyTSMcWPgquT7fjfoq6LGpmsIirpJGgFzY3OLXD"
    "9PcLWnrXzysa9vEubFjhY69bae4VbinybRxiSL/T1rTcghz7Xbfr7rQqMNhqrPgeLG3/AIVvHhLZNbXF7hhbY+ncLzL4fnil4tKQ"
    "372QOvtust4y9VfV120sJwqppKnNBLnZbVrfmA56c/RbuJYK6riFiWvHy32/8LM6qp4JGSyNe8OGwAHvcbei3y2SswhtTT1ksdRA"
    "+5Ze410uCdbdlW+W9rTx1pSYI7EcJe2nqKd0lO5xIy625EhZsRwLDqm8lHUMznUsBynrpyIVY7OagNL3F2e5afuuvfbuuiqPD9RJ"
    "HHiuHjKH+Z0bTYscN7e6tlPG72rLua0rsGlrcPmLIZ+Iy+wF9ev79V2L5pbh1bhOXy3bNGQLm2hCq8Nw+TEw2pYGw1cbg2eM+UP/"
    "AKul/wBV09ZUyYaIYmCKrgbCBIwnY3PMX5dVllq1rOo58zYZUMcyqrX0BJtwnxWZbsRcW+i1p/DNW2pZV4TiEU8ts8b4Zg8ub6X2"
    "W/V1uBYgeGLUcx/9KcgNd3a/b62XN434bqqeYTQh0Tz5mvYbX7ghTOrrekXv4228W8J1NZSx11NRmnqHuLJ6e1ml41zMHQjkNlx9"
    "dhdZRF3HhczL8wI1b6rfixHFKCqYK6WeqjboYppXEexvdp6EK6nx/EqVsU83DxjDpgeEatt5GW3YXDUEe4IsV0YZ54XruMM8Mc/6"
    "cSiscXlwuqlE2HU0lE91+JTPcHNB6sd07Hbkq3mvQxymU3HFljcbpKIisqFERAUhQl0EoiICIiAiIgKVCXQSoREBERAREugKERAR"
    "EQEREBESyAoUogIiIIRSoQECL0AXGwQbFBRvq3vObhwxDNLKRcMH6k8gtqSlmqWBkMRhpGnQOPzd3HqtaPH301Gygo6WB7mvL3zP"
    "BIJPO3Ow0WGWesryDUyulAPlbs1voBoFy55XK/06MJMZ/a0ZBhdKBx6pr3g2yR+d30GgXs4hAxoFHRgb3fMf0H7rVpsOIYCQGN5k"
    "6BSHQt/2WuqHE28osB7lU1F915kqq2UFjpnZTyb5Qfos2HUkclTGyUsJ1LWH7xHZSIqg2M8kdIy/L5v3/Ba7hBAQ2khdK/8Amcba"
    "/mp31qI+d1YVeHPL3E6vJ56rUnpYaVhdM9jDe3mP+XWTDqaoqZ3fFTvY1zTkYHkNzfXfdZXYJGxxc51vUqu/2trfpSS1rIyG0sXE"
    "t994tf0CiJr5HNkqZC48geXoOS3Zo6GnJMkzQf5W+Y/gq2WWedxFLEYwdnOF3e3RWlUsWEla2DKxuht8oOp9egXqGaWdwz2tyA2C"
    "0BTMpIzLUvym+pOpcf1WKWrkqLRRN4UW1hu71P6K20LGsqItYIMsjz8zxsOw6nutmjYZWHjEM1uMrdLWAstChptdRv8Ait41YbaG"
    "ls92xfuB6dfyUVM6Z5HxQOa3NZ293aADqtqqrJHA2u1n9WmiqJnwU321YS97tQzdzz+g7rQzS1kpkmBaw/LGzYBRIm1Y1LviZvI0"
    "lh1uNlldTGOK8kRLrX3t/gSic+nhBLmMazRpI+Ue6GemlLmF0kpJuWjmf8/8KdVG41Ktr+Gx0OjdzbmOSyR1lOIjFKxrXH7xNiP7"
    "L0WvY7KyE2ftGzVx9OqxmCEEPmp6iB/IyxC1/qfyUxCaaQuf5WCbXRzJASPSx/RWLWEsDoJJQ4fNlAzN9QQHD8VpyMZC5olip52u"
    "+84h35C34r1NM4RiNg0Gzb3I+vJSR6mle1t85eXCxPX9PyWg6QOc5riQRt2R8mmt3Hc8ivMZEjiSzMBz10+iqDZCwscDmGa1jpdS"
    "3KysLi+VjD00APcFeZ6cSNDg4ttp6+oWWGSKAWbUG3R+pHpspGYkRysMhBA5i2o9dVr10occ8Zuw8jr+KyPcagjLmL7/AC30Pdak"
    "jMly45eu6DT42SYG1mEi+bkuugw901OyRtRCGSi5JOhC5WiqHQ4jEY3EEmxsL3HMW5rpKqbjxZGtMR/oItbrYfooTGlXUU9PKGNa"
    "Rf5LOuD6FY6SWZkhZNGQ377SLadf/CyNrpoRw5jms6+Y8/791uvqYpWsmY1rreU3+U9jzaUGjKXPma05XkHe+/da88JE1i3LyI6L"
    "amhcxzJWAiJ/LmFq1EhY7LY3O3cdFArahpiIe3Rw0W7hmKvpnlr7tGxGbT1ssdUAXC7SWg+YHkvVVS6OI0eAXA29NVMQ6ilrG1gD"
    "iI5LD753HcLFX0zYYuPCHM1HQj06Ef5oufpGxQCOWpkdShwuyR7iBtpaw37K1bJVxUvHo62OsjLRJI1rhJk1t57at9wm0xFXLFJF"
    "C5w8kgvnbqLbKokdLSyhwOeLYtB3C25phUE1UbWxlvzx3sPX+4XmpDHssbB9rgjYqqWm2VjKlryczXCx/ut6kIGRxccocdb7dFUT"
    "BoYRYhwNwey8slka4W1IdqBzUojr4KqOGrIf5M4aS4aA89PbT2XurgbWUvznOwAOJ9dFRNqBkzkXazXU7cwt7Dqt1RIQ1+pbdw5c"
    "1MppWEEXB0I0ULcxKMNqc7dpGh9rbHn+IK011S7m3PZq6TsiIpQlFCIJUIiAiIgLvv8Ap9gVN8LLjmIgBrQfhw7YBvzPP0IHoeq5"
    "TAMInxiu4EZyRtAdLJb5W3A+q+pynDoqeON7mw02TyR32ijIsP8AucLn0XNz8njNN+HDyu2nidc+IxUsQz4jVEyPHOJpGjexta/a"
    "6pamtdSF1NTfaTMJz1B0Acd7dNPpoEgmdVVBqY5C2pryS11ruZFfU+rvyHdYJ2vlpZJjDwaYu4cDObzfVzj0G5PM6Bcm/wBuuf0x"
    "YdDRiGSvq5DKMxawWuXu3Nh+/v0WQVElZNx55Q2CDzNhB0B7Dme/L8FXVlWayeOhw2MlrBkB/M/3VtQYdI6NtIJGlzzme8nym36D"
    "dVv7yJ+o03RS4i/il4aDsSLADsF02B4NMyFskDONOD5GAC56G3Idz+JWGDw/NUVEUVCyaaLTNIRlDjzPp2/Jdiygw7BsLbDU1bqY"
    "5ryvZPkz9iQLn0H1VM899RfGa9tGOPD8IBnxrEGVeIFtsp8zIb9B15AbnotZ2L4bRRyVtLQuFVN5W1NW0ZyOjG8h2Fh1K1pK3w/R"
    "8WroKV9XVyE2nlFso6NH3R33K4+pqJqmqfI1rHTEXAzHyNH5BRMdotWmL4hI+Ti1dQ+Z7h8rhuelun4LUgdi7mthp6ZzWyG5kk8r"
    "ddyvVOxlAwOMTaisl5kX1PIdAFlmnIZ56gyHVpyi4vzA/sr+KNtcU0LPLVVDZqtzrZYjfTp7/QBb8dJHFUNk4nCazXK4316gfuqo"
    "xss7K/hndzYm5nnuTsFjp5nNmMMTHlz9HaFxPqeSmxErqKWpwyOZ7xTnEKgm7hcuH/cef5LdqsPbiEjamVsNDC0j5nAAdgAuXhE4"
    "qeE45InanKwgewV7TQwBz3Vs4jiYQMrBqPXp9VlvV6aa3FtJXUNJTOpcLh+KkcbF7QLE+p/ZUWI09WYSypdBSQDV15b7+u5VhPNh"
    "EETnYfiEuYNymTMGsb2uf0XPVdBVTyibEppAxw+zuzVw7X/NWkVrE6ppbupaEid2xkN3Ad7n9F7qsBfieGCDjOijDg51S5l7dLX0"
    "A77+i2qakhp5BGMrYrgvMgy27K6j8TUtCGwsjjlym3EFxYfX8lFtl3Ezudvnk9PWYSwmJzaqJunEaDZ3oCB+F/ZVlQ0y3kfA+nc4"
    "fO0lt+xC+30GL/xCBjZnPpDI6wnaQHgf0jUj1uT6Ko8ReHsPc98wxasndJfiR09FGJpexe839zdb48kvtjcNPk9BSRFzHfEu4gOo"
    "A1HZWtfN8JHG8Qte15s0PBFwOw29irHEcKho808+GS4fE3VrqioEszzyGUAfkLdVjjwp2JwsnDZ4WEWa6Zpa0j/u0t6JbN9pk66Z"
    "cCrmV4dA5gY0NNow8kbbi68BrjM6KZ0hIda99+hKz4bhNNSVbom1URqC0FrL2Gtje/p+a6uXCoH5nzRiKVvNzrBwt16rO5zGtJjb"
    "HNY5hZbHTTxR5RJm9ttPrdbXg2EtnmbUgcHhuzZzZt+h9VYzYzR08ohmpXy08YDBM35u+h0OqsaOtwJ8Mr6DPICLSRBmpG/ynb1V"
    "Llda0tJN7Utd4ep6qbjUL/tQReN+jh+/qugbmwzBTKW5XQvaXA283JchT4vXwPlp6h8bWuzCN8jLhoPK+7ViqMXrI5Ph8XllqqXk"
    "65Lo/bZw/FPHK+6eUjpqivZi1DUMooIGvkbaUsJD2i4N8vqN9QqQYrVUDhFXRmrp7aOvaRvo7n6FV1WCxsdbh05e37ksR29+RWvH"
    "4ijlPAxmAnSxqYm6+rm8/UfRTMf0i39t+aKgxcO/h8rJHn5oHeWRp/48/a6ohVY7ghMdNPIIQT9hIM7D2yn9FnrcJZUsFTh8zJg3"
    "UPide36hY6fxBW07hTYzTCviB+d3llaOzufurT+u1b/axpPEOB4o1sGO0D6epvpND52Eeh1HpqrRjfDr8JmpqPFGzROlDz5CRDa4"
    "82lxvZUzMHwXHmOdhlc2Oca8CYcN/tyPsVcYb4aGHZ8Rr3mHhRkSSaZZWkWs4dddCFTK4z+lsd1U4j4PnMIqKfLLC4XbJGczT6EL"
    "lKqino5THOwt1sHWXcRtxXC2mbCaoshlsSIzmjk9W7Fe5MYoaxskeO4XwXE6S0oJb6FpNx6gq+HJnjdztXPjxynb58QRvuhXWYp4"
    "Zaac1uEztraI6h8Zu6Ps4bj3XLTxSQSGOVha4cj+a9Lj5ceSdODk47he2NCiLVmIoUoClQiCUUJdBKKFKAiIgIihBKhEQSiIghER"
    "AT3UKUBERAUqEQSiIghERBCIgQemMc97WMaXOcbADmVjqs7nmlgOaxs97eZ6DsrTApKeOsdxmvc97DHFkA0c7S+va60KuZ5zMhDa"
    "CluRxTq+Trbn9FhyZXem2GM1tMVNRUha2tmyPtfhNGZ59luwyTtaJYoIqKDX7WpNyfQf+VV0cby0yUULYYwfNV1J19r/ANytyIRC"
    "UOEU2IVBGks1w0f8W7n8Fg1jZD43lhLZ8QcNbuuG/j+gW3epczNLJFQxcsgsT2vuVjhq5ozkkmERt/tsjDnD22HuvU00UREs0sUT"
    "z9+ou959Bp+Cdp6a+WEOPBjmqnnd1rD6lA6W1nyRQDbJF5nFT8dFMRGyOtr3cm6RMv6DVZjTYq1t3UlJh8RGmcAEd7uKDTkZnLjH"
    "E95/nkKx08tNC18dc7RzswLTcjtbovc0eHucfjMWfUu/kgJcPwsFOehhppHw4Y8sb/6kumvp/dSgZ/CZHOEL3SPIzWEZGnusc1XL"
    "HdlJSBlj8zxmdf8AJe8OgE0raoPcyUaZQ3/BZWkwnYwfZQ3tYB17/gos0TtzJpaqpnMkxc95O7uq2o20tH/vOzPGmRou4n9FYTMv"
    "lMlU2EaXb8uvNa98JjLWxB08h5N0aD1JTdNSPFqita4RtEEHPXl3K1H1sdJ9lRN40mxlI8o9BzWGqnqKqThh2SFujY26A9yrCioh"
    "kBdE1xaDcnT6q0itrVpKd9VMZagvke/Um11eR0T44g90cdOzYPneG/8AlaL8akpmGnoMmfnM1oAb6Hme+yp6iou7PNM+aT+Z7r/i"
    "pOlxVS0ETvPM+scNmsGVgWk+vq6gGOgpwxo0Ihbr7lV9PFWYjKIaWJzr9NAPUrdNBQ4fkdVVDaqci/CZctae9lFsnRq3tZU1BTRw"
    "8TEY589rn7UXJ7CwP4r22WGNv+jjdTsdp/sg5vV3m/NUp4dQ8ulYZDsC+4/AFbcPDpxmjiEXUjYq0/tVvZG6udBG0HQuZHa/0WCa"
    "WPyg6gbO5harqrM68RIcN7Nt+RUQPvJ52Ag9VIyPY8+ZoDx2FyFDG5WlztHHvsvb5IrZIjle3mHEH6EWUuJfGN7jcBtvy0/BRpLA"
    "X5nhoc4HnzXmQOzZY335ZXXF17yAPDo5AXdNPyXiV7g+7m2cNrC4RDZY0NaM0T2v5gtuFrzOzuDbG505/ssj5JZAL323/wAKmm4p"
    "mAaLHs0k++6hLQq6QsyzMDmubrobEW5/5ZWhqGT07JBIXkj5iLG/foV6q3u1DwC7k5un4LTpCySF8fnD2nQHYen7IJja6V4aXluu"
    "t9v7LfpI3UNUBO20ZbuDp7qr88UuZri23NbvxOcNzOA7oN6rdHlc2JwabXtew9VUyOcbMkFhy12K2xKxmY5Q9o5tWGUtcCI3XadQ"
    "L3soSwz5m6k6gi/10W1M4GlfIw5mgEZQbZNdjf8ALotAiUtuDq0WI6LNES+le7ODu0tJGgtzJ1+iIWOK4hJR4hThrWyx0kDWsY52"
    "YAub5jrex2+ixV3iXD6yihp4sKhpsRieMuIxnJIAPu+XR1+45Bac4+MpI5x5pomcOeMfNlGz7e9j7FU/w0BcXNmbl3+YKZddFn6b"
    "M1ZqKluVkgNpWNFmn+oDvzCmCe8RZGdGm/sVr8L7GW9w15DWna9tSVrtL+K7JYAH7uyCxkOdmZp1G4WvHYubk010K8sdI8nLYC/X"
    "T+6gOsSAcoJ1HMIbbtM+0jS9/kD/ADDnYKaasEEz3Qg6uILSb3bfb6LWpYnzVEbbOJkdZoAvc7bc11+L+HOLC6SjaWVtM1vFaBrL"
    "HYXI/qbz6g9kFdPLx6aGZ2jnA/ndaxXiG/CLb3a06XXpdHH/ABY5+0ogRXVFKjkiAiIgc1IUFWHh6hdiWN0lEBcSPu//AItBcfwC"
    "i3U3STd07HBKd+DeHWFrSa6uLpcg32DY2/VxK1Kp03xTIahmd4ibG0A3s3Y/Ukq3xCc/DxOdEWVD2PdHcWLQAbacjqtGjhEdPPHM"
    "A6rNOG5nHSO4/RuY+pXl58m7uvSww1NRovxFuGUQxFjBLW1bzHAwbBo007LTmbWyUkcM9RmufM899SGj8FE9aw/CnI0FzS+Ntvlj"
    "G1vWw/FbOGU/x9a2erflgp255TfS/Jo+irvXdT76iywaOiponsY0Rxxi73EXJ7f29F0GEkkNrZaORwk//GpQLGXX53Hk0fidrrNg"
    "dHSMwt2K1dM2Chc8ECXQza6d7X+vorFuMTUUj66qjHx8+tPTR2zsYNGi2zdPp1uuffla11qLSsZijYI+LPHQSPALxe7ms6W/TZcn"
    "4inw2mZLPUZqmX7hnaXj0NrBo7BefEGLYw4yy1ctNQR5RnGcyPaDsSQLL5zUmsxatldT1U1RHFYGRzg4C5tppst8MKxuT3i+M1FZ"
    "OSXmR1rNjjYGMaOQyjkt/Cg6CnsDnfL87ibXA1Jv0v8Akobgb6OlZM0tkMpzXvY7aK6wyCClZJnjbNJYNs7bvp0Gl+p0V7ZJ0iS7"
    "7RRNY59qhzmxvbe5GUv/AGH6fRbVRBRQxZ6kh0jrBsTLjK3pb9N1rkumqOIfPUyHytP3ByJHLrZb8OG0lMzjVGaqqyb5c3lYO6pa"
    "vI0mYkzWGKlyMJsGxxhzj7DT6rdpsFxuuImAZRxm/wBnNIbgdSAN+262mVj6WMyyg/0NZ5GNHRvX1/FZabxLnkbG94Y0N+5ZoA5B"
    "RbfhOlLjZGES08jXSTa2y5crQfyGvXVRTUMuNOzPGoN3EEED3JAXnxvI2eqonPeBG9l7tYSdDzc715WW7gMzRE2ARvkY3WzLaeui"
    "i9SX5J302qmCLCIoy+pglYD5WNIu09c2p+gHqtPFa6nkaJajEZJXO1ayPKXN9XC5/Ve6+kpquoEfwzmAebS5sPf9lldHhMMDXRSw"
    "kgi75JGnKenQK01e1a5urbLVUzIaWSRrXnUtuC7XnoLhdJ4dwGAODqkZ8pu4u1A99lT1FSyDES4PnkjaBawOS56aK7OIiow63CEO"
    "UaPk0DfQX39VTO31FsJPddbTRUQY7gTxwAbyD5vYrVdgcEkruBxpH6kulmN9f6Rc/Wy+cy4pWU8zYY5XmInNdwtmPqeS6XDPFNTS"
    "0YeWtdbRjngkX9ALKvhlj6T5SumpfD8scYa2tlpY26nhsBe8+oDnfiFQY9RR0s+dscjpCAficRMkshH9LAHADu4n0C1z4zxh7szp"
    "3siA+6QNO2iuMOxLFsQicYG8QOFw6R7S53sT+a1lyx/kpZL6cNiUFC5rqmokr5JibukEDiHHuXkH6BVFVSTvDQ7iASC7RJcEj/ie"
    "XddtjMPimlkfI2qqKaN25bQNlH1iNwuTrMalZNeqMGJOvZzpYHQv/wDm52a601fcU3PVaUdbiFKRT1kTqqnAsCD52eh5jsfwWwxj"
    "ZWfEUNQ5xZqbeV7D3G4VpSVeEVUZzPqKR5scszRM0e4sbeywVWAyVTxLhlXTSS30MMuV30Niq2/vpeT9dtf+MiUfD4vGTyFVG3zf"
    "9w5+o19V7kyxQizmVdIflLHXsP6Ty9CvE9FXwxBuNULmtIuKllgSOpbz9loRYTUsDqnDKsSMN2uLDcehH7qvSe2Oc1OHy/F4XM7h"
    "v0cCNHdnNW6x+HY2GQlooK1zbZXf7bnf0nlfoV5oquOAmDEoBEXacRrfKfUclunAYq4E0cjHvPyt5lRcp8/+6ZjfhTvwrFsLqjJD"
    "xYJma3abEj9QrWmr6PEstPjNEYZgbceFtgfUf4FeYdhOPU0HmLaiKP8A9GcF1h2O4XqsxTBaDHJcPxDCZ+PBa/w5a4PBAOxsRvsq"
    "edy/tbxmP9EXh7AqcMrBibYXRkGzmkPBvtltqsVY6GsqHfBtFTSR3DGPPnaL3P8Aa40VRiePCsralsVQaSmll4jKaobow+p/Q81M"
    "ZnDWzSUsjgDdtRSPzW/X6FRrKezc+FrTUggkJwuuNHJIbfDzgZXnpY+U/mstTV0jh8NjVCcOnAsahgL4X+o3b+IWnT1rapxh48Fe"
    "DvFOOHL+l/oVlcZILwx1D6bpR4i3NGezX8vqFH+rf41K/wAN1VOY8QwmocwuGeKaCTQjsRv6KpxCvbiMbKLHII6SsZfhYhG2zXX+"
    "7I0cr8xt0VnPJJhs7nQOmwKoePveemk9eQ9wvFXiFHXSCmx+jZhr3ss2siu6CR3XT5QeovZbYZZS7ZZ4yzTjntLHuY612mxsbj6r"
    "yrPFsEqsLe0m0tNKLxTMIc1w9Roq21l6nHnM5uPOzwuF1XlFPNQtFBT7qFKAiIgKVCIJREQEREBERAREQeVKIgIiIJUIiCVCKUBE"
    "UIB6KFKhAUtaXODWgkk2AG5XqKN8rwyNhc47ALpMLgiwqsja+CSepykyPjbm4ZI0DRztpcqmWUxWxx8nrB8Iko4J66WMvq4rNZG0"
    "/wCy5w3cdgQPpfqqqtpoZaozZI+GDpnccpPru/0GispBC7iljHuF/M9zml3uScjfe5UU9hIPhRI+V3KjZxJD6yu29gua3d3XRJrq"
    "Nd9CWBs9a5sLAPK6pPDH/aweb6ALJAwysPw9HU1bD95x+Gh9/vH3Kiom+EmLpZsPwx+5fO/4qoPtrb6LUfLT177iHE8adbQyv4cf"
    "s0X0+ihLJUy00JMdRjMFL/8ApsLhL3ehd/dKWJ0oL8PwCWf/APUVzi6/ewsPxWNwr6ZtwzC8FjPylwDpP/3En8FrTzYfO4nEMYr8"
    "UdzZECGfjYKBZSOr2AsrfEVJh0fOGmc1pt6M1/FaPBwR8mZr67FJP5shsfdy80hpWuJoPDs0nR0jrj30WzLX18Tft6iiwxh2ygFw"
    "+t/yUJblNHI3WlwcMA2MrwP3Wjis08dUwTNDgWgFkexB6X/Na5rIJ3HPPX4g7l5ixp/z0WKSeZgsx8dGWjyRyWJt2JCmTtFvSxoZ"
    "CWkxwzG2wFgB7rxVVL2EgvZG4btac7lUS1ucBk1bLVO5Rx3y39rBYXVOU/7LY2jk88/QKUbbdZMXglzi92wA8x+uwWGgh4jZZD5S"
    "53DGtyOZ/RV82IRuAa6V7/6YxlC28LxmajNoYSIbl2QAEk+p29VKu1mykjpAXSF1uttfRYaiWeojLD9lAPujY/8AI81U1+N4rVyX"
    "Lo4mjQBjNvqqyV1TMbzTSSHuVPZuLKqmgjOUStJvy2WWCTCIRxKyodUvtcQwDn3cdAqdsDituCnZcEi/YKLNkqxlxerq2NpaKFtF"
    "TbZIvmd6nms9NhrXtyFz5HcwCD9dbLHFAxvk4Ls3QNWzDHHfJJIYw46gN0+nNTJIXd9tiKkp4HeV7Q48g7MLr1LE0tu4tcevNZJX"
    "QwAtpy5wGz26X7/4FpiRz5LOcWtvuCDb2FlKHulpYjKbgXOx0HtzR8YDi2IjMDa2xW9GYWsy57gfeyO1+qwyPaXAhxsNjlUjVL6i"
    "Nts7QfVQ58jmlxjLj1sFmdK7XI5gHK4uscsspsQyMddDqg1Ro82DfNvmbf8ARYpnPY0+ZuX6LNx3h1n5bHYMcj3tczzNaHcrqBhp"
    "HQtJBeWvO2Un/wALK6RsT+LwuIWnQuANvbmtR5cy72HKSkEzzMOJKWHqBeyC1dOZ4y98DgRpYC1u4tcLRtw6hsliR95oeWkhbbJ6"
    "Snux7rOA+bTU/T9V4EkUjQBMG35EZwfSyJeKiBp88Trs3sTqF4p5iHhrr+ikOkiBa5zXMJta2oWtK2Fx0NvxUDfeCPO2xdbfqFGc"
    "SsGazRfcAXWvTXaQ5psRycR+qyOuTdgvbewuFCR4lGgdnaOpWpxZYZc8fkJuDbpzW6A9zC50dgNztdar+KHC7Ay+gBNyfYIh7dwJ"
    "S17ZzBUA7gWA6eyn4iqcRO6oppDe4kdEMxA56heDSSF5ErspP1AWSGgY4g65bXuBcqRlrHOc0yVMnHkYy5IIueXvt66Krexm7Li9"
    "rXC6B1HHkcyPyvaQC1utjfmfz91ibRZWxieEmMvI4jBrYi3va9whpW01O5krc2fJs5zOn5rarsJLXBrYzEXEG74zd1+e5/NbcEEk"
    "UXE4QdZ4u2xI3+YEajX8wrqjppcTqHwsp3saHW3JJ66fzDcEbjcKNp0rfA2DfG+IGxvkD3xkuEYsSSOVjuey7/Eog+jqKyFoZPTT"
    "RuBbt8rrg9rL5/PS4l4a8UUlXO50kWdpZI377b7eq+0vwOWXAJaqWPI6tmdO47Fhtla1w9Br3KtjZS9PkPiWCBphq6QFsdUXOcy+"
    "jXjcf5681SLrsVpQ2CporEkfaxm2zh+4uPouR31GxW+HrTHP3sRLIrqAUoiCFC9KCgLtv+nNMwGvxQEialiyMNtBnsCfYXXEgLsP"
    "C8hpvDWJTiN1nSNY43+YZXWP+dFhz3XHdNeGbzi2xPERX+I4KThg8SfKCzdzb2vf0GqrMSfI+rxClhaRLWPazNfYPcf/AOLVhwim"
    "rnPbjEbnxiFpyBuvE5E/8SdO97ciVtYgHB7KiJ4YHRvNx8zXFpy/QH8V5lnjp6Evkpo6cT4lVTteHRslEMdtgxtgAF3HhegoIYpK"
    "qta58FIXM4ZZcSyF1s9uY5AdrrlcGoGU5Y6WT7LK1+V25dcE/gFtY54rkoqZ1JSgsa42OUXOp0df0uss/LO+OK+OsZuuh8SeKWvr"
    "IjlM7aVgkhga3yumdpG09hvZcliGP1RnkpqOti+Kc0GrrZGg6jdrQeY17dOq5YVlZWVfEkcHZ5C+5J0cG6bfRUkkcj2va5/mDvNf"
    "quzj4pjO3NnyXL06bxHUYRVOZHh2I4jWuADeNVvuSALWsNBrsByXW+GDBVyMmhgZStrabzNZyLbNdpyFwvmtBAY/OfM8kBrW6lx5"
    "Ad13vhplVDKKVgLjSQmBwN8hebk6gagOdbfkVpyXpnhF/M3juw+JjbOdE2R8j9LMA09B+y8V8ghlipqXKDKACBo+25JJ2uVrvqam"
    "WaSpfMyNrwGRZrWDG6AnqTvYdQNgtcQ00c1RV1c8jw9vmJNyGdPc7rldK0oIRke+lcGRg2NQ4Gzjzyjn/l1ixGsgjcImlz2N+6Ni"
    "ep6+68U5rsUiayigkZCBoT5dP0C2Y8NhoC34gl8jd2sYXH0H9yq/Pa3+KCrqsQqnXbC4saMtzo1o6DqvOG0srqgGoeGjQhlraei3"
    "8XxSdgPBp3U+54koub/50WvgtaTMHinmq3E2c544bB3J5+i170z628482Oq8QxsphI6Gniaxz3NGUkamx5+v0V9g0dNKwtjex1rf"
    "O86/T9SrHw9BFV10tZJBYucWskD9m9dr39FrY7iEMGKZKCGojjAs8vDmveR0LtVlvyup8L613WvjuZhEUopYqckHMHgP9iHFYpqi"
    "ipqdkjclQ1tnOdNFnDe5te3qs09DQYhAIWtjjdKAc7wHO9ud1VQeHqduIRt+IEjbZbFm45gi/wCBVutdq976e6nxCx1M6OHgjM/M"
    "0RsADT1Fxv7LQoMTmMzYWtY4X3znT1I1XX4lgEVTSCKjzNDPugBuY+gtp7rQwnwpLHkkqJ2jLsxhAaP3VfPDS3jltY4H4ZpK4msq"
    "XNBJ+Vr739yrDFMAhD/so2uDLD7MAgD+rX8ysjZhQQiNzoQzYXaSCe9lt0viGijAFRlDSL3bYg+wN1lLlbtprH0oovDfGf8A6mCV"
    "sf8A/ZjDyfWx/Ba+J04w2Jww8Z522IjdA6J7R13sfS919Go8RwyojD4agMYbatI0+my1cZ/hMbftZahwGvkiLhb1stJlVLI4ui8W"
    "1UMDWYrRzsYRZ1nZh/8AF36FY8SpovEFK6owvEXyOA0Mc5jPobAi/q2/dbtd4gw2mPCpqSYg6+axv7HTX0VMJMHxGd8uG08mH4s0"
    "+VsQET39QCB5vTfsVeS+50p18vn2L0uI4bXOZM2ozE3cZrX+oJB9Qpo8TcyzZWX7rtanFaieHg4pTx1sbvkfOGsd6tlbpf1AXIYs"
    "KGnkLmOdpvHLGWPaemlwfUK8zy+Yr4z4rYl4dXZwksQNASbD9vyWrDFU4bL8RSSuikboXNO46HqFr4fX4U5wEss1I6/zOYXNHuNf"
    "wXS0NLBWsApcVw+fWwBqWsP0dZTc9dWEm/VarfEDJmf67C45wNHuiOUh3W2oVnhuPU0EgdQYWx8AsSC8lzT1sNv81WrJhVJSGV1X"
    "WUkTXRv0bUscXafdsdTey52GokikY97HBw2kByuHo4aH3WdxxvpeZZT27+jrKuXjVMdVKwSkuJgksG37LnMcoKh8kklPK2qnf5zJ"
    "ciUdbg7nusdNimZzRxQZD95p4Uo/RyyVdS6qY/jRCrDRcui8krO5b+oTDeNTlqxe0dJU4nTGJ9JRYhLExvFjvkmZcA62vf1sq2fD"
    "8MpJnZZa/AJ+Rc0mM+rmXH1CrvD8mF08j5ZX1RiBaHSMbldFfnobnXoutZNX1DCMEx6jx2Fupo62z5AOmtnhUz3jf6TjZlFHLT4v"
    "NG5xioPEFOG6viAz2/5M1HuFqxYtTxH4Z8tdQA6Ogq2ioh/Qj2Cz1hw+OpLsRweswKrG9TQvc5o9Ro4D6rcgfiNZA6OnrcM8T09v"
    "9mdoE4Hro+/sVPx3/wDf/g/x4ppn8J7aW1VCBcso3iojI7xOs4eyrpIaaaORuHysp3by0krXGE+rT5oz31HdYaqlwoTlrxV4BVDZ"
    "tS0yRX/5AXHuF6mOL0scc1dGK6mb/t1cb+IGj+mVvmZ6HTsrTGfCtt+VdDUVuEPmp4oDJTSDNPhk5zNI/njcNx/U3XrdZ8To8Pqs"
    "IjxjCZ3Oa12Spgk0kiv8pPUcrjss73x10bIy7Pc52A6PB/maRpfu3fm0pV4dPTYRJVUkxPHBZV5G2Dx1ttfra3oFvx2zOMs5LjXN"
    "IURek4BERARFCCURSgIoUoCIiAiIgIiII5IiICIiAiIgKVCICIiCVMcbpH5W79TsO5Xm63po5YaRkEcbDJKQ98jn5WgW0B69fdUy"
    "y8Ytjjus8z4KGndSRykzOJ4zmsu545AHbL/hWvJjE1Q8x1FW9zTuyJvEe71tYfUlYIqOlDS6uxGENG7QbtHsFsfHeHIIsonqJyPu"
    "xwEN/MLnu/lv/jM2va2NobSRDJ8rq2XOW+kbdAkeLyPa9lZTz1zCfKI3GnjHYgbhaMniHC42lsFHVW/pyR3/ADK0ajHaOQnJhLnH"
    "kZqku/AAKNG/7dFDVYSYw5kuHYZId2fDOlcD/wAtQV7Ijqi9jMWxGva0DNHSQ5Gi/uFx5xiXXh0NLEOzC631K15q+sk3myDoxob+"
    "SjxT5O3bhcYuYPDcjjzfV1LWfUD91rzyT0wOarwbDgDa0ZbI4fmuEk4khu8l9/5tVlhp72uCB2CeKPJ01TiVC8kVeOV1b/TC0saf"
    "rYfgtL4/C4rGkwy7/wCed+Y/QWWoyiaAC82PIWWZlO0ODQzUqdRG6k4vVPJY0vY3+WBgYPruvBfM/SOlaHH7zyXEq3ipYGxt1bYH"
    "Uggi/rzW7RYXPUOziJ3CGtg+xPr0CnR256KkxF1w2TKXaFsYtovX8HcT9rKTbkV2BoHQNGXPASPuOJv+68CCocHGSw/r+U/TZSac"
    "2MKp4I8x8zjsLaqDSsa25sL8gr6rj4THCMgu+84nNdU5ZLJJ53XJ2CGmhJAxx8tz3K1ZIrOtYK9eyKFobdziRuRYH0Wq2JrnXfZo"
    "301KI0044AB5gATyXsRNLr3AAWaQDkdfVKaPiShvl/E/goS9MkZG0hhcepJssctRIczY3loOhsNT/ZWPCa2+mYga2A0QQC18jdPe"
    "6lCnzy3vm+qhr3cTM4Bx/wCAcPoVZGlc9xc0sFtwBcoI423zOHrlv+hKDNBWRNhFnuB5gMjZ+QJWGWrBcMucknkf8/JY56eBrbkl"
    "hIuBlsT7clqOaWjNmt6mynYtM5sHPcAConD5SXACx6tstCneRzjafpf8LrO+c5MmbNrtY2UoeJAAQGuBcOgWsS9ji5wuPRZ5zJpZ"
    "vLUHReoJmMGpaOuXU/XkoSwOJc0XD/osUJAl8lmkDd2tltVE0diyNmp6laE8ZDszzt90FQMzIHOkLzJGB/M/X6XVjDOyOzGz53Bu"
    "rsoI/ZVb6w5GsEQbbfKNT7rZ4sHBa1sWZ3NruXsP1KlDelZDM24c0Ntvfn6LRfG0Oc4ObpsNwfZYXCQjS2uywS8VmheD2B1UJbrc"
    "wd5i0/05VYCYOhBzNjGxGuvbRUtPV8LRrC083ON/wW98a1os5rjca6DdRpO23xnSPDBZ4t9wbDqvMzZGszgZQ/6kevL1WL7J4aLF"
    "jiNfIQUc++ch+YMGrjyCaNsFJJIx0hLG+dxzNFyA0DYDqdteiv4GxOo/iYo/iImauawG7HdPTvzVOx7YwRlzOGvqbbK+8OmopYZq"
    "yIgskeW5XAWey5vpzHVVy38LY6bTa3BYQS3NkEReQW21AOn1WCrxdkQE1AxkvCLrWcDvbe3p+JXX0uFeHscpAx4/h9R94lpfE/2v"
    "cexXKeJfAU+HyGoo7S05Nw+N9yB6bqO57i3Xw1KPEzPG3O0AuaDqwe4KusFrnU0zalkha9p0H5H2XBQVMkFU+iqMzZWm7XE7/wDn"
    "krGkrns8os6+lra6rSVnY+qYriFPVUfHNFTvmjLXh+QOI1Fz0va+q6LBaw1MbYhNYPbctN9/3vqvktBiT3PMchIY9tgGm1+S6nAM"
    "RdTOZHKHCZtjnvobjf8AVWmjdT42onwufUt/3or3Ftx/mq+dVjAydxYLMeA9vodf3HsvtfiJkWJ4aZARxxHleOhtce37r45iLMoy"
    "kWMLiz2Oo/VWxuqplOmgiFFsyFKhEElQUUIJuu58BNZVUFVFNK9tJA7PUtFvM0i2T0J5e4suG/JfS/CmHuhwymw5o+1ncKqpHO5H"
    "kb7Nt7krLkks1WnHuZbXtFSMlpcTfUUbGuexsUEIJa2NoaC0C21rj6LisRony55YZnteGhr4bh5zt2N+4uDzX0PGqluA1EstTCHx"
    "up2ThoNrkNyWv6tXzXBPEBxOrrppoSyKV2bJHG1oN+9r/wCbri5Zv18OzC69taIVTI6eRz43RscXAcQg25EEbi36rQxAumBkBDWv"
    "dq0DTX8F3EzKSqLQxzIzFrIwNuRfQWvt+9+hKp58NbHLMI5GtYxl3OzEkC2a/wBB+PdY43S+U25CGMwhzQLgizi3RZ4MGdODPLQP"
    "kJObySljrEaXPPXlb810jcKfJGC2Mjyg5C7mToCOR2CzwYfWQObE6aSIPGdzsuZjgW6jNzFiDfTqNQtfNn4KLD8ErI5JJIadlCGs"
    "AdLK5z3sB0JuflB6gK3PBp43YZTlroYswklLT5772Gvpfp63WerwmtqoRNJXiSQtcGtb5DICbu0O5POyrocIcyU/DxXc0DyWLSb9"
    "t1W5bWmOnoSySyxvip3Wa7JGyx8o9Vdtw+CGEy4xVBgc4HIH215XA5LV+GnpIhPM2phBHysAtccgeSrnYjK6e8NEZJHak5ru9zbR"
    "Z930v1HR/wARleRSYcwMitZ0sl2g/uFry0lZHDxZJTM46tBeGtb9bKhFRWNlFTUSSsvoA1wFvqs8mKwyuyQuDiCPM9xcf7JcbCZS"
    "ksNSSDI+mbrZuaQAD6XJPuuggozDSsZniE7x8pYS7L1BO30XPwYQK2oMrDKeZsSb+66uly4RSCSSSOKTKcsckTpXH2H6quWW+otj"
    "Nd1a4YXU9MM0rw4C4bTsc4jubD91zNTkrK8SR4i+oc15D28GRtj/AM3kkn2Cv6WNmMUEks9VDVR5Rn4fnDD0NiC0+ipKWmbg+IzR"
    "sAmaw/7l3OcG/wBW5Nu7UxmpUZd16xGCmpiPiIJoWuH+4RnaT3I1/NVrar4IvqKKrgLY/KM5Lj30Av8AgseK4jiWI1UtJTRCQO/9"
    "mMAC3MOHzf5otSnoK6Vppp4PKPmzR2P1Gqt1PaO76W+HeNJ3ztbVEBriAdNu6+gUEceJUYmpJGusLl+TML+odovmOG+Da2WZsjnm"
    "/JrgdfQ81a4nR4lRF0VBUhzwLPswxkdt9VXLHjt6Wlzk7ZvFUmOQh7BkMQ3dHI0X9tyuZZW1rDd0YzG13P1XTYHB4kqHOZVzSup3"
    "6PaHB2nobgLpafwdQSlrhVBpOvmIBV5njjNKXG27fN48Tq4ZL2vc30AH5LufC+Iw1bWx1UkrrgEMDw2xHMXIN1fHwbhJZlfLnJGu"
    "RmYextZcnj3h7EaFjjh8Tpae4Jt5nNt+XsouWOSZLHS4z4Pwuvi4lMGQOfqRIMoJ/Qrkq7wpidARLC7iwg7sdmH1aTb6Lc8IeJam"
    "KsZSTzuflNi1wuf89l9Dq6bDa+nMhhiiedeJlykH1G3uq7ynVTqe3y+rc+ojfUtbw5x5atpPleTs8jY35nr6qirMKZOwAwhvTTy+"
    "gI2X0KaAUdbwqvNJHJdpDrPDhzGut+fP0WtPgxe0S0L2h9tRDI0h/oD+V08zxfIcQwZ0Ds3DOQi4IF9OqUOERVO9tOo/PovopwbE"
    "JHSMqKTKHXyTs0yO/qB2vz5LmamCsw2qbK+nyuH8n3vVaTK3ranjJ21neFWujL2AtHZv7brXb4Zrmk8CSZo6Mvqus8P4xSv4Ylmy"
    "kusRYgX6a6LqK2AvpDNh8MsjiNeDZxZ6WcD+Cp5Zy6q3jjZuPkM+BYxDZj42SXNw1zdVhlo6iNv2tPVQSs+V7Hlwb7HULpsQqMQM"
    "snFM7bu1zMs4FdD4em4wbDXFhifoXyRl1r9TutMrZNqSS187iqayGobJBizZXtH+1Vst+ehW1JWUFc9rsXwl9PK3aqoTe3e37FfV"
    "sW8N4U6m+IdSB4A8zuTR1+U291yOK+EaGSF0uESHMdQGnY+26p5y+4t4/qtbDsQxUMEeG47SY5A0WFLiDbyAdBms76FatY/BKiW2"
    "K4LW4HVjael+0jv1sbOHtdczWUFYxzrh2eM6hwvp1B6KaXH8Yw5uXimSLnHKM7fob29lbw/SPPXt2VL/AB4QH4PEKbxHRAf7co4j"
    "2j0Nnj6pSnDeO6SOnrcErPvPon8Vh/5RmzrexXOw+KcJqXA12BthlH/rUkzoyPpdXUOPGsAj+DpsYjaPIKmcGdno8BrvrdVuGU+F"
    "pljfl7q6MPjklMUFbEdXzYeAD6yQH8wAViw2sYyYOL3VMIcM2V9j2Bzb9LO16ErFUYjUPfw30jafy2aK17i5h6sksCPckLFXMr3x"
    "NmqI2ulAs2p0a89uIPK70ctJL8q2z4YscwiBrJK7DjeMPtJBY3jvqLX1tyXP8lb0WL1VHUtjrIc7G+bK4EWt6bD0uOynE6JlQ2bE"
    "cPgLKfNmMbTmDAeYI3F/ouzi5P8Ajk5OTD5xUxRCi6WCFKhSgKURAREQERQgIiIJRQiAiIgIiICIUQEKIUEIi9RRySyNiiY573mz"
    "WtFyT2CCFlhpZ5WcYRnhj750H1V3TYTT0bmnEft6jlSRnRv/ADd+gWzWzBzW/EloDPkgYLMYFnc/0vMP256LBqmuIzENjv5QOa1q"
    "/DIaTytIceqtpK5732p4jLLbfk0deyp6yojfIWBwqpz9xh8oPc81lWkVroA5+SNud3bZb1LhWaMSO1JH0Vjh9MwURklB4jjoLWt2"
    "6LBWuOQlrrX5tP5qqdK2op2scWjW21lhipQbvNrHZbsDo3tIe67yLm1iQtqoh4UQDDbTW9v0Q0qGQF0thY25LaaGwPzZM5C90VO5"
    "gdNLfJs0u2J526lbkF55i0RsGUahwuAhI8CFxGZ9m6XsPyW9QUAe5rpY2i4zAOBcSPRZHwmEEWgYBqSYxc+gXtuLyMiMMZZFfd4j"
    "1t0URb0mqhj4oa0BoHVouFsxPeyM5ZpXEdJXAD6KvE1K0tJE0rzqflb+hWSasiFOOHG9r7/KSCD+AU6Q25a6eNgMkxu7ZpF79+pW"
    "u+qMgNw9zju6R2X6BUsslRNMXSzsYXb+a1h03WxBTQx+Yzu1PQ3PtzUo2zzsmlNwABfc7fivdPE0C3De4nosXFaPkYd7XOp/b8Vm"
    "MpMYEriwdHGwt+qDHOIwbNLb31Ab+q1JS7QWyjqdPwWWeVjf9suOm4FlrPla4Hygd76lRo2wSanXdbFLPw23JeGAa5LD6krXMTi4"
    "EeVx/Be/hrjzONhtmU+kM763PfKGsZ2//wBjv7IyXM24OYk/X6rTlhYNeXXqsTIySRcgHle2ibFk6sDRlLwbfdAvb9FDZzM0ZQXH"
    "qb2H5LXiYxmjvNbYFZXzBvLTkNAg8StIFyfcBYDCZDe+/Mm6TTZx0HOykSssAxzGgcrEoPTY+FGbSHXcA2uvLKlsYsW39tVLpC5u"
    "ty3lff8AYLWLhmJyILAVQkbbJZvTYe5WF0cctyHBrO3Na+a/zWb2GpKl4AGVhs48roBiZG4ef2HNeZg0NOXXuV4LXt1LteS8kZdX"
    "uueiDFmLXBx5LLC90jhYhgvrrusUut+vReGZ2Xym199EQ3XyNY4APznryWanbxDe8Qvp5itWJpkOUNJNtVm+HlAsNPRQlnNOQL2a"
    "COa1nxys8wc4AHkVsQsnA+QO/wCS92nkcQ+FpA6BBrxTNa7zgsaNzYuLvdbFIynqnXbUcN2YhrJLC57ei8vhFmkteNQLAXH9vxWJ"
    "1DGTe5jfqRe4+iDoabDqeMZ55xM+2rGG9tdyVvSVkb5GiNjWRBpAjGjW+i5OOeXMBe0rRyPzd/VWdJWNefOBfncqu9LugpK8xSNI"
    "IDcvrfobrq6PEWzwtEz9BoHLgIqmJvls4kDTWwKsqGSbySF4cCb2vd2nTsrTI01PHmCOdGKyjaHiAEnKQXZL636WJv6XXPUjWzwt"
    "IkIqAPOwj5rcx+y+m0ckE/DcQHC5brp636jt3XJ454b+Br5IISRG9vFpnj7zTyv1adPbus7lqtJhtVAPp5XZn62BFu4B/Iq7wuuE"
    "UsTnHK0jQk2v1sqKKaQ8WB/kqAwsaXfj7pC5+ZjX3aZL2LuZH+WV5ltTLHVfUcLxN9Qx7JXFzQwNaAbZbbLi/E0Air5bCwlZcDuD"
    "f91lwKtfGQ7OScwHWy2vF+V5gqi2weQD67LTfTOuQKKD06IuhglES6AUREG5g0DanEoopBeJt5JP+LdT9dvdfZ/AVA+qqBWyeUvd"
    "md6L5d4Vps/EdlJM7hECBs0eZ36L7bh/DwXCrusyWYAtuPlWGd7b8c6af/URlFi+GjC5CIpj9jDK35m53C9+1rm3ZcpQ4RhWA4WK"
    "YujrJLFxe1pDT0JvqT2WLHMXEtWZWvI4ZJvvqRp77rmsQxSV+jXE6a9gsfHG3dbbs6jPV1FC3iQ8Ixsmd53NJ1HP1NrgDueq12Yt"
    "Qy1MrmxnzSOLGZtTfc/QAewXPVdS+dzWHUb6m1u5Whh/xlfV8PCYs2TTikX9+guq5X9IkfS8KbBHEOLWFvHja5wvoJG3Nx9fxVlN"
    "jGGRyOipKuWqc6QgxtjDnMJaSdObScxt1v1VJgv/AE9rpom1eKVz6dtnXfI8g2cBmsNzewWTxDDhWEYZPS4I1xke0CSoefOQeQ/l"
    "BWGWO+62lYx4mkfROZHTwR1NM4ExufxGPaTrlO5/Ox3PL23GKWWsd8TI6nglsGuyDyHprse4sDzAVZg0VJIxk0L4yC3LZ+5ta9x6"
    "EA99dlv1dbFJRikdTTCVpdw36ZjbvcX7EWKpZN6Wl62tcRpqatmg/wBUJoRo10MvEke48so0H1WBtHjdBDJHRNFHE4/7jxHd3bS7"
    "j9Vw07KIVLp7F0oFyxznPI9RckLocC8TyU1PwWBtxaxfbQdBcJcPGdEy3e2/UYfT1IzV8z3SDR0soDAP87LA7DMFikYynPGfa5LH"
    "Gwt15LYm8U0spcKiMGUj5rAAe2ypa2vmc4zw5STuALC3bkqzabp0MFXHSGzMzRa13ea3spkrafErwfFMlcPuFuVt/Y3H0XLwmap1"
    "qXSEbAEkAe91uSUP8ODa2mpw/Ibm53HY7X7KZjJS2r2prZqKnLfgOFEWZH1MT84Yf6rC4HqLdVR0vDcQ+acPkjb8pvrroQdxp39O"
    "iuoamhxLCyQ50UlrF7XZHsPrt7bFcjW0FbT5JI5p7C9nN1A9Onor469KXft32FGidEHMyjIQALkkex1+l1Ztr6SWrEZAkltbPlOb"
    "TkevvqvlWH12JUlWziG7BvbYjuF0OO43BLTXDDHMAHAEuY4dHNvrb0JHos8uHvpfHl67fRoaWENMxcMxF/tXOaQe2uhXuU08bQWR"
    "0s7gLWcCCPRwJ/EBfNPDniWXO1lXK6Rw5yS3P0cuirp4sTgMcEET5Wu8zcwym2xuDofcFZ/bywuqv5zKbizn8R4dGeHU0c1Ib24l"
    "jl9Q9u3utnD8QnM8ctLXRVdK93nbI8B4H6+q+aVtNi1NMHRwVdOwAgB0hdvuAdiFpUTqyOQmneQeYA1+nNbfaxs3Ky88vmPvFRXP"
    "gpnTQ4bUzsOpbC3zetrLlMQ8YQxOc2bDpGkXyuAJcP8AkGlrh7Kl8MY9jFGWxzPzwdDe3pfkV21TT4djVI2Z7Wy3Fw4/M1ZzWN7X"
    "9vlOP4pQ4u/4iHEamnqmAkNlHEYe2YgPH/df1Wfwr4zr8Oc2CdxfETZ1nHUeh0+lle414PpwJJYHcKS2rjcaLha3CKyme9liSw6r"
    "omWGU0y1lK+2ONDjmGtaw+a2YNuDbuOdvTbsqHD301PUvicftYn5HC5D2u/zre64Pw3jM1A8wTufEb3jeBcNcOo/P9VlrsW/iMnG"
    "eBFM+Mhwb2Ore+U2c3nY26LP7W1vPT6yKt5i4bsr2HRsgGV7T2P6HT8loVJD48tbSRzMDv8Ada2xB79CuF8L+LqijLYKqYyMvY5/"
    "Nb67hd/FilPXRjhtbI5wN43HzC24B526HsscsLi0mUqgdglHLUippoYsx0cGutcdHNOh91c4RSy00xELTGwjSJ5NgerT+mqrq6qg"
    "p3OeLRNZqSTcDvf/ADoVqxeKWNDQXnhk6SjUe4Uayqd4u6qMGixFrpZ4G8ewGcAa+vVV1RhWEQB0cklNDUsAAeS5pb2IFiVgwzHI"
    "CWtlljNhcnLoO/oraqkhqYnf7bHsHkLxcenokuixxeMxR07nxjFo5IyczY3lwPq3S49iqrBK9uGYi6mfO4QO0DmkH0PNdNUw0VSH"
    "mejidJs5waRb6FUOJeE2TfbUrnRXtbKcwP1/da/cxymqp4WXb14wweN1J/EqRsb7tJEkPl839Qbcfh6rgPgP4nTktZlk+8wc+y7+"
    "idUUdDNS1kWfICS3W5aPvAHXTnYrnad8EWL5IBeOYHR3XeyS2Qsm3zx9IWSvZbzMNtOazsw98zM8QzAbg7hW+M07G4i54vdxNwTr"
    "cb6q1wOke+xgDXtfYEHRwW2XJZNsphNqKmqsZoYT8HXSgN3jec7T2yuuFv4f4ycw2rsIhN/mko3mncfVurT9AuimoYKV+Z0THNdq"
    "RuVztfgcU5fLTtMBBJIvcH2VceSX2m4WeltFiXhXFY8nxgo3k34dbFkF/wDk27R66LTrsFraIOqsKl4sBILmxyB7Xe4Nne+qoG4V"
    "mDm5c9ty3dvqFYYLhGKU9Q2fDal0LibEX0PryIWm58VXv5jVqWCXPURRcKx+1i5sP7LUXXYrDiQheaygbHUFpaZGx5muB9Pl/ELl"
    "JY3xPySMLD0IXZxZ+U1XLy46u48ooU3W7JKKEQSiIEBERAUKUQFClEEIiIBREQEUaqUEKUsrWloIaeMVOJEgHVlO0+Z/r0H4+ii2"
    "RMm2tQYdPWXe20cLPnmf8o/c9lcU81PRQmPDmlmYWfVv+d3UN6D0+pWnU1rqgNEjWxwRizIGaMb6rxV8OmY2TFqg0rCLtga28zx2"
    "b90d3W9Cscst+2uOOmeOoc94goInyzPNvKLuctTEZaOge4YnUGaoH/8ASU7gSD/U7Ye1yq6s8Q1Do5KTCohh1K/R2R15ZB/W/e3Y"
    "WCorMcSC62u9t1S2rLCtxSorxwWMZS03KGIWafU7uPqveHtZTgPIFxuCtWEsjILHNJv1W1NJxm//AI7QRzY7VV2aWP8AExE7W4aR"
    "q0aKtrJ84zNI25aLXLZbZTe3QrNSUUkz9A7T+lNw7eaGeOPzObd3UsvZWEnEq2uIIa24u5zrlx9ButSekMLiLZeqy0DxFcyTtja0"
    "W1sPpbUlNiyijNPFlb5gD5sx073Gqwtnjikc/hiN24yaE3/JZH4lTOoy2GwsSBy35/gtOipvi6g5WOIb5nO5k9US3nGSZrTlcGnn"
    "YrBwi9xu0gX6Gy2Zo5mOYxoPmOgY65HpbmtqKoFO7zSuZKPLcSeb31UwrWpqF8rrAENGpNjc/stmSmp2tJex7n20AOUBbAmfOLtd"
    "I5o1Lnk6nt29VoVOIWPBiY17xoSADb1OykazqeJp0YwEncuXlxZExwZkHsvMlQxxIdI55G7tbe1hqtR8zOlh0ykEohkdVvjJLQBf"
    "TNc3XiSoeYy8tawnm4brF5b5nx2A5OOv0XgniHzDToNB7oh4fPI+93ucTzOi2YGBrQ6QkE/KDq4+yxxQAnM5+TotiLhxjyDMTzJ3"
    "9uahKYy4E2aAeWmoSWeLZ8ltNTufRYaiV2oa63V3M/sFpvfsCdEGSedptlJsNgsbJrHTfv1WKxeQGjdZxTNaLkanuiHtstxbNYbk"
    "qXzx8hnI/wA9ljMbQCeQWKzpHEE2aOQQRJNnNhsslOxp81szvRRwWgbD1PJHy5RbNsgzPJcbOOvS6wyMOzRYdysTZWjqssUo1NtT"
    "zPJEsMkUmYAXuvQDo2G5Fz9Vkke1gub3K17vOthbqUQ9fbPdcH3Kxkuabg5ndSvV5XiwK9RRknr1JQeLOI79Vnpqd8mwsOpW1FSX"
    "sX6N/l5lbgAaLAWCvjhb7VuWnmKJkbbNC9opW8mmSFOqIpDXZZBM4NLQGlp5EXWNFFkvs3YxzQxSkuDMjuRadliliexvEZ5iB5xt"
    "futlASDcFUvHL6XmdjUhndfQlWtFMWCxeDy0/NVdTAcxlhFjzaP0UU85BvfRtr3XNljZ06McpXf4ZVsDWNYBfRXNQySuiDMmaWG8"
    "kYd9882j1F/cBcLhlYGOBuRlN99rrsaKtEzI7WD27OabEa3XNndOjHtW+JPDodTQ4jStz8Roddo0e3r6rnmUbqqjOa3EhNzm0O/V"
    "fUMIngZVS4XW24FYDNSu3yE6PZ6A6+hC43FqU0OOvoxGS2e4Dd8197JcrNWL6mU1XOQzmjqTHmv5t9ge6t8ZkNVgLZb5hC5uvQXV"
    "bX4RXRxyGpgka6F3lkcPmHde2zulweohAs27TptcH+668MpZpxZSztVO+Z1upUKX6Pd6ryF1T05koiKQUjuoTLmIb10QfQPAlPnq"
    "qVosWxx53Du7zH8LLrvFmKF72xCcZWMsBtbquc8FvbTMrK3N8pygW6aAfgqLHsSdPVPcXbGwsNFzW/Lqka2JVV5Wtbd7tL32Btt9"
    "FV1IdJdsb8778tblZoWukztfaz9S47j9l4qHOqKj4XDYyziGxc3p26eq5c8+9RvjhbNq2VslVVx4RRN4k0zsr38h1F+gAJJ7L6P4"
    "QoY8HhYKYGNoPlksA555uPS/4BavhLw7HRUrqudgM1S0hv8ATED/APyI+g7q6q5HNYQNA0ggW6clX7ki323rGMSmkY95e46k2edS"
    "Vz1LNHxg6UZmvNnNtv2UV9S57nukkAHUhUtXiIjY45wS7U30Tz8keOl3JhsTHMqcPq4rMe5xZIQ0a2B9QQLLTZiNNFI2lq3Qzudf"
    "M+K7gHDmTyvz3sddiQqCIz1jtMxPJt7e6sqbDqalaJJncJ1/vFpVMrImdrWpZBK1kkEec23kZYt9wVXPpaslkckNwTo6Mae/Nbza"
    "2lZI1jZ5Gi27HZAfwIK3/wCKUpj4VRBC57hdrjLcH8PyWX5/pf8AH9qkYBJKxxjicx41FhqVnpIPg/8A81+uxEjctvfb6rM6rrA4"
    "vpy1jTu1ry4e1zdYqvFJqhoZUXOnM6FR5VOotGtoeCZYqLjOGjmsdYkdehWvKMOrKUxwVE9PIb2a19iSOXQ+hVNFUMbI4RcSEj/2"
    "3kEeirowBXyyNqiWyuzOdfUO7j9Vaetq1v4Rc1MmWeSObO5hLRlDu1tvZdNg8kdPUNp6seVw8r+ViuVq8Oq4WOraSUh1xmtqHC/M"
    "KvqcZqxK+7TDUADMGG4Pcdv8HRTcfueqS+Ht9QmoKF4yOhije3VkhGnqSFW4/hU2I0XBpaOlu0gE/eFuYcLBwPK4v6qlwfHpaihi"
    "mmjdmY7LxWHb1HL8iuhZiMbDbi8F52c4aH0I0+qw/PCtfxyjkGeG6iGYcfO2Mblv3e9lbx4K+mZ8RTzXc2xLw7W/W41HqrXEsUko"
    "4RLwBWRO+83dnW4F7DuLhVUPivC56sR8N0IcNCdLHobaEdx9Frby5TaknHi7DB6+q+B4OIwCpiJs7NYn3/wHuseK0PhtzmVD5Rh7"
    "ybCSQfZ3PJx2HufdeKKsAImiOVp5GzmuHTTdZJpqGsZLHLA17HCziDlIvycDuO6zxuqtlP0pMTwXxDSBlTRVYraUCwNm+ZvLzD5v"
    "rdWOCYwymmZDVQGnl2flksWnqWkA2XEYqzFfCtVI/CaueGjkJLWMfdoH8rmm7XD1Cz4d4tjrmtpsZpmvY35ZIRq30a7b0BHoui4e"
    "U3GMy1dV9UmnE8WZ0YdyBb5f7fguSxmJlPWsdwz8LMQCZW5cjumlwWkfQrfwqvjFAzhzNkiA8j3AgFvIEHUeuq84hUipoHljGyt+"
    "/C7n+x6FZYxpbphhwfDpJAZaZzxqW/aWNulx06qs8SeG6eoDpaWPgSfMWMHlPcD815wmpa2YMhmc1pOYRk6t9OvsuyoRJUwMfNke"
    "W31ZJZrh9Lgqd3G9I6sfGHYRXUzpHvY94YLuDDc26gcwrXDPEb6SCFkTBK6N+biOFy3S1rjUd732X0PFMFkqbup3Na8asLBseY7j"
    "suTxjw4Yqn4hsHALvmaNj7rScsvWSnh/6VicRp8bog+WRsMgGpdZzb9DpZvuB6rmcQopWvkNO4yaWc1kfLvZX+EYRC5/2M5ik5G9"
    "rdu4XWYVhMIDmzUsUjeWugPYjVv4hROaRa8e3ymjrq6Etjid8puPML/ir+ixirMgNfVuiZ1Emp99bewV94q8LU7miaEFpcPOHgHX"
    "1GhXAV2ES0btWOLOo2V5lhkpcco+mYDWYE9z4vjg5xfeLM912gi5uS3a91vV1XiVEQKfDqZrXaCRjjKHdztb3C+d+G2wtDn1UpbT"
    "jQSGxDT0vfT3XaQ4zRVcxwi7mTRtHBmcbtfcX5gOB9yFlljO9NJf253xLV4pVeeZzntbcljCAByNmgaKgwKYy8SNw0ieC3PyPTsv"
    "p1TSw/CDjwMlY4A3abHvouAxyCipsQy0jXRSbjazhfkeYTHLc0ZTV21cfooyxsjA57r3IOun+fksOGTCFuSIBo0uDfVWlVKW4afO"
    "0yBhNgwOOnIg7jmuTqquZz3NiDI82zIWOZZWxm4rbquzq6qmLI45HtzEXtoD9OSz0MTJXCNoa1lt1wVPS1fEbPUvDWH7zyryPxBF"
    "SxhkDHSvaLXGl1FxvqEy/a3xPB4ZHOlpg6KTSz2Gz7jayw0WOCgcYsZpuIxpy/F0wAk/7m7P/ArToK/FqyU8WKOGF217kqazCaWR"
    "maoq3zOt8rRb2Vv9R/jrqSuZXU3xGGVEeIU8PzZL5o+zm/M33Fu6VEeF1kRbU0cMzXDWKQZSO7HDZfNTTT0NYKzDpZaOoj+SSKSz"
    "vqFc0njYTOEHiCju7b4ykYGvv1fH8rvUWKvN+4i2eq8Y34aEOabCnvmjB1p5B9qz0/mH4rlzcEtIsRoQeS+mxQMqqQ1eHVcVdSgX"
    "MkTj5P8AkD5me+ndVOJUFDXn/UAw1NtJmjV3qPvDuurj5/jJhnw/OLiQpW7ieHVFA8CQB8bvklZq137HsVorrllm45bLOqlFCKUC"
    "lQpQEREBEUaICIUQERQgleoo5JZGxxML3uNg0c16paeWpnZBAwvkebAfv2VsRHh4bS0+aWeY2zsbd8vUMb/L3OnMqmWUxWxxteIo"
    "YqIhoInre2rY/TqV44bnsfVTTNbE02fUSuswHoCNXH+lt+5C1autpaQOa4MqZ/8A2WPvE0/1uHznsPL6qmq6mqrpBJVyl9hZjdg0"
    "dGgaAeiwuW22tLOqxyKn8mEROEgFvjJgM/8A2N2Z66u7qjcHyPdLM9znE3c5xuSe5WVzGxtzHTtzWMNc83dsNh0VRjJLvKwWb+JX"
    "tkNhmK2oIHSHyNvb7x0AW4yGOKx/3H9SNB6BTJcvRdT204aRzgHO8jOp39gt1jIom2iZb+o7leiSTcm5ULbHjk9srnb6Od1lE0zW"
    "5RK8DoCsSlaaim68St4upcbrUNM4PuGgjuVvICQVneOfC8zvyyU1MZY2sc0AjUBuwWbMKBha3I1zhuXA/Wy8MleRlYXA88p3WKWD"
    "ObvOa51sd/RY2We20u/TXmqZJX3cQXO25nVWEMMsEbOPM/MRezdT7WWnkjpzxGMvL93XZbkEs7mZ5pGtBGrba+6RDKZS5pjfHkG5"
    "aXXPq4/pqtSpqYQDG0FrbfdsAViqJoyS0teRuABYKve5gddrDptc3UobLp45Bo2Tte1isBPQBvpv9V5Y95u4jP19FlY3Pa51OtwN"
    "EGLyg6m9uimN7nOAZHf8NVBMeazASByv+yyslAs0EC2pDBr9VCWfhsY3NI9ri3foO39lrSVAyWZfzabLzIcz9QLDpqsTxcDSw/RQ"
    "PT5Gtba23VYOI0nm5x5lY5PnyjkvcTdbkqUNiEFjc219v3UveQRuey838ugJ2Xh8lgTzJ1UJJZHEC525BY8xbr+ah17g79gvJuTd"
    "x9lKHove7msdvNa5K9EHLoLDmV51Hy7dUEkAb79EDNMzjYKQ3oQLcyvTWZzpc26qB5YC43AsFkeA1oJ8x5ArPDA6Q/0jmVtMpmh+"
    "d3mPIFTJcvRbJ7acFNJIA52gO37qwiiZGAAPde1K3xwk9s7nv0lQiLRQUqEQFIQIgIiICIiAsE0Ae7O05JBsQs6hVuMvtMummyWS"
    "F9pb35FdDguLcFwa61+XdVL2tc3K8XC1zFJEbxOLm3vlXNycXTow5dV9BqZ5q6iE0LstTSONRC5uhcAPO31tr/2ruP8Ap+f49THE"
    "ZJoi6WT4d14wQWixuCdWnMQdOi+O4LjEtNNG/NaRjr2I6L6p/wBKqujp46ymieOEakzRg/cDwDb2II9l5vPLjx6d3FlMsna+LvBU"
    "eLUAkjbwakNvcD7w3B918GxKhkwyasoXMJe6zQy1yDmFwAv1hR1ra+nAbbORYno4DQ+4/VcdjvgGnr/F+F+II5hAKeUSTQ5b53tH"
    "l15a2+iz4eTwu56W5MfLqvzD8xJSy73/AKxeHGYD4oM9MxrKXEQZmNbsx9/OB2uQ4f8AJcFrzXvYZzPGZR5GeNxyuNEVp4fwLFPE"
    "FcKLCaV1RLa7jfK1g6ucdAFp4lSyUFdPRTOjfJA8xudE/MwkdDzCtub0jV1trrJTC9REDtnH5rELlZYDaaP/AJBKiO9on/C+Ew5p"
    "s+dxtY62uuSmcZp3A6BupJ2HqreaSR2FUMMYJHCva/MlZsPwk1zjSspjLJ9462B9t15vPzY8c7d+GNrRNAS+mp2yXdO0SOv91tr3"
    "Pe2q7rw74fp46Zjp4zG+oHvHCPmPqdvUhVsuAyYJicVbilUS0PaJ2EAXb/L25Loxigq4WYi6zBUawttqI2kgfU3PoAvPnLjZco7M"
    "e9Rs4g6GPzta0ZflY0aNFrADsBYey47Fq0DM53lvuQVs4tiwIdqWtF7uvr6LhMWxQzHKx1xy6lTxzLLpOVmJieJkv8thbmAqm75Z"
    "eLKLi9w1xvf1RrS52eTU8hyCyL1uLg1N15vLzb6jZNdPoBlaOjRZYXTSuN3Pcb9Tf/ysaldUwxx9Rz3LK+6kEgWBNjyupzG1r6KF"
    "BVlXoPcCC1xaRqCCrmna6upHSUj7VkZzOhvo+25HqqRZKWeWlqI6iB5ZJG7M1wWPLxTkn9tePkuF/pZySWayqIPC2cbasPf9VrYu"
    "0ROZX0zC/No8N1uFYyVTK5jqynjYyc6VFLezZO7V6o4YYaUPDyKYutaTQxk/dK8uy8d7d8sznSPDeJxVFP8ADFxzahoJ1H7hWNfh"
    "VHOWymJuYWuL20K5vGcOloHsrKbQB1yW8uhPRWuF418TTyiVzYyLXBPXT219lTLG/wA8Fscv+OavfIMNfJSVlO6ON5u1zdR2P+fR"
    "WWHY9SPY6nqJb2sGSEfMO636lsNRTWqIw8jS7huufrMHo4J2kTmMPPlJGx6FTMsc+svaLMsfTqZKF7oL0kj2td5hkdserTyK5bEc"
    "Dr+O+bLxidQ62p/uugwmSeDK3OzIRYFul7dv0V6yojfGWVDcpOgIGqzx5MuOtLhjnHK+FMSraOqEAc9rXfMzKHC3PynddsZHsczM"
    "5rSfvNHlI9Dt6LnsVidT05qIYmyvYLteHWePTkVq0XikzvZSVMPC0GVx1YHc7cwD+Gqtd5/lFZ+PVdFUU7quKSnnY1zC0gAi+Urj"
    "cY8OcGTNBcNdq1111XxcjC1zQRyBCitmPw5k4bZWjVwvvfcdP87qcMrPSMpL7c34fqK6gqI6ara8wPuwOF7MJ/K665lM8PD4pWk2"
    "tcaXVS2oo5mNfSuu6Ldj9DlKsRIQ1rweHc3udvVX2rpQY9LW0DLviaWBwcyT+R3Mabdj/wCFZYB42ifUxRzQ/O0Mky2Fz1tz16LP"
    "U2q4zDMwAuNjpuCOfX+y5HEcBdRZqhhyhjwCeVjsfqrzLG9VWyzuPrlNWwVM8kfHaJmeYB/32kXB/vusldA2rpHwuc7JILeY5vo7"
    "mvjlRjstPiLJGOOcRsDiCRZw0XdYLj81ZQslbIY6i9nEGwf0vyv3VcsdJxu1bidNiGGzjJMZmHQsOjvYrbwjxPI53BmkIA8pcD5h"
    "2Ky4hjE8okgxSAVELj5XsHnYe3S3uPRchjFS3ig5C5wH++0Frxb8xbrt1UzGZdU8rH1A/FzxtbHmnjI2tcLGMOdUxuZPQuDXHRx0"
    "yu66rjvC/iaSN7KepcySIffkcBYdNV3v/wBvqqds7XwzQE+YCT5T2I299FjcLivMtuC8S4fBhdSeJUNEkgy5acXa4d3be2pWt4dG"
    "Gx1jZDXNibHylvoP6f2XR41h8UjXRtLXQTXb9ps0+o0v3XzquoKmlnILX5ATrYnLbr0W+N8ppnl1X2JuJ09bRu+DPFGrmsvYuAOt"
    "hsTbcaHouA8TtD6qN4fdoNxbcA8v87LTweSoFoWyGOSF4cCPTQ/l9FsY/WtzskyB7nsu5tjpb073CzmN8tRe5TW61H1DieGRmcCL"
    "EC42srXDoI3+aYNIAvqQFzEuJte05WFhO2U2/FaEtRNKLPle4dC7RdE+lyy99Mb9RjPXbpMYrqWlqeC2Myx2+ZsoKrxXYWHF7aeV"
    "rj/SD+qpvZF0z6XCRz3nz26CLFaIvylkrRb5nGwXuWsawaUu+rXF92u91zqzQVUtPcMILDuxwu0+ypn9Jj/xXx+oy/5NqtxSrJLY"
    "4GMb0uSVUGQ57vhaGk+Yi5V7FJSVQDW2ik/9qR3lP/F3L0KwVNEWuLcpa7+Vwsf7rn14dWNt+XcrRpp6qhqGVmG1UtNMzVr4nlpH"
    "uOS6fD/FNLVDg49TcOR29XTMFier4tAfVuU+q5V0UsDrt1HQ7L2BHK0ke7ebf7JZKS2O8ngcKd1RSTQ1tDILF7XZ4z2N/lPZ4B6E"
    "rnK3CY5HONFeKUfNSyGx/wC0n8j7Eqqoquvwqo+Ioah8LyLEtOjh0I2I7FXsGLUOJMbFVtjoKnkdfh3+w1iPdt29lbHPLDuIyxxz"
    "6rnnNc1xa5pa4GxBFiFC6LEaNr3tgqg6Opc28bnEEvb1a4eWRvobqjqaaameGyt0PyuGxXdx8szcmfHcGBFKLVmhSo9lKCEREBER"
    "AREQX2FFtPhLnU5iFfVvMbS43LYxubchzJPTmqSsqZLS09GXvEmk9U755+3ZvRo91Eb3xuLo3FpIIJHTooLnHc3WGXHblvbWckk1"
    "ppR0bibuIbZbtPFDFIxzm57OBOYX09FClXnHJ7VudTVUlPJM57KhuRzi4+U/SyxingY69i+219AvahROLGF5LUk8th0CgqVC1k0o"
    "IiIJRQpQEREHpji3bfuF7iL3PF32A7brEskUpjPYqmWO1sctNiWMTOOj2My6kWG3Uqvq5iHhkbflNtb6f377rdkqHOGewLu4utIx"
    "5ic1xfdxNyFhqxtuVo5nTScO+g1cQvccDnuPQbnutuKCLLK4hxDBe4tvyCmNtQS0MbHDGwXI5+pPJEaHCmgiA+HLnn+d/wCQtqtO"
    "pmdJ5Gi382X8lllzEkDzPd8zuv8AbuVp5gSWRW10uOagemsLdDtvvopafs7k2F/qscpDSGA3JOpJWF0he/S4Y1Bt8VojDQznqb7r"
    "FUSWaddVHEJLWsH9l44dwNzzJ6lQl5hjcdevVZ3BrMt9SdVDWuA0FkIcDmIuSgh7nOFm6BeLAC53XrMSbDQ9AmUDe/oEHmwGqZmt"
    "F8uqEPJ0blH4r01hHyi56kIMZD320sFLWWN/m/JbcVLI7Vy2W0zGgA6qZjb6RbJ7aDYnu1y39luwUwAvIP8AtGy2AANhZStpxz5U"
    "uf6ToNAAB0ChSoWvpmIiICIpQQilEEKURAREQEREBQVKhAUFSiDG6NrrFw1GxG6uPCeKzYTjDHOfenmHDkvpl10PsfzKq0sseThx"
    "5JZWmHJlhdx+lPD3iBtOGSh2dpaGvA3t1HcLsnV0NTEyankHDfu4cj/Yr8t4F4jqKBrYpZHFrflfvbsV19F4xzYfV0QxT+GsqWWN"
    "Sw5+H1s3qRppqLrws/p+Xjy8ddPWx5uPknlvtff9d6qkrvD9IYnMNRS1bOI0HVmdjvzt+C+RYDhFTjVeyjp2kX1e8jRg6/sFa49j"
    "dfi5iwyaplxCdtQ5z6h9xx3fK0hp+UBv5r6R/wBP8KpcMp4nPDS95zOf/MeZ9OQ/uvT4reHimN9uPLCc3Jcp6jdraCn8H+Eo8Lw8"
    "cOqrSGzPB81rXNz6Wv69l8FmeJJHPO7iSvuPjaaWXG4oHG4hiaD/AMn6n8LL4bKwxyPjcLOY4tI7g2XP9By/d5eS/wCf/LX63j8O"
    "PD/v/wDDx6L3GbPaTyIK82XYf9KcPpMU8c4dBWwcenjzTPYRdt2tu3N2zWXq8mcwwuV+Hm4zdka1FHPIyEwNLnMAYwDrc6+37L77"
    "4awGgwfC3OtCyraxucPdms4i/JaGGeCqWgxutxeV7H0c73SwRWHlzG7vx0CxeJgyhqYJKEu+KhIcxp3J622sO6+S+q+p8st66evj"
    "jqKPx/V1XEZgracRU00hifM5lri2Z7j6C64zHsYp4i74c5I2tDWNHJoFgPotLxh4vxjEK+eKplsGEsLSB8wNifwsuPkldI4uc4uP"
    "Urv+m+jyyxm2eXPjh/rar6+eqJGYtYVotaG7fU7qb3Re1x8OPG4M+XLNIRQi3ZJREQSoREBERB6Y5zHhzTYjYq6wnEadzXUmINGR"
    "4sJe38ruo6HkqRQs8+PHkmsl8M7hdx01fFNRQB8H+som+V7QbuYP85KtmwllRAavD3lv/Hn1BH6LWosRqqNwMUl2gWLHahw6Ht+S"
    "uKWeGZwqMOmbS1DjaSmlPkf6Fefnw58fc/8Av+uzHlxz6rWw3FZIIIo5POB5X25jqPTmFZytp8RhyZWPabgW5H9Fjr8Nc2T4+na2"
    "Cc/7sUgvG/8AY91sQ0jWuZVRRnq6MO26g23HdcuWr3HRN+q56qpsTw8OEJc6J2h0uB3VtgGLOfE2Cpk+0bvf81ayT5Cc7fsnfK46"
    "27XWkaGglnD5I+E87Obp7gp5zKayh42XcWctXE03Do3Zm3sNQVXVtPQzEzCNsZIzNczk7qvVRQQuaeFIMw1Dm8/ZaMcdVRyNkcwy"
    "UrjrYXDb8woxk9ylrbwmWoY8wOcJIneZhvtrqFciCKaExAlrnAjfQ+q5OsdUUdS19Jd0bjmaRrlP+aK4wfEmTuaJfs33s5p2Vsp8"
    "xE/SjxmOqo5nTRBxBuTYbHn/AHCsfDeMmphNNMQ5xF23XQyxRzxvbJZziOXNczV4THSyOnpzkPztIGg/t+StMpZqq3Gy7jp4XNkD"
    "2AeW2Ug7sKzSUgniccwLSAHtJ0J/uuXZictPNE5zbxytvfr6+it6LERZoL8p+XXmNv2VdVbarxLB6eVrmFhbJvG+246JgdLPCwxv"
    "ALegOx7LoOFHbV7mNcQR0aenbqFR4jLV0ck0MDmi1wLtvb0VpuzSL12v6aJuUsn84Zu0jWyiuw+nkYWWLGv58/W65qkxqfisNRmJ"
    "FgS43sump8WoqmB8MbhmaL5d79Q3r6KbLESuOrvDdfTnjQ3c0G2Zht/4Kz+GsSrsKxC4kLBL5Xh7SQ715rqWymNzXMfbS7dA4Edu"
    "o7LxjIZLStkjomPykl7WixA/p6+h/NT5W9VGpO4s6oVRY3EYZm6i0jQAWk9HaC49Rcd1UYxSyVtKWNJIddzMjtiQdB212WlQ1rsn"
    "2NRdjhYZja9uR7+q3osSgMT2Pbwr/M9oyix3uNh6hU1Yt05TDviaOrjfI7LHl4Z7a21/Ba+M4pJV5IgSGx3AuBce/rdZcfq2mvbL"
    "A4EA3HqDqDyOqppHukkc91sziSbCy9Hh4v8AnXFycn/GPFlKIutzilQpQEQKUEWW5TV8kbWxTNFRCNmPOrfQ8lqKOarljMpqpmVx"
    "u4uMtPVMJppQ4j/05CGvHpycq+ekLZL2LHg7EWWtb3WzFW1MdvtM7R92QZh+K5cvp9fxronNv+UZYY3vqRTvaCJAHNJ5LWlpmu88"
    "JzjoNwt3+KPB4gpoRONpddPZVou03aSD1UY8GXz0nLmnw2qbEJ4qc0VRG2poXm7oJNmn+Zp3a7uPe6sIZxHG1srjiGGyENzSENmg"
    "PIOO3odj22VaKp5ZklayUdXDX6raoKqiglBdFKGO0kbo4ObzCplxZ4+otOTG+68Yth8mHzta4l0Ujc0byLEjoRyI5rQW9iFcKuKG"
    "LgMY2C7WPF8xbyB9P1Wku3Dy8fy9uXLW/wAfSEQorqhRE0QFKhEBERARSiCFKIgKFKIChEQFKIgIiICKFKAiIgkFHEWsNFCg9lFk"
    "pLY25I3x0seUWc8g9rnb6DVZ3shpaXK3zPebueSST7dVlrQxxY0DyRxtHlN8x5/j+q9QMbUvMzh5LkADYd/Url326dOfrjI6nMsg"
    "bHG7yxsaLZupPVaEdw4Niab2vrurupi+ImcHNIjh3/RoWjCwiZ0gAAtYKZ3dK3pW8CQHrYL22Jwtdqtso00FgmRu5FyrfbyR5Yq9"
    "sZGtgFPyNAsB3ViLWsGgei8ljP5Qo+3kecV5fK+zWDQdQgp3uJdJmNt1ZA22ACggOBa7UEWU/ash5xXfYMHzNaL8ysTqina6wzPA"
    "5gL1U0bmODiCGEmxWq2IhxB5LPUWWFK5sxFmWvrqtxrWt2ABWHDgzhuy38o0PUrZWvHjPbPO0RQi3ZpQIiAiIgIiIClQpQEREBER"
    "AREQEREBERBCKUAQFLGOebNbc9AvbI3OeGZCSfujQldDg+Ay1T45mNcTm80c143N7hw09CbKuWUiZLXPNikcAWtLr7W1W5T4PXVH"
    "yQHey+nx4Jh2GQh9U10s8pzSRMAG4tr/AGUOaJM0FLTAlu8IkEXDA6kOP0Nlheb9NpxftXeHfDXwFNDW1waaqoa5gINwxo216na/"
    "Qd10WAZ6nxNFh7A4NzFjQQbOANrglZP4vTUkENJUxRzOs0AgElrt7dLi+/5rrMAgpXV1DVtjYxmHwTTANFr2ANvwXl82WU3lXs8M"
    "x+3rFx/ic8TFq+oaRZ1RKGa8mZWj/wDxXy7xxScDHpaljA2GuaKmO23m+YezgV1GJ17xURPkddwa6Qi+l3a7ddVlrsLi8S4Y3DmV"
    "DKbEKNznUrptGStNrsJ5X0seRXL9Jl/03JM8vV6rf67g+5w6x9x8y2V34Or/AIHxFQyOrnUED5WsqJhsIyfNccx/5WjiWGV+FVb6"
    "PEqSSlqGbxyCxt1HIjuNFrRt4j+GwFzzs1oufoF9HljjyYWXuV81Lcct/p+ha/HKrCTD9sHU0Dg5hAvxAdgTyGt9N1xlZ/1BfTYu"
    "2oqYWysdZkkYAL+He+h5de+y2ImVtRJBX1nGdUQYe2Qxlha0uygWczYO1NlytN4B8RYtUT18gpqKnkeXukll8sYPIkaX7Akr5j6b"
    "g4vLXLl1Hsc2WXjPCbtUnjCuw7EfEVbW4XA6GlleC0OFi421dblc3NlTLNWwfC1c9NxY5uE8s4kZu19ja4vyWIL6nCTHGSPGy3bd"
    "iKUKshClECAiIgckREEqFKhAREQFClEFnQY1W0gyZhPHzZJr+O6tqPEKWVxfTS/DPOroJflPoR+mq5ZAufk+nwz79VthzZYu3lkk"
    "DBKIw+N/zAEH3B2K03Rtdd1NKBrrG4be3Jc5TVlTSn7GZzRe5buD7Kxp8bBGWspmv6Pj0I9lx5fS54/x7dWP1GN99LBtSxpy1IdA"
    "8feGrT+yy8WZjSYpA9jtfLsVrR1uGzPDfiDGDylaQPqtwUDRHxaaUFp5xOuPcLnywuPuNZlMvVZaaanmiDJmWI5W1WnVwxMmPDPl"
    "fr6H9F4lhqWmxs70Xo8UsPnv1Dx+qqszwTztDMzhIwaE31AW0+YPaG3DwNvRVTZpInEGK4P8pWdkjJflJa4HYiyhKJo4/kc3y3uN"
    "NisslOOAMrmm4zC3vofxXsPu45gL7kEbrKI2kh7G2sLd02aeaV8zqWSmkeX8I3a7mWb/AFF14qTmpXyvtxIS0tI1uLc+x1HuFmB4"
    "Tg8MOUgtIv2stOeMhgYzNpcE9RdWmSumpXRsD8sZIMjOJFpfNzsP2WCjj+Jo3z05JliF3xB1jYcx2WWdpsxp8obbIb6ggLzSujiq"
    "X1UZyniN1YdiQQVrL0zq8weuiniFHVNbI2+ZjZm3IPMXFtPcHvyW5/qKWaeNj5IbtPlkPFYOY31tbT9dFiw2OJz43GNhLTZ+UfKT"
    "26EahWVfBPQH7OIzMA0A1ztP8t9j0VbVtOVr6j4TJUuh8kzy15YbC9tCFQ1FfLI64kddtw140Nj6LssfhgqvCc07bNk4oeGgW8wv"
    "f6i59V8/Xd9Pjjcd6cnNlZdJuSSSSSpUKV2OZKKFIQEREBSoRAKIiAiIgIiICIiCEREBERAUqEsglERAREQEREBECICaInJA90RE"
    "BERAREQQpREBE90QFKhEG5BK6V1PTsABJLDfTfZWVK4NeKeOPI5jdXEaA81RAkEEGxBuD0V/NVw1lPxYQI6lzQx4aba9f7+nRc3J"
    "j43bfjvlNNCtliI4MDCY2nM+Q8yTpc+gv7quzZ4o5Ni9uo9F9Bwqiw7EcPGGPiEVaxoEEjG24nrc2B5G+t1xGK0U+H1slLPG9j2E"
    "6PCYfyic501EUIulzilEQFKhSgyRPjymKZmeM/UHqFo1NIzz5QXR/wAzdx7LZK9McWuu3RZZ8cvc9tMc9dVX0spo3EZeLE75m33H"
    "Ud1ZPY3htnhdxIH/ACvHI9D0K8zU0U93QtDJDqY+Tu47rHRSyUcjgGhzH6SRP+V46HoehWWOVwuq0yxmU3ElFsTwAxGqpcz6e9nA"
    "/NEejv0OxWuumWX057NexEUqQUqEQERSghERBKFQiCVClQgKVClAREQEUKUBZImF5Ni1oHN7g0fivAC3qKKCR5DqarlDdzGAbe39"
    "1FFrg+HSTSuhmcI8wFsjS7NfbX5Xey+l01JR4Ph8QZCW1WTzPyhpaOZ1cbD3AVV4Ww/gUkdQ5z+DGC5oa18bQN9QXXJvzsR3XnEp"
    "q+X/AFM0EThNIC0O84LRewN+psuTky3dOrjx1NtiYfFSkMe5heRnmke42YdRoLDXsPda1ZiWH4Ww0dBwS/PYsaCC3TU+vrdZK4vp"
    "qOCnoXCWoqSTxM2Z5toXHkSToBoBoFSOrqSmkdFhOD1GJzQOLaqrY5ojz825y0lx76DoFGviLb+WxRNqMSqxxnu4MZDrGxfcbDT8"
    "F9JwCqZT1VM2oGSmmhdTv1tYO39Oa+dYHiLsQimbw2Uwjfw5IS5pfqLg+Vo72POxXTw1M1XhOZ1nSRlzSS3zAjn21H4rl+p4/PCx"
    "2/TZflr4cf4owp2C4/Jhde4Etc4Nlto+MtGRw9R+qYZicEEUbJ2NkayQxu11HQg8l9F8VeGaXxdguGzfGfBVUDPsKp7C9ljvE+2o"
    "F9QeVyuEqP8Apl4xgZK+ngpMQaX3ApKxjnHvldYrgxzxynjl7/T1ceWT+SzqK2jxGD+H4lTsxGhiAkjdM7K6G52DxYi+1ua6jw/R"
    "1E0NsEwynoqRhAdJDEImAcxnOpP1VVgnhfD/AAxRMrfFZZW4q83gwuJ4exnQyEaOPbYd16x7H8SqacyVVX8NTNFmwxaNA6ABc+U3"
    "+PHuz/eoTDDK+Uk/1aV9TguDPqZ6mrdi1ZM4OfETaBpAsBl3d6k+y+YeOvGuI4m40Yl4bALZI/K1g6ADZeMTqyyllqpG5Gi5Y07k"
    "8rriJHOe9z3nM5xuSeZXb9D9F5Z/c5e9f+zz/ruXHhx+3x+77v8ATypUKV9C8FKKFKAiBEBERARFCCUUIglEUIJREQEREBQpSxQA"
    "LroaGsiofDl5jaJ87ieTnGw+Xr6rSpsOjgpW1+JBwieLw04Nnzd/6Wd+fLqq2smkr6hrpBmAGWOJgs1o5ADkFzc2WNni6OLGy+S3"
    "nxGVrr0tYTE8DLmOYddLrPTV9YWiSYRNjAzPeWWVB8PHC68lnvBuGN+ULLVVU1QfObN5MbsufH6e5f41y5pj/q2nxmEyuaaRr2A2"
    "DgbX7qYsYo72fTvb3BVAi6P+m4/0w+/n+18/GYQfLCXC3Wx/ZZYsep2tN4HB3Q/uP2XO2UJ/03H+j7+f7XsmNsObhMfGP5SbgrWm"
    "xWWVouLOGlwqtSrzg456it5c78th9TI5uXMbXvqdj2VvgbacUEkkzwGsmbcdzsfbVUCssHpaiucaOHUSuFweqjlxngnjyvk+g+G4"
    "6Z9cY2ub8UMzSz/3GjW3qNx7qzxhzDFLA1zmzxtEjWu0JA10/P6rnsUpxgjIo4yz+Jwua/jMuS0jYdb8lV41irvhGzTuDaxpe1kb"
    "XXyg6H21K4bxXc07Jn1dtTxPi7KinfS01hH8U91x94AAX+pK5cKdxqll6WGEwmo4Msrld0UopV1REUoIRSoQEUqEBERAREQEREBE"
    "RAREQQUUoghSoUoIUqApQQilEBQpRAREQEREBERAREQESyICIiAiIgIiICAlpuDY9kRB1GE1/wAVTktNq2AZwL6vA+8O9txzHcBd"
    "VitKzxlgfxUdv4rRs87W7ysA/Ej8R6L5fDLJDMyaJ5Y9jszXDkV2uC4vJBNFjGH2iLXgTxNP+27qP6T+Gy5csfC9enVhl5zV9uJm"
    "jdFK6N17grwvoPjzA6erhb4jwpnDpZ7caO3+3IRrb+km9iV8/Ohsd1vhluMM8fGiIiuoeiIpQQpCKEHq6z3jqRllIbNs2Q7Hsf3W"
    "uirlhMpqrY5XG9N+grp8N4sYjYyV3lcXsDgW9CDu1RNSR1ET6mjy3b5pKcbsHVvVv4hYGPbK1sM50HyP5t/ss2GulwurzyNNic0T"
    "xu3qW9CuaXLjuq3/ABzm2ii6Gspo8UlaadsEdUT5nt8kclxcA8g5UdVBNS1D6eojMcsZs5p5LpxymTDLGxiRLJZWVSihEEqFKhBK"
    "IiCEUogIiICKCgQSpXle2Bz3BrRcnYBBkbEbtMxMUbhcOIvf0XT+H8OpnObK+OpljyF3DJF3X0GlrC50A1J321WlhFPVQus74HhE"
    "hz2VBa7Qcza9vUr6D4UnwhjbGJmISzOP2zoWxsz72bYa7bnWw5BY55ajTDHdbGJNpKakbTGnlikIDphHJmN7aAuO/v8ATkqtk7pK"
    "xkkrmtbC8MEQb8pyk5STqSALknY2HZbfiGaWbFHMgvE0szE0zbOcBvY/r+yp52y04fA+NjIgfKHHS5Hm13I6k7kfTlx7dOXTDXYh"
    "I6tr5IHHiRwZYzpo4tNve9l88bi2PU1IKCiqqinpzlcRE4tuQb6nsdfULoKvO2ukbGCWyeQADccj+Svmsp2GJ9RHRma2sslEJH3/"
    "ACd6nXqrS2dq2S9NLwfFWUcTq2rOd1Y+NxzaucxuYl3YEusDzsu78J1BqmVIGbzSuaARfS+5K5RlLVVUj5GcUu1dJLIfM63bYDbT"
    "0XbeHaaGhFNA1r3tZGHkuaQb/lt6lUzvXbfi6ymmhiVbiNPLBhOGzvY97C57mOJs3NZo0PZe6bB6qnaySatmMklz5nkXW3jcbKPE"
    "GVdO8P8ALd7M1r3OgGmh7k+y36N75+LUTNe+KzcgIIB1vb0G57C64s+LCzdm3rYc2V6Y48MgoqZ1dUSCaR7srS51zfkNdfZcZVTn"
    "Fa6zWuFNCfY25/5zKsvG9dLI6DD4HfbyauAZa7D0HIa6D1JWfDqeLD6aGKWOz2gySAm22jRb/kb+yrJJ1PS9yvtwvjNskVPFGQWh"
    "0lrDYWG34/muRXV+N5PNTRNfezcz29CSSD+a5Vex9PNccfO/VZeXLahSoUrocwpRAgKfVQiAiIgKFKhAREQET1RBKIiAiLaw6hqs"
    "Rqm0tHC6aV2tmjYdT0CDWaCSAASSbAAXJK6elwiPCIG1mKxtdWEZoqSQXbH0dIOZ6M+vRW7IsM8IQtkjmirsSkj1qWNNoCfusvse"
    "rt+llyVRUTYhnlqZC2AOOt978h6rl5OW3rF1cfFJ3kx1M9RidTLLJKX3PnmkOiwOljiaY6YWH3pD8zv2XmebOAxgyRN2aP1WFTx8"
    "Ou8lOTl31ilFCldLBCKVCAiIgIVKWQGAueGgXJNgvp/hfDoPD+DHHqgWqXjLSh2/d9vXQf2VH/08wKGvqpK2uiJpKdpe91yA0D05"
    "nYK48V4rBidfLJ/tYTQxghrTvpZsY7nb6lcnLnu6jq4sNTdcxitbM3/XzPJqai/BaT8o5v8A2+q5tzi43cS49SVnrquWtqn1EtgX"
    "bNGzRyA7Ba6348PGd+2PJn5X+hEUrRmIinmghSihAREQNUUoghFKIIREQEREBERAREQFClEEKVClAREQEUqEBCieyAiIgIERAREQ"
    "E5KUQEREEIpRBCIlkBERAUKSoQFuYVXOoKoShvEjcMksZ2ew7j9u600KiyWaqZbLuPpXh3FWUFYaeo/1eE4hGGEOGj2HQejgdOxC"
    "5zxt4dbguIO+HnFRTSeaKRoNnNPfY22PcKvwSszNOGzPyMkdmhef/Tk/Y7H2K7jw6047h7vC1dZlRHKX080h1hNtWd7nl7rl7wy0"
    "6us8dvmBTkrDG8NlwyvlppGua5ji0hwsWlaC6pdzblssuqIiKUChemMc97Y2NLnuNmtG5Ks3UlBSNtVzyVE33o6ewa3sXnc+ircp"
    "j7TMbfSrRXtDQYdXPDYnTQW1dnNwB1JWOXDIy0ljZIzc2DTnuBubaFV+5it4ZKdb9DI2aF9LNY3+S/L06FezhbmymMyuD+hhNhpf"
    "U8ipZQOaziOEjQBduZuUuNtLKudxs0thMpWekingPAEpZHORmcNAGjcgnbuei2RJS1Rbh7aZtSyUkx1jwY9ty2wufdaMdPeUSTtL"
    "ostycxIceWh2W1RtZlFJWukbC+4iayQNDP3Hr3WMraqapppKeQseWO6OY4Oa70IWAq9kqXRR/wAOnjb9m7SGZuuXqD3+i8/wqmqH"
    "caOoFMx5sIXC59jex62W+PJL7YXjvwo05K2nwWeMuLZ4CwEDM9xj323CkeH64yZOLTWtfNxdLc+V1fyx/avjl+lQoVzJgYFIKhmI"
    "097gOZIchaCbX56eq0qnDp4WGRj4aiNu7oH5reo3SZSlxsagUrzupVlUooUoCIiCEUpZBAU+ql7HMLQ4WzAOF+hUiN/E4eU5r2t3"
    "QbdDTRvDTVSvgps2Y7NDvTmT6D3C+k+E6uiGIRRxUPEqGsdFD5i7hjQuAHLkCe1l83o4mPeJZnxZWEEl4Lnu7ALuPDVbS0rrwSzC"
    "epvdz2WL2g3db+VpOl+evIFY8k6a4Xt0U8M0OKS1krTndHcX0bFG03Lz7jQcyPS/MYxWwinPD8xlaHfzBttAPzv7lXla51UY5Y6l"
    "oimcBK5wJu22gHbY9NAuIxaQcFzBITbM1ptYuFvN9fy91yR01OAQPmq3Sk542XDAbkhq7Knpad7c0jmAMZdrSC78On+aqhweUR08"
    "UeUND2tvYXIG/v1+izYhPNHG1zXuazfLb+r8eV7q9uujHHfa+piYv9THH9mDmLR94X53vpf+1zqFXU8WSQROc2RwAIDtfKA4j1Ia"
    "VW4PWMdHUZ58hubi25OgPcgZrchqei1cYiLzOGHUvGXJtfQH8CVlb22wm5p0c8zMVo2VGUG0rS1o8zjr8o6lXnxLmU7oPI1kVmFj"
    "XaG/3c3S+5529Fx2BxzwkAPcxoBfoNdtfyW5juLRU1O6JrOK6xYNLAEggO/N30XNb3qO/Gam6rcN/wDuHiWsrnAsdFYXkddrMoAL"
    "reovbrbdXOIzwvjmbEw5h9g0k6kDU+6qsMeyOkMoJdI9xllLzrI46ge55nv743x1VPSSVVM5swMZeARc5szrOLfX66qZju6Vzz1L"
    "XDeIKk1WIvcXh4GjXAWBHI/RViz1szZ6qSVsZjzm5Z0PNYF7OM1NPn8ru7ERFZApUJdBKIiCUUIgFQpUICKRqQBe52Ct6Xw3jlVJ"
    "FHHhdQ0y3yGRhYDpfc9kt0SbU6KzqsCxWmlMb6N8hF9YhnGm+2y1BQ1zgxzaKoLXmzSInEOPbTVRuVOq1wpsraHw3jcjWvFBI1ri"
    "NXkNt3IJuAr+n8K0OFzOOP1rSQzywxfznYON9j7Ktzxi0wyqi8NYK/FqpxlbOyjhGaaWKPMf+IvpcrtautpcEw+anwFrhQyNDZyW"
    "gS5+d76g9jusFHXsniZBQRsw+Ki+0kbGHOYQDpcagne50XO4liXGqpfhmhsmocGgkPBN76/l11C5s8rm6MMZg0ZA6YiSoeXsa9zs"
    "ttDtb67qvqJnTO1NmjYBbUzpZpWQg+V7b3a23pe+q9xYRNK1roqime0gEkyhuT/kDqFbimM7qvL5XqKyyK2ZgdQZWRyVFLGXuyt+"
    "1zXPayzHBqRtOyZ+IFjT8xcwbdcoN/qt/PH9sfDL9KJFayUeF3yx1dUD/O6EW+l7rSqqR9PlcXtkid8sjDof2PYpM8b1Ki4ZT3Gu"
    "iIrqiIiCVY4Hhk2K4hFSxNcQ9wDi1tyAtGCGWeVsMMbpJHGwa0XX2PwphMHhrw7PjLZy+qa0lscsWW52LxzsNh3WXJn4zU9tePDy"
    "u76YfFEsGCYPB4dwwh1S5zRIWaZpCNuwaPxuvmmN1TcsWG0780FPq9w/9STm722Hv1Vxi1dwqefFJX3rawmKnab3Yy3mf77Lkb3W"
    "XDhu+Va82ep4wRE5LqcopUIglETkgKURBHNFKWQESyIChSiCEREBSoRBKhSoQAiIgIiICIiAiIEBSiICIiAiIgKFKIIREQSiIgIi"
    "ICKE9EEoiIIREQEUta57g1rS5zjYAC5JXRU/g/EnRtkrKmhw0O+VlXUBrz/27hRbJ7TJb6c4i6tvgfGHzsjp3U9W17XOD6eUPFm7"
    "7eoVJW4VXUpdxIHFrXZSQOfS291HlE+NVwC+gYXnlw6hx2GbJPARFMbgZnG4Yet9LE9LLg5IJmsbI6J7Wu2cWkArovCL8So3TSCm"
    "e+nIAN7CxPTNpqOvZZ8mrNr8e96dr4mo/jaGJmHUIdVsGWaZzgeM4DznmXa+g9V8tqoGwtzcaIuvZ0YeC5vrZfQ4aidz6aHEYn0+"
    "FZsvwjXEyTZuTi3Uno0adStbE8GidUfBxYczCmRxHhGsjDuIOjnN0B+pWcys7jXLGWafPUV1imATUc3ChzSkDzaAC/QHZ3sqRwsb"
    "HQromUy9Oa42e2emmbAXv1z5bNPS+/4LC+S+5uvKJqb2butN/CcSZRCZr2W4liHW2IWSrxwty8Il5adLjl0Vdp0UFoPJUvHLd7Xn"
    "JZNLKnxunL2yTtkBJOZjSQOyyVHiCnjkaaeHTLazvNY9VUcNvROGzoq/Zn7W+7f0VGKyyh7STlcb+6usHqY682LmNljjBIeNHW03"
    "/wA5KkMTOi8iLI8PjcWOHMJeKa6Jy3fbqpaSGqDmSCSYMfaFpf581hcB2w9OawSYbWwvb8LLHLGQbxz233dY7EC2+io4KmsgmbI2"
    "XM1rw4sdsSrGixlxqi2oYI437uadd7/os7jlPcaTLGrRstXRwsdVwEULHG5YS6PMbb9Nljj/AIfiFiHtjMhtZjnR5Qd7Aaey2cax"
    "Rj4KR8s4np2MLXxkm9yfmNtzbRVOI0UlLSQYrhVRnopX5XMOpjfvY9Qdx7qs3fS1sntY0+GxPdO6mqJJI8paxsmVxfc2ANrWuslH"
    "4Za2CWpGIVDPhohI95DTa+gAbfXXuucmxOp+HZFwwMu5HNbtDjTGtcyS+SRmR7Hcx0Sy4+4S45eq9V+C18YdUspc0W7nREOA9hsq"
    "e91vQYjLS1xloZnta0+Uh1iO1+furDGW0uI0bcWpo2QVDSG1UTBZpJ2eBy6Eei6Mcrqbc+WM70oQiFFqzSigL022YXFxfZBLMoc0"
    "vaXNvqAbXHqt92GmSFtTSOM0Lr3b99n/ACA5d9l5dBQ1BvSzOpZC6wjqDdluzxt7j3VthGG1LxLHHLTylgL2PY5xMbxpys4X5+gO"
    "tlS1aRq0VMa+jMDm8V8JvG7MAWg8teV/oT3UVFDLGaeoN+G5wbxW2OVw/mt6b/quwwHDjV10RrqJ1HX6kStddtQOo697XPXt1EGC"
    "ObTjPHDVg3bKC1rHOHI2GhP4HlZZXk1Wkw2+Wuw+phrGcWnDbm22ZpJ+VwA3B0P17LrPDmGvzyTiVlTVhuVz3t0A2t3A10Hptouj"
    "qsJpKNraWMNMLT5IzplO9mHlr936WVdUVtNRPf8AYZZG6kZQS48zqOemv9lnly7i849LDFIWmjhs5rixpFmDR300XzsQx1RkjcQX"
    "mN5Dh5QLuJtfvY6+g6rtjjb5XmMQgtGr3X0YTs0uO55qlnhhNV8RTm3Fs3NluLbG34/4VjOq1+FBhVZ8LWCieSHQuJIf8t8pP0uT"
    "7BdRXsbWUjKiF5MczAGEC1gRcDtz/FcpitOZCJ3NPGdKbAaOZfb9FteG+CzDpGTYlK0jy5I/L97yi50Nz00Guu6Z4+XcX48/HqrT"
    "AMJqJaqQzPa6MPGUsAddoNyT25e63ZIphNU/Y5sulrWttcjv+6yQY1FBFejjM75IX2kfsS0EDQW1JBPuFXVlZWvdJMZmsaGmQMBu"
    "5rMw39wB7LK7+XRhcZ6bf8Wax0jowCbEOc0Wy65R+A/EKmxOo+NqZJZ3GJhIdZ1yAT5RoN9vwVrh7WzvY22eNwBYGMIz9/0ufZaO"
    "LQcHGpKThOEUbmkgauOg/K9rKknbot6WeFwfZiZ5cI2McWAjU/zOPc6D/wALbroA7CXse5rJTRNs17DoLXym317XW/hXCkpAXsc1"
    "gZ5g4ahoOuvfYKxjFpWCZ7C7KyWSNwtpILaHlrbRTLrKVGc3jY+ET3M7yX8Qk3zXvdeV3WPeE+DidS5sBDHXdEIgbOB2AGUC9yOd"
    "u65CvpxBI4NbZjDkuTckjn05HZetjlK8G42NRQp1KzUkTZ6mKB8zIGyODTJJfK3ubaq9uu1WBF0Pinw5Jgz45qec1uHTWEdUG2Bd"
    "bUEcudv3XPquOUym4nLG43VQpUIrISihEEoNUF7gAXJ2A5rpuLReHoWxRMZPizh9rM4BwgP8jBtcc3ddAq3LSZNvfhzCcQnOXDYW"
    "x1ZjL31Exy5B/LGNyeZtqrPDMMxqBtTKMQhfPYnjGVwyDmACL3PXoq/CsQLI3YjNiEj6lzXMY18h+zvoT6kKmqMXfDMYhNJI03zE"
    "OI9lx5ZXK/268ZMZv4dhSwYpFCficYpo4necta0vztvq4EgX1W3Pi9FS1L55cQnqsjhdhc0DUEX8lrEdLr5y/GZmTktje5hYW73O"
    "vqugke3C46YVEefFjlk4dwBAdwLc38+yizL5WmWPwtZsfxl8WShw2ZkAdljfHARmv924Gt+91VyYRXTQfE4tWCkpmOJLGniPP9Nh"
    "cNPr9FuY/i1YGQ1M9YGT8FpmdC7d29wPW3vfquYfiotK6DO5zrAF1973v0USb/tNsnt0ddURRUnweGxNhpi8BwLic5I0cSde/wCy"
    "5yrxCKCT4dgzcKQkuJsTotKaprJ3l7pC3Mbm3WywcAHVxuepW2PFb/JjlyydYrGPEabLd+UzPsA8aFv9lvvq6SKmtHVusbANc0G2"
    "qoDTs5i6kQxj7oVvs/qq/e/cWkuOcMyRwvc9pd5XO5Hqs8eK02rpfPcah3Prfqqbht6BSGNGwCXh/snNf0kzNJJFws8U44UkUhJD"
    "xcHoRstfL2U7La4ysZlYbqLodVA10VkJWSCMzTRwttme4NFzYLPh+H1NfNwaZmd1rnWwHqV9A8J+EhTZaqqqYqepNywzwh7HW3DD"
    "ffrsVnnyTHr5aYcdy7+Gx4F8OmCSSSmlpa7QOmc2T5WjldurR6hW3iGZ2NYnSUkIdDT3dFNG2xcxgbdzfpsee6irpm/wiCsfh82F"
    "1AJEeJQv+YnYuI1yk9QQuaq63ERRPY6lpnVMmjKhhykuOmreR68lyd/Lrmp1HIeJqltVjVSWWEMTzHE1uwaNNFVrcdhmJxuPFopg"
    "bkFxbpcGx19VtQeH8YnqRTR0MglJsGusL+nX2XXjcZNbcdmVu9KpQu0Z/wBP8UdQ09a+ogihlfkL5TlDOpPOw9FrVPhbD4zw4vE1"
    "G+bo6J7WE/8AKynzx/Z4ZfpyiLbxPD6vDZxDVxhpcLse0hzHjq1w0IWorqClQpCCURQglERBKhEQFClEBQFKIIREQEREBERARSiC"
    "EUqEE2RTZQgIiICIiAiIgIoRAREQFKIgIiIIREQSihSghSilBbYXUR4ZRurm61kriyE842jcjoSdL8gO60ZcQqXuLzL5ibk739zu"
    "tZxLgASSBtrsvOUdFTwlu72v5WTUfQfC+KNpcCjrGVQZWOkeJLN5DQCw7a+623eJIYZmU1Y6CWMvc8Pnja8gu1JB5Ov/AJovmjC9"
    "gIje5gO4B0KxTQ8b/ce59trlY/ay31emv3cdeu32Gjr8KrXTzcPDaVzHcIPEJkcQANgTYC3P1VZiHiGnjp30EUUDMjs5BZpJYWFu"
    "xA9RfsvmcJngJMM72331vf6rHUCec/aSucovHmn7uH6fRMHx2grcWjp2FtJMIwYpZPNwy25Oh9tegVzjOGx4thPxDJOFV05AqJpZ"
    "iXuduHamxB6b9F8cbA9js7HEOGzgdV3eG+MYmxUhqBwpqVps8bhwGh7jT2uq3G4LY5zJv4V4mfA12E40wSRNl1yeVzW2t9mSNOS2"
    "Kvw/hlU1seGZa58gEjo5rRSNBJFm63cedwfYrZnw7CMfgZxDEyeZrpTPJI7KDYG5tqxxJ/46KjqvDWMYYQ4hkzct2OLsrrcr8io3"
    "Z2tqemWr8P4VHHGJ6SroH5Tf72YggGw3ta+45LBJh3hJpY742oDQLFoYSS6/S/S+t/ZZsN8TVcNU+KrhjeQADFVsuSALAgnb2KtX"
    "VPh7FGxtqcOLeIcsrmlj7Dfy32OnM7KfO/tHhP0pKmk8NzYZT1EEU3EuTKyGwIbbS199d7qklpMPmJFFUSRu5MnIIP8A3Db3XZR+"
    "GvDNNHJKMSqI4b6RC4LhYnTUgchvzTHfBWC02GfG0mIhr3SiGMGQgNJF7uLr+XT3Vscsp8q5YS+o+dyMcx5Y4FrmmxB5LyujrPC2"
    "NCkNZFFHXQxt88lK8SWHUgahc6QQumXcc1mqhEUKUBUEA7i6lEGMxj2Vjh9UYsNrqNxvHK0OAJ2cCLfqtJQoslTtJN0DRzCtvC+C"
    "z49i8dBEcjLF80th9mwbu19h7rDjtC3DMQkpo5HTQ/NFM5mTO07Gyjzx8vH5T43x8vhX2A2XuOV8bJGA+WQWIWPNZdJ4SwKmxSOo"
    "xLEqoU2G0b2tkFyHTOOzGnYabnkozymM3TGXK6jm+aeytcaoT/FKv+G4dUxUYkPCbldJZv8AytqowzAMWxCpZDHRTRNdq6aaNzI2"
    "N5ucSNk88dbPG700aKlqK2qjpaWJ000hs1jdytzFsKfhhhbLU08r5GkubDJmMbhu0/uNFdVU1Lg8L8OwOOWeaZpZNXOiOaQc2sHJ"
    "vbnz6LRg8M4vWPEtRTywxO3lksLexI0Wf3Lbv1P/AMtPCSa91W01I6R4jkEzS7k2HN+y7LBMKxM/D1FBUiZ7AWuaYMpcBtckXBtv"
    "5hfTVTg/hGe9pJ4zFe54UxkzN6kC1vTZdfheBvjGWHFnVLWuJy5Awt6Cw2t/nVUy5sfirY8WXzFrRZ6mkYeDJR1As51yLEj/AJXH"
    "5+q91GKwMqmRS/fBBOXQnta9/ZaddiVRD/p2ROq9AMuQC56k8vqsAqYooA+SSWGSUEiKAiQ6bkO0A9Llc1u3RrRUyGobLBUhrWE2"
    "a9z7Zulr6E9jY9CubxYT2DGf6h7SbwyA3t1aTqPRZMQxaB9ZGKWqrZS7ygOaJHW7i407XK6fA6KomYx054sW7XVkNi0dG3s4a9SQ"
    "q+j24J2HvZny0kjS9ocxjjYnsB17cxsVgnxR1EOFJTzyPLW2GSwaDzyjUW1AHI3v37uXDKOprHUwijjqCXOLC3y252daxN+Wi16r"
    "BuNI1k0TC9gyNAN2uHMb5hf/AMFT5bLi4yoMbZHsDD5InyZoxmJvqQOhAOx117BVj6uAM4bL5mvzSOaMzjYElrQdNBe5Pey+hVHh"
    "2nij+MhZG8MDWl3ELzYaWLrcr8xe2h025/EPDlOWPkc6WIiXyTltgD93MQSD0zcxodVfcV056XFpxFKwSCCOcNDoI/5b38x5fnry"
    "CywVpEkHGBmLQeJkivmBFsnS23+Ba+L+G6qmfM+BoDGPzSEXOUOtr6NWlwn0DZ/i6R+aKYxvkaBJltpfXqdlFm1sbqu1wrE3B0NN"
    "IJZ53nRoJaSb668tLDTlfZXviSmpag0uJwZH8S0b8mrc3Ih31F9tFw9PM+CnaYJ5JPLeSKru0xt5gAXIJHO+l9l9I8GVFNiuFTUb"
    "8sQ0yZRYi3y2JJvZc+X43bvwsymmrhjMkErCHZnsbG29yLFw16FXJcw4rLHJCx7ZGRxPLh/Mz5Rrpy1626LRoo445xEWBpbPZ7Q6"
    "wBHb6le6yfh1FXYBwD2OfIeViBb8bKZ3U5XU7bFTCzE8NfCTHLNETdtwQ4jk4OGh9RcdSvn/AIr8M4pJLnocMlqI8ur42AhnXXc+"
    "2gXbmR8s8VQ98UMsjGyMdrlkPRx0sTrY7bg6rZxMT1hcKOtfC6M5ZYRYebvcEhb4Z5Y+nBycctfHIPD00wfCHmCvYCfhaiMx5wP5"
    "XnQnsbdlTz088D3Nnp5Yi02cHsIsvoeI4h4tbUyRxmKojabO4kZaN9hmN/rZS+HH6umGIQcegewhkkM5tBJ/xdew9CtZz5S9sbwz"
    "XTkcDx51PE7Da5gq8MnIEkbifL3B5EdV4x7BDh5ZVUshqcOn/wBme2o/pd0P5rpK2hne5j5fDVPM1u8oc1uv/JhF/dYKXGThrXUc"
    "mCSsw6S7J2PBkjIPck26i2yTkkvljC8ds8cq4h1m7kBWvhimwmtxWOnxeqmpqd1gHwtBJNxob7C19V02KU1ZSywy4NhlHVUk5yRO"
    "ZA3Ox1vleOvQ8/wVRiGM49TsMFVA+nA8pa+IgfitPuZck1jP/LP7cwv5X/w0vFOFtwjHauig4rqZj/sZJRYvaQCDcaHff8lUruaW"
    "pqPFPhaXDQ//AF9ERLHEALStA+Uc72vb6dFwxOq04srZrL3FOTGS7x9VmpZhDPHNa5jOYDvy/FYJMz3ue4kucbk9VKBaa72z38PG"
    "X1+q9NA6Beg0m9gTYXNhyUWUjawrgNxKmknAMcb85adjl1t9QtatmmrKySrme4yyPL731BJuvKKuu9p31ocXyf7kjn/8ipAA2CIp"
    "kk9Itt9pUXRFIlFCXQegrDC8Lkrg6R0raemjPnmeLgHoBzPZV7Wuc4NY0ucdA0C5JXT/AP03jLqSB1dwcNpQBljnlDXEczlPMqmV"
    "snS2M2zYfh/huokbS07a6pnaQXyySMbG0X1JA1A97q2xTC/Bk8k7Iop6MMYCxzXAucb/AJHuDZb7fCXhylp4JYMVky1cTSXCazmX"
    "F2lwtY68lkpME8H0koq6qtkqXxxtc0SAvFyNW5SA12vXRcmWeW/brxwmvShiwPwlK5scVfWOeALtazzPJOump0HRXo8JYPx2PpcG"
    "ORsYcH1MvlI/mIvbbqfZYpsawTDgXYZhVPC92pMwygG3QDUdN1UVPiKuxdooKdxqJ3kmOKIZcv8AVbYAXVbnf2tMMZ8OkNdhOFs+"
    "JgLXVLGZo2xtDIQQbWIHzabW/FVMVTiPjDEnyOp3GjjmDi5twJLaBotuep3totXDvClVU10U+OzxRU2YMec5eAf6yNh2H1V5W41T"
    "4PS/D0bxTxsjcD53EEAaZAfl1s6+/JV2tp6xzEaeib8LG9ggjaTO9hflkb95rg4nzD9VymH+I6eWSmfUxtexhBeXG1+QAtroPxXO"
    "4/jcuKshiiZw42Al9vvOO6pRTuJuXEehW2PFlZv0xy5ZLqdvrTfEEVLQceKtAdLUB/BliD7XuOf9O4PRYq/xw6nqOFHW580bR5GN"
    "YSRewtbQbbL5jw3uAzyvdba7io+HZe5uSrThy+areafEfTKHG2fDWqpBI6VhD3OdoAfmPZfPp6uR8z3NqJHtzHKS7cX0/BYMuli5"
    "xHQuQNA2Cvx8Xj/LtTk5fL10tYK4VOHy4fUuBABkhcfuuH77HqqpLDopWuOPj6ZXLftCIishKhEQFKKEEoiICIiAiIghFKIIRSoQ"
    "EREEoiICIiCUUXRAREQEUKUBERBCaqVCApREBERAUIiAiKUEKURAQoiAiIgKFKIIsllKIIsF5fGxwsQvaINjD8TxDDZoZKeUkRaA"
    "X+709F3Xg/xK40/xL5o4qmLOxrXi4BINnW63N7r56QobmY7MxxYeoNljlxfOPVa48tnWXp2VVg9P4uo56iiLosao2OMsfELuMG6k"
    "jvzt01HMLjKd9XTMexspLXEEhx5jY+qs/DOJ1GC43T4hBIQ4SAyXPzC/NYcZEYxesEQDYjM4saOQJvb8UmE9ZFyv8oxxYxiEFXDO"
    "QyRsWhY5t8w7q/i8R0UtLLDUsc5so80btt7i3Sy5hRYKLw4310nHmynvtY0OOVNDW/FUMj4i1xLHNOV4HqP1Vnjs1LjNEMYp4mQV"
    "bTlq42Nytf0eByPUDTmubyjos1PM+FsjWm7ZG5XBX8Nd4qeW+smIooKLRRKIlkBFNuqzUdNU1kvCpKeWofexEbS63r090vQtPBVX"
    "8H4pw2Vz3NZx2tdbmDpb3Wbx1YeJ6uLVoY7K1h2YNrDsvWF4U/D8doHVdTTslZUMIha/O42PbQW7lXmMx4gzxdiFUxtLTWe0Oqpm"
    "hxZfUZGnW5HMfVcmWeM5PKfp044W8fjf2osA8HYvi9QwGL4GlLXOdVVLS1rQBckDd3srzHKKStgiw2gqKXDMKpY7RiaUh0h5vIAv"
    "dx1JP5K1rJKygwOUwzVOI1+ItLs8xylsQNhYfdBOvU6LQoPCsD3CbHKqCjjsbxuOeQ97E3v3P0XPnzXK7vqN8OKSde2jhmAVDyY6"
    "bxLUPEbM0j4Y3CKMc7uLvppqvFVjcTycLpJ5pKVpIe7MXSzu2uSAfoNlZYz4hwWhwoYbhVM59Hms6V7/AJzz10H0VUzxdTU0OXDK"
    "SGGVzdDDHZw991nc8svheY44/KzpMP8AELoY/h4nUcDbZGzyOz27N1sPVW1DhOICpNTPWwOaNCKnQsO3lOwPQgj0XM0uMYrUGQMq"
    "6eWGpa1ry95jkjPuDr3F7rq8AwpjZWh0QmflF5JZbuHo21x72SY5Xulyk6i7w7ARSs44vSuabtlLhK4jnq69vZZ62cRMEMOV737v"
    "yguePYfopnrKSjhbBkL3HU3eXa+91QzVvBkknZJDDI7eV/neB76D6eitpXbFXMpaZr6mqiY941Izuc0O6WNhpz3XI1eL4lXSGKif"
    "KY3m0km5Db7X2bfoOy35KinxmocK2sEcAeRYnK54vc2A0AHMnT1Oit8Nr6GGld/DqE0mG0ziZahzz5zyALtS4/gptuPqIkl+WfB5"
    "KXDqUQ1uGRVc5aTFJUNMrozyABAv1uRYd1oYtU4zXVT53Yhkjc82ZAAMmmgG5uP8srIST1bcjbTyZc72wDyNJOjS8/Mf7myQuhs+"
    "aN8To4iQ6W2VgtuR0A/mNyeWpAVsZMvZbZ6UUNNjUGV9PiBh14gc57w95OnnJJuPTbkFtCkko58wrZquS+azm5fU5vmOvLfurQPM"
    "tQ1sOWbh3M00rHBo6DKDe/a9/wAUFI+aR7YznY/55LWu6+vYgDT10B0V9XaN467VUmP1dHPOZqWtpyHgGRrQHS6aa7D8T6rdOP08"
    "/FgxCsbQPhax0rvKSxrtmOJ1cT0AO/JWcTKd4yNMYjjuxxe45yOlhvyte/sq2bBYsSJimoGee7uO4eYcsp2uO9/3TVqOo23sgqoG"
    "tp5g6RjMrJQQHDm3Yn8ey0JqF9TDExzIo5yRd8sbjcjcXBGU9wNeoXiegm8NQU1ZQ1IloYn5JWtlGWJxNiRYee53JXX0dRh/iOmb"
    "E6TJOxxyyNbYgj/P/CyraY2x88rMFlBfHDSvdNG9zWZS6zxoQW63JIO2uxXR+AMKrMNnlqpRZjzYGKTPYW+UgbEHk4BdLU4dUhoE"
    "DG1Lh5eE91s7eebS1+42VdJWVsTDE3LFkaXSPFpAP6S47rO9xrj+N2sap9NDiMtW+7Y3MEsjjo3MLW+p091QuklcfiXvvE6QSNY0"
    "XdIR8unO9ye19dl5k4tS1tY9hne8OEYJyslktZrBfU21J9gvLJQGtp3Z31DLsmeWtY2JujiQR8wINweW29lOM1O05Z+V1G7GW5mY"
    "fO2OWNlQ6OOQ7tDwS1rm8xmBHuQFtRSzsrom8GniZK0M/wBxosR0de7h0+m6qnaB1QSx5nmfI0TDSJxJsWkajVuvLZbrZKeOsETo"
    "nMdJlke0EEBzudu7hv3B5q09qZTrVV3iiDFqdsr4YImU+Ulz3vc52mtw6zgR2sCuJZ4xfSgwyiKtp/vsnisHjmvpmIvGK4VemncZ"
    "IzYk+Qn+kix/EFfMcVY+GuInwuJzG2zBrhmB56cvRRlJe9M5bOnQ4RX0WJxfE4PLPQ1EejqOKQETN/pLtnD+U78klihxJwlpq6GG"
    "Qi5FQ+ONzj0IC5szYdHMyT+GVNLLGQWSxAO/BXUVJg/iJjjHVDD8YYARLI0xx1P/ADHJ39Q91k0WeGYbieHNlhqaI11NN8po5GOa"
    "ex1BHYjZazWY5hkbnYmyRuHP+Q1UfFyG+gcW3HvbVcxPHj+HVUjBDVU1TC7L52216tePmB91f4L4zr4qRlFWFsbHBzjJNFna4HQt"
    "cd8p662Knv5R18M0ksVG9mK0GF0z3xC5nojtr95otp7Lx4lwbA6VtPihwaonp64GR7qSV1437nyi+mt9uqTPlrKAVGEOhmigYPtH"
    "u4c0Ou2du4G2oVl4ZnEmHnw1ihggrZAX00gIfc38pBaTfW49FfDKy72rnjLNacdHhnhWqe2kp8UqWzzEZJnZSyM8g4WF+m91XfwQ"
    "Q1VRT1OKUkLoZCy7w/z25iw2K6nGfD1NURCq8tLNI4htQy5jkcNw5p1BHPn2KrqrAMZxLFcPp62llhlyBtRMwZw+Nu0gtvpp7BdW"
    "HLv/AJObPj1/xXGBPpfC/h+SqhnbUVeLfZCd0WVscQ3AzakE7nsvn9eYHVk5pmhsOc5GgkgDtdXfjKsZPiAp6V1qWBoZGwfdA0A+"
    "i50rThwu7nb7Z8uU1MJPSFKWRdLAREQE5IiAiILIOpw6sh8M0EdVG1r8YqmZmvcAfhoztlB0zka35C3NVEGJw1GJ8bFLva4Eue4l"
    "xLuV3HWy0quZ9VUPnkN3OP0HRYcreiyvH5T8mkz8b06fGPEVPMHGKMOfkDWBp0GlttgqKHGsTjka8uBLG2brstWwHJLKuPBjJ32t"
    "ebK3rp7rKmqrZTLPM65HIrrMOoGeF6ClrGue3GK9gfGRIQY2E3bpzJtfXTn0XJQNaZ42v+UuAPpdXXjDFDimPzVLfIyIhkQbplDQ"
    "Gi3sAmWH/HExy/5ZOm8cY/IyT4mKds0sha3htdp1Oo5Arg66qqMQlbLVOuWtsAsbnOccznFx6k3RThxTHu+0Z8ty6np5AA2C9BAp"
    "WzICKEQEREBERBCIiB0UqEQSiIgIiIClQiAiIgIihBKIiCFKIgIihBKKFKCFKjmpQEREBERAREQEREBERAREQQilQgIiIJREQEUo"
    "ghERARFCCUREBLIiAiIgKZHOke57jdzjclQoQEREBLooKAiIgm67rwsfA9NTmWvFdW1RZZ18jWR3GuVtjfmLn8FwqlucvAjBLydA"
    "0akrPkwuU1LpfDKY3dm3S+IvD8WGtixKmc+pwyUgh17lh/kcRt2Ol1s0WI4zjdNNQYa2nwyhawl5aDFG0N5ZgNT21K8eEsSxYOqI"
    "TTvqaNjP9SwsBaG8wb6X/NfRP4bR41S4f/BajLhNFYuw6JwY55tcADc+YXdrc+y4+TOz8cpux1YYS/ljdRyFRQU+FvbhuGxcdzQx"
    "1ZWytu46g7HYXIAA91e+L5ocPxyixGriErquMBhkA8rgeXK9jz2VM+Ovm8X1bwH1LqeAO+HYeG4NduCSNT167K1o/hvEE9c2sq4D"
    "NRu4NA6RhvG+M/NcaAE7g737LnuVvt0TGT0ofFrvEcuLGBlMyE0kTZuMZRkc12rbO58/e653CKSux7Gqaimq3NbKc87mmwZHzN/R"
    "dFjP8Ri8OwPxRro56SpfT1WbXM2+do7g5j7LTw/EIaPw/W1eQMqsQa6Njnbhu2gHLf8ABRvU6R7rNXYbTY9islRBHRYZg1I3gQAa"
    "Asb94nm47krC5mCUZY3DIviJ2eYzOOQadL7eq5qWnraprRFDKWW0c82H0W9QYdWQ5Zp+LHktlfBK3IW+upv2APorTG291Fyk9R1e"
    "D0gxOubJLURsIbpEGgOYOYJY6369V3FPQ0OG0ro6ZjpJJNXBoDb6c1z2A4dCxkT2TOs3zEMda3ra1vpf0VjWysidaSdsYf8AKC/c"
    "c9vT9rq9vxFJPlpVcrYqh73tc1xBLDmtptYAan1Nh6rnRFLjFWaWKqFPAy755gzRrBpt13spxKoNXWSRUgc+oflbGADc31vvyH0/"
    "Lfw6nw7DcOEddWfGFs2Z1PDfJI87ajV4aBy0311Vbl4z+1pj5f406aho44z8HTOfALkSTuu6Sx1c7YW+jR3K1uOKvJA+d1VS0YJf"
    "ITkhiJN7D+Yk9PyF1Y4yIcUidiOKVxiw4vyQ0VMA185bplyja21th676tfHTspoqzG4W0FDEL0uGxmzn9zz15uOp5dtsLLO2Wcsv"
    "TNDiDqhlXXVFYcJwkjIwNFzIGm+SNvc2B/EnVbrsTp38ON7HR4bDIHtc4gmd4AIA6m5IA+Ub6lc7L8VNU02JYhStc4N/0OFgWbGw"
    "bPeOQ6DmvMNa+oqTlh/i+KzOyku/2YB0HL1OwG3VaeMZ+V+XSiqdFTRVMkJc2V1oKSNxAezd1u380h1OoC8VlbUMZnqntZw2l8UB"
    "BDZHnbyjZvRvQa2uVVVuNxYXiNTPJIMbx2RjWty/7EFurf5W6Wb21Xqi+JD43z1BxLxBMfK1xzNpGkklx5Ztb9Bfqp1DdW13SOp6"
    "OIyOjJ41V9oG5QBqCf5ibkk6C4A2KyUeJTPZG4xuZHKMro42hzXebe51yi7QOpv3VMA4TYhRy1BqXFwcYImeeew2P8rRzvuSvdQ5"
    "oLWXjErWXlaHWjph/U4bu9NtgLpdSJltrpA6nq6eqo5XMjDWPs0NtZpJAv1JOvsFS+Gqh1LDHPAWQOcAS+rs0AD+Sx/RatW90NLU"
    "uEpZUSWEJe7KbnTLlO1gdBfkbrovB/h2dtMJJ610DXEAxskubdCRe3ouS3u6d3HPx7XlPiZLohUMM3Fd9jG05nyAm2c20A5Dcnvy"
    "84jUU5DmMdE+Z/liY7z2dzOUaAAdeZCx4iGUrnvhbKKuUFrLjJkaBa4BN9BoL9bqkqLyQzHDx8lOM0o8oaAMzrczc8+llGPtbKdP"
    "VRVB9TS0jZ5Zp55DYgj7OxyggdbtBt2W5Ry8Y1UraVs2V4a4OJAJy3BaOx1sbjZaNJDRMgp4Y2OM1PFxJp+efcD20HrdWkAgL4a6"
    "MZDLmkLS6zc5NnM7HQ/gFbKqYY/LWxhxjoKepjiM0JkBN35S021APUgk+q02Pjkq6hur8kA4jWsyu1tcW7gjsCtmtdemrKCRrYnt"
    "pw+N4Jykh172O1wRqseHNMrjxYRDVvYXNIO1nHS/MEE9lTfTSztbUboW4aRJPG7Owkvk8hcwaHMXbOHXXkV878Wz11HUzUlTPTzi"
    "E5rSkB1hzaOV+bRpfUWB0+g1doab7SBrSSTmcdjbbLzvqF8vxyanqqpkc8hjljzMZIW5QWA2AIF9Rq3loButJd4ubLrJWRYjhUjg"
    "6op5IpBpmje4A/RbL4KKaMuoKlscg1u+7jfpc8/Re4cFFVIwx1MT2BpAsNugsPzWOLCailMkUj2Oc8/ZQuGv15dlS2fFTN/MdZ4c"
    "8V4lC5lHizIsVohpwqqIEt02B3HsVR4q6Ztc6rNA00RDgHwF2QA7XN76abqtEr2TS0c9LLlnYBdrrkEc7FZ8Okm+Jp4aXEHROkcI"
    "ps+gsdMxB09VXS22zVRVeB/DYlgVQ80tYwXZuQ7m3vqut8F8Ko8XyfxCnjp6ujjfDK5nyOcbDQjnuFQY86OhnjipqZzMMnLRDUkj"
    "z1DAC5wA0AvpourrqWtwShoZRTg189ayoqah7QOCJHg5G33JuL2ubaKt/wDK0/8ADzWYFI+txembM2Clll8jG3PDlaNSL7Cxubm1"
    "itWkxeswPBD8Vd7i3NTVkflBbfKAOYB1+qsfGUVVj2J1eD4cx1JxJWsnqc9muJcOnINBNt9Fz3jathnrIMFimZDR0kfAY+RpIL2g"
    "DK7TTl6Xupx37plr4UlTS4GJ5v4jNVQtqpQ+CrjYHNa1zb2c3mL317KixagdQVzqdk7KmMtD45WbPadjbl6LsIKFuK+F2UbI3/Fh"
    "0gZpmJe03se35JhHhigw+A1niZ+eYAFtCx5Gn9Thv6D6rt4+Txm8r/2cefH5XWMYfAPhelqo3434ip5jhMWkbGeXjv8AX+Udt/Yr"
    "W8d4PFFKcYoKSjoKCVzY20sUozAkHzBhN7G2/wCGq9+J/GNVXkU0Yaynibkjhj0Yxu1lyEs0kts7iQNhyHsrYTkyzme9T9K5XDHD"
    "w914UhQpXW5khTZQEugFEUIJRQpQCoUogjUG/NS9znuLnG5JuSiIIUoiAiIgIiIAREQEREEIilAREQEREBERAREQERECyIiAiIgl"
    "QiIChSiAiIgc0REBE3UICIiCUUKUBLIiAiIgIiIChFKCERSghSihBKIiAiIgIiIIQqUQERQglERBCKVCAiIgKFKhATsgXYf9PcOw"
    "Oqq3TYww1Aa7IyAmzNvmdbU9uWmqz5M5x4+VXwwueXjHILoPCOBV+K1raiml+FgpXgyVjvljO9h/M7t9bBdjjPgbw5huKS1VXiUs"
    "OGtBd8K0jiF38gcdbe1xt3XL+Isf+Kp2YbhULKLDonXZDELD1J5nusvu/c6wn/6afa8O86vonUdVV1lEMQbT0QIfI1tw+rfa17N2"
    "0GpHsqyaeq8O0lPV4ZOWVMf2jy11wQTcaHlbRaEdI7CMEixisnJdWMzwQAXzMB+Zx72IsOW6uf4FV47grsT+KfJPZzuECSAOWUDY"
    "bdly3GS69urHK2bdRg3imixeSJ9cxkdVMLtnaA15B1tfp2OmixnwriGGeIZMawGMVVFN9pKyIm7CdyBsdRewK+YUjaymZPAY3udD"
    "EGPubcMB1wR72XWYb4zrMFqqUmaeKiqWZmF7vY67Gx5HqsMsbPTWZSzt3ONx4Li0EeGYkRGzEI7RuabFko2AvsegPcdFxNdh2O+E"
    "a2DFYcPpsYwylZwi4MEsZbazmyMOrCRflp1Xb03iTw94spX0uMRQtfJZonif8xGxI5HuNlgpsDxjDo5m0uKWkjv8PXCMuEjL6Rzb"
    "6ja5HvyWcul7NuA8S0snwkGL+HPP4erXWab5n08m5gk6W1t1C0MJja6raA6GJ7hv8xPo3T20K+lYHUwTy1TqjDIIqiXyVcFC9odU"
    "W+8YT5X2OoLTmCwSYb4IdWskhxeXDHucBLHKzKHu7i12+l7LXHPGdVllhlWJjzQ4a2Myh2bdz3ZQOwFv0HoubxOueYXOje2xJAcb"
    "5iepvsO3ouo8U4JXUMLKtrBXUWUujlp/Np3AvbkuKw50dXW8SUNZR0zg57ng2vu0WG5J1Pa61ll7Z2WdIppaXCqGaavnfFUznKI2"
    "EPkczQ/L92/U8ljc/Eq+LjRxjC6I6GeV32jh/wAjsPSwUfGUrJizBsOkxXEHvLn1EzPJfqBv+S8VfwsTxN4mxR1VVDUUVNZxb2Nv"
    "K1aY4yXalyutPOD1sOGV+fBMM/iMzWlrZ5wS0OP3hzNvZXjavBqeKHGcarvjsbGeQ00nnZG69h5RvoAQCf2VY6lxaspy6UR4BhR1"
    "tfK5zeQLjqfQLWZU0NPHwMDon1cxNjUTNOQHsN3H6BTlxzK7+UTO4zS0qMOxTEy6evc6jo5jnkmJtxOdr87D2C0puLPGcN8MwubT"
    "NFpqwC1+wPT81p4g2vdQtZjGKzSRtu1tNm0GtzfoL8gtjB6LE8Tp4aN9RNQYW+7iDYF7Wj8ByF1aY5SItxrWoKWnpKr4CiqGOqHa"
    "1FU4Zmx9hbd3ZdJQU3+mkhgm/hVO9odNXVJyyTNH8pOgH+ala7BTQs/h2AUvxNQ7R0h0Y336Ba1e1kMrTidW7EqtgAbA0+Rlu3Ie"
    "v0VrfiKyfLPBiVOH1FJglJMKeOJ/+pa275HkWznnYXJ9bdVNOKmCWjpIKdjZGnNwr3EAA+aR2xk52+7Yd15om1L5pRVPNM4x5m08"
    "elm9XkfI0b23cbAdVV+I6urixB+GwuLy2LguDAGiLNbMxoGgNtCd7k6lYZ5d6bYY9bbU+IQ1mLROhkZHSQt+yLRmdc7kXub6Wudd"
    "zzXZwV2IOhNFh1OICS1onl+c33d/T162G65DwxQvhMDjDEA94s5x0AvqbnQ+y7nCYomsrCyJ8rI2niTBx87yflGmt9v7DXKx2Y9R"
    "qOp5pZXyFxZTxsc3MdyNgPfUk9z0SoxBlM7hQRWgZFG25/8AUL3AuNu7R9LLPj9WAX0NNme6NjQS3YvzAOPtaw91FLTw/BROcA6W"
    "J2ZwdyINgD9PoCo3pbW2nDG6kmdLKx1+JHGYzu5upcSO5NgryENZCyFzWzDjfa30IbuHDrcXBWm5wmq5ZSS5zrOaSOgvf8ys9NMy"
    "am4rYn2mgfEwDUMcAWjXuNFX2m9Rp4pM2mpZqaaOzncWGOS9ywHVrSehF/oFp+HKgspKd8mZ3w/lIA1a0n//AK2WPE6vi0b5mlsk"
    "lTFG0sO7HgaEjuC63dWFBkiip2OyuLWBso7G7QSedtL+3VTfTNuYlBNT4bLFE/jRk54XmxuPmym/Lf8AsvlHiGaKWufLEz4lkhJJ"
    "b5XA7EObycLWvztddt4qxoU9DwiGRujcDGSCRlsQQfWzvx6r5vG5+IYjw6SOSSed3lY1ud7nHoALnVaydObL+TZpG0slmxTOinA8"
    "lzz6HmF0WGeHvEuMQS1sdLJNDRtIMzZA0Hna5tr+K26PwtQYS2Kfxe11TiEgvT4FROzTyHrI5t+GOw19Fe1VBjniCKlp8bxCm8PU"
    "UGZlNh1C3PKGH7pa05RtzJPVZZZT4XxlfOviYHVTf4mZQI3jO+Mgut2/Y7K3bhuL+J652IwUrcPwmMCKGoqRkY1g+VosLvPZoK6v"
    "DsO8IYA6WopaJ9RPT6/GYnlnIdy4cI0JPLf1VhBQY94vqxLXNxOkwtlsolcInS9egaOwH7qLlPhPjflJfhlNV4bNS4ZLjM9KxlNS"
    "xFobFBJbcNPzPJu43+Ua6Ku8UyU8uNUEmJ14qcT4zSI4z9lFZ1yG6a9Lk6ldTV0OG4RBJJ/FKelYyMxwUtFGCWDmOI42BPM2JVBF"
    "jXgzDqwVNHgkmJ1wsG1NQ0yEu6NuLD2Czlm2ll02cHr8YxqpqqykoJGUtPmhp3tblbK4mzn5nWFraX7lUUuAUzXTu8T4ixjZKzOG"
    "UrsxjJGt3Eai1r2BWz4l8cYrVtionvioTITZj3ZTbpYXIH0XKyivxashnp4nEVj3vf583DF9NTra19edlpKpY6Kr8SYFhkDYMCpB"
    "DJm8r3uN3EbE3Ovvp2VR4gp8QqmST1s/xVZWQmSPhv0a4O+W40dp001Whh+BvnxJ0VQ2OAwECYyPFi8XH4rx4lkOFYhTsYGEMH3A"
    "MpGlz9efZbY422ePtnllqXfpWHDaaTw43FYql7amOfgz08jdNbkFp9BqCqqy7OoqMOxLDYaaeT4GSseKhlRkuHkAs84+ouPXVc3i"
    "WFV+HSAVUP2bj9nOw5o5P+Lv037Lt4uTy6vtx8nH49z00FK24MOrqimmqqeiqJqeH/dljiLms9SBYLUK22xEuiKQ1REQFKIgIiIC"
    "IiAiIgKFKICIiAhREBFClARFCCUREBERAREQEREBFKhAREQEREBFKICKEQCl0UIJRQpQFClQgKVCICJ3UoCIiAiKEE3UIiAiIgKU"
    "RAUaqUQQpREEd1KIgIiICIiAiIgIoUoCIiCCilQghPVSVCCDsvoFJhuFeEmmsqcTbiNfJE3JHAP9OwHUku3eelrdVwCXNhcnTbss"
    "uTC5zW9RfDOY3etusbjzZqiSepaKhzgWjUtyN6DoPzUDw3Pi0nEwPK/MC4wudrGOd+gXKtcQQQbELq/BPiKbCa0vijc6XykBgvcN"
    "NyD0/LRZ5Y3jm8WuOU5LrJsVlLBQUmERVwdJPBSSGSJzrgSXLg23QX17qx/6e4mRIzDayRwiNyYWXF7jyGw3A10Oi6GaqwnxPDPT"
    "4nFGKp93CosLm4uAANRpoLFcdUeFMawTF/4tC8Op2Rl7STd48t2jKN9bDRcVy3vbrmOtab/j3DJMIq3VbBJJRzuaJw2+bQ3BBPJa"
    "mCuw+aGGCrp46mnjcX0z3fNGTuB0PRX2ENw/GPDrDLJUNxSVziHsBc9x3Of0PXe6rf8A62nwid9DiNFSyvBtxXUzXBwHS4uD1uqW"
    "X4XlnusVJ4boqWtkrOIKjDKk2FQ05ZIHd7bHqOa9wV2NYBjkTaGtfUwkXYDMGk2NiAdnWPXqF0WG+O8Dq6FzXYXQQyOcBNHwWtzt"
    "/pOx9N16rPFGExZX0EVHB5C3LExrj+I/DT1VfftbWp0x12LUXiKcDFsOmwzEI/8AarY4yHOPK2UWd7+xC35ZXVNOI/ENBFi7GNsK"
    "+lBZMB1Lhsezx9Vzk3i6SWqfWuhhmELGMZ5i1kY1uA2+5tf0FlqHxrNUYi908DahoDAyMi7IxudL216681PgjydIxuL4UWVHhasF"
    "dCxhzUobw5SN/NGdSR1aCOyr5fEWFY7C6HGcBiirxKC+HK6mMv8AVmaAMw6OCuYvHWGz0cj67D4XmHVkYbc3/pudD9Fc0tTHilOK"
    "hlbNhxa27hBUluTtZxId7BRZ49pl8nGVdFhWJUroKJ+LYDThpvw6QPjcf6iBmP1svGEeE6GjDBh1dhgllGldXxyuId/xy5W/5ddX"
    "Jh/iSNsjsN8VfHtdoBO7zsPTQ2/Bc1i2NeIqF2XFJZaJrAWvs0vikv3BI9rKZyZ/FVuGHzGqfA2JVFR8VjWMU1e7UstU5W27BwH6"
    "Ba9X4e8UhscGF4G6GjLbmppnNmu3nlynX23U4fiGDTMfJSyV0sDWWliqGOnp/ruz8VuYfUeGxnfBieJURAIbBTztfE2/NuoI62V5"
    "zZxS8OF9K+LAsEjIdIcRoq9urhiMDnt3tYEAFv8A8T6rdxzBKmCj+JjoZMUjAualkhdAxvLyt1PuArmgxGtla6HD8YqK6G1g2oik"
    "L2n/AJAOafdecOwrxbFXmsw74mOSQ2c+QCPL7ahw7aein72UPsxzU9e400olqIcGp5g0OpqUgOsBYAv1OvRqzYR4dq5wG09M6ljI"
    "vHC3L8XUejSfKO5XZ1FJUU1I6v8AFlBgb201jHMyPhylxNhq3Qb3uqWixjw9V0E7ZsZbhVC8lroaJuSWYX3Lzdzr9zsq5cvWotOL"
    "vdcpjxxXAZGYeaGWlqKh4kbEBxAGA7lw+d5O55AW0us+A+FcWlkbWVuGVrIZCXvkfTPN+Z5W1PM6LuYW4Jg1O2TDqs0GcXAgcXyv"
    "HIcQguJPRoAVXifiKspb1MeEeIjK0Fuc1Dg1/wDyO6yxz3emvj491pNfTUM801U8zTCzmwNG5+6y59RtoAOqyz4xU1DYqZjg1tP/"
    "AOlTeUPlB5Af1c+jVkwzxF8XAZcVFBSgkPyTU0tTJp1c479gtuj8TVjp3fwagiMbvKamQx0jfYNBd+N1PnpZNHhGJxQtrmYdOBGy"
    "Rz5DGfMQLNNzyuSfa6r2unkmeIY5H5iQ2KNpcdwCbDnqVZuqccfVCpqsdw+Bw5uY+a/YXW0/Ey+MQDxUDK8+cUsDILf/AC+Y/RR5"
    "7N6akmF429rZXUUkTHENylzeI4aAWZe/K+y24MIraehP8RqabBYcuVolmzvAzAizGXJOn4lVvwHht1W5rH+JKyvf5iQ1t5D6sB09"
    "1YVPhp8NM+viqa/CHCwJqjFM2x/ptcW7p5I3b0wx0PhOllElU7Ea5zy0tc61NEMu1gMz3fQLJJJ4bqZ4oYRUU7iS0NiDpbg+ov8A"
    "Vb8lD4fwtjv4t4iqsVlYAXMie2Nh7DLYfiuYl8V4fQ/ER0OHxUzXvL4HPaS54J0Nr3+qnH8vlS3XwvcQ8M+GZ6KarxNlRNHHGTrN"
    "q8A88ujbG3O60fDjK+SmipfDFBh2DQNc8VFQ1waZrGwLXH7RzbLl8W8Y4pXPjE0MkkBB4jMwjvcWOvTtay1MDrq6eKSnpqmkoY3u"
    "uSJcoPq46lTlvX7Jrb6JSUFFhQnlxHGaXizEmSaGH7Rw/lzE7drLSwXHvC/wcr543zFzsjrv4eexN9G6220XPDwvj1UR8Myhqsxu"
    "XOxBocR2BA/FbFB4T8W0spLcEjLflDWPil/7nE7D01VZjlpNuO1xWeNKaka9mD4fDSBrS7NHEAQOpcdVQOxvHsfqBHRz1U7ZAPKR"
    "5W9yf0AVvFgXwAZV+Kqh0PHeI2xZBd1tbEA2DR7lefEHiWvpqM0fhzA6l8jjYS0kDnhwtpZ9uf1UTDvvunnr05TxNDJQQyQ1eIt+"
    "MBsPKCxh5gncn00CrvB9NiVTVyVFNDLNMy7G1BcfJfc+w+i0aTAcdxPES/HaTEaWFjgCz4Z9zc7DTQd19OxWWl8K4H8PRUTzmjyO"
    "Doi4F1r26Hue611MJpnu53biPEWD0eCRCmizVOIzA5xobOJ3vfYa+60654wekhknaxtTw+A5jJL5mA33HIEDXncqahniN2H01dBh"
    "tXUiuky8eOAvADTpHpttzWR3hvH8Wx2GPEMPnp4HFvEkls1jbNBIuTa5uPqr7/auv0vvAtJTyYZUV+KRZnSgyNubWF9CLG64/wAU"
    "SR1MpEJzGJ5jLr7C1wPzX03xJHh9HhLWUUonjaXQOzADI5u9uxGxXC4X4abIyWuxOqyRCYcVvynXW/U78lfjsmXlaryS3HxjxjtG"
    "7EMO8PGipwZHUzm8KLUAB1temt7q1p6XGcDwqRtZNFIx7bmilbnDm87g7/5qtuXH6fDsGf8AwuGNraao4MbzYPDXNvty1aT7ri8Q"
    "xmqq3EyPc8ncuN1eeWc8cYpfHDLyyruocdxHFKSCmwgNjaxmR1HBaINHUdW9efrdfO8WjlixKpjmgdTvbIbxOFi3ssdPV1FPPx4Z"
    "XMlvfMOq8VM81TO+eoldLLIcz3vNy4rbh4bx53K/LLl5pnjMZPTGpUBSupzCIiCURAgIiICIiAiKEEooUoCeyIgckREEIpUIJREQ"
    "EREE91CIgIiICIiAiIgIiICIiAiIgIiICIiCEREBERAREQE90CIJRQpQQilQgIpRBClEQEREBQpRAREQEREBERAUKVCApUKSgKEU"
    "oCIiAoQogKERAREQFfYVVNocGqpKCfLiUzXB7w3WKIEXAPIu3v0CodV0FLQil8Jy4i57HSVk3Ba0alrG736En8LLLl1qbacft4aX"
    "QYXT11LITJE5rHvvY5jqb9V2OF+LhT1ApK1/GkZq+J7vKTbKCOi5/wAKmOvw6vweeOMsIzxyOFi150tf229VUswyvrayqiippHuj"
    "ZwTJa4BA0udu64s8ZuyuvDK6lj6BRVmFxYm3E2OfGwyfasZzsL/29ws3iTCqTxbgQxGOjFLVWvHlGjjyB1NtNFw3wmJ4bD8SSJqc"
    "gDyuu4na99laeFMcPxkccrhK2Frg6ORpylp38vJw02Wc6aXtzTsVqcNjfhdVRQDK4teySIgjvp+axUsVTUTNu4GlN8zoWg5P1X1X"
    "xf4BpJaJtc+WmjIN44TU5SeoYSdRrt+S5Ojp/B9FO5/FxWCdnzxmVoBI5WLb+5S6nqE3aoP4NJh9ZFU1UznUElw6aMZstxzB5Lbr"
    "PDEksArMIq/inss7KLG46t6jsunbing1sbqOipqypZI28jZJ/KOoAAU0viDw3RyPGG4RSU7LHiDM4h+lgNPr0PNZ3PJeYRwYfLM4"
    "NijtO2+aNtyD18p/RXWHY5iNIWllPPFI0CzmtLh/ZW+I+NH01NNBDBTwmVo1ZAwAj+lw2HWyr8HxXxFjlfT0ckb6eCaTK6re0Nax"
    "g1ccxAubfops8vcTPxvVfSMBoZqBvHxR7J6qqdxZJHnNwm2+UEixPp9Nl00VbhErHyGWnYWC/DDcpAG5Itv7lfO/FOKx0GHOjdiz"
    "cQlaRJG9rQRl+5q3TN1XCyY/JLVBlXNJJT2z5WnUm2uvXSwThy3L0cs1Z2+uVmNYQyd9LFFHKA614xa7je9tASR2FupXOx4nRYZE"
    "6OioMDdWD/1DG0yn/kACL+6+WxSV09w2eQguLiGvuTf8SukwCYUR/wBymi2LuMLk9gCLXWmVknbPGW3p0mKeNMfijDLy08RIc4wR"
    "3B7XGgC5/wD+scVqKh4ZWzyF4y2M5FvpYBdlhGPYbMBSyNp2W0EvFEYdbmORW9ijvAeKSRxCis/KTJK8DNpyBabkrGYSzda3Oy6j"
    "iHtxjGqSSmqJqWON25kq2gu/ErxF4JjMLRW1sMRtfOCZWD/uZf8AJdc//ptg9TKJMLxOIlzbiCouPw0P4rWn8MeJcLLhQ4PhtU9m"
    "n+nkDXj1a9R1j1id5fyUkHh2tpQJW+J6fI1uSN4lk8rRy+TRZqanxmkcXQ47FNT3zcR1UY2//vtf6LTrcR8bYXPxKjDaujNiPPA4"
    "tI9QLFYMNxmfGao00mDx1Fa7QPjo+ISf6g0XHqlxv6PKft11L/1AmpJGxObTuewWIa7M0j/k06ral/6iQyRj43CsMq8zicsjBdo+"
    "n6rHgvgjGnNMuJwYXg1ORc5wHSn/ALb2Hv8ARbVZP4D8MB748LjxGvbYtlmaHNv2bt9B7qmpLra29z03MFnoPFQtTeDIHMbo6cNL"
    "I2j/AJXA/NZpvDfgWindJWin4sThelgleQCdg4ZruXA+LPGWM4/CyClc6jpYzmbaThMaeVgN/wAVzIrcQhzPqGVVQ59i6V0VwbbA"
    "W5dtFpMeulLe+31jEP8AqLheDtdS4Hh8MMTPIdAB62Gn1XDY943q8ccIHtdUNzhzAGlzWkbHouPl4tVq+GWRu/lblA9lfeGn1jJx"
    "8NQvmewXA4JcB62uq3DGd1Myt9LGtiEeWeX+KVxABvFAI2C+9i65/AKtlxClZKfhMCe6aTRr6jO8uPf5W/munl8b4jTSPhlpqdrX"
    "ZQ02AdHbcFp0ddbmF+M6aQluJYZRVEbrkEMs4HoQLC3fVaYyaVtu3Fx4H4ixWpL2tpYM4uWxgZB7DQLZqsGocKgzYzjcBm5xU8IJ"
    "9Lkru56rwnUiN7cOpIAdHMjJHve4A+i18Rp/CHxbK+E0hfEW5WTU7XlzjoA0O0y8ySLDfdTJai6j5/hNH4kxacO8P0Mj4R5RUkmN"
    "jR0zbH2XTzOxrw1SiSsxeIuaLmKN5Bv631Prf0VpjeN15oA2HEpW1UzXtio4YAxoY3c3GoBtbRfLvEWKSVMggja6Mt+Z8zSHE9AD"
    "sPxUY2ZX8U5Txn5VbY74mlxKG1a+ScsdeJznWeNPp+F15wbxRVB/D+Pq8pNpXukcWu9SFy1Jh9TUztNzKToByHsugGAyilD5i+Qj"
    "7jflb6nYLTKY60zxuW9voND/ANQK+cFlNWsmMDQzK0ktI6nQX9VQVHjzHIamaoFdVRRvaGEuN7uvuPy9FgfTU+A4BLLMY257OcWm"
    "5Pp17LkqF+IY7iY+HpnSRi4jYPlZ79VljxTutLyX07Jn/USve8y/FSFrbNkErR5zyGpuR1C6v/pxCzF8Sq8fqojE1sVooySWC25A"
    "O19gPVcSzw3DQNjM00UldKbCJvmLD06ArqxirPDGCtOfOMrhlaC1xdlsBruCT+qrZjP4ry5Wfk5nxjVf/cquipntEb5GO0GrcoN9"
    "O5/JUU+I1LnQwuc4se6znE3cTexPqsEFRO/jVMlnT1ByADfXckqwwejbW4m2O4cYXlxtrfS/5roxkn8nPlbf4sZh4kM2HMYZKpt3"
    "hwA8zQb/AF1Ko3KwfWOhxl1awHM2XMAd7DktOslZPVTTRxiNj3lwYPu35Lu48bj1XHyWZdxhRSgWzIRFKCFKIgIiICIiCVCIgIiI"
    "IUqFKAiBEBERAREQEUIglFCIJRQpQEREBERBClQiCUREEKURAREQFClEEIiICIiAhREBERAREQECIgIiIClQiCUUKUBERAREQERE"
    "BFKhARFCAiIgIilBCKUQETREEIpUFAUIiApa1znBjQXOcbAAXJPYK08PYPLjFY+MOfHBDGZJpWsDsjfcga9yutpvEOAeF4ZIcApX"
    "TVhJBragAvcO2gyjtp7rHPlmN8ZN1rhx3KbvUVOFeBsYqqc1NbJTYPCBmaa95Y5w6hg1A9bLcafDmFwtoqmqqcYa05iL8KAO/pG5"
    "13PNc7i+P4jik5mqZ3E3va6qyS95c4kknVU8OTP+V0t58eH8Zt1ox1zpmMwmCiw6OJ4kDdg47e5Wl4orq6hxYykSUonDJcodmAcQ"
    "DmBHVUwjjtcTtb2cCF0mNA4n4fpqjiMn+Ha2IPLbXtra/TcarHLjxxylbY8mWWN/pTtrMS+zhdMWQSuzB4JLWnrYbA9Upqmro6oS"
    "vY11bTvvlcLZh6jcLJhlTA14YGkM1vC/zC3MA7/VdHV4ZQVGHQ4pR1schhc1phdfihp3AH3gLe2iwznjdWNsb5TqvUPiOaorqWoj"
    "4klO6LhPDjcxuBcSwg7XzX6Fb+OeEqHG6QYjh1U2nkLbFs1xaw/L8lQ1bfD9NMJqPEJDMfmDiWuv0LbLZwvxQ6lhrqYVDo6gtAiE"
    "gytc7MLEg6Gx81uZAWe7vcX61qt3B8A8Fz0XAxAVsdRGGtkljqbku/maACMqzzeBPDr5Y5MK8UyVAIJfDNZknYAjkvVTg9BjWDsq"
    "KOd8FfEBYAWJNiXOLtraEm/6rjH4nj2EGQfEPcwnSoDA6/uRp6KZMr6qPxnuPoUPhnD/AA3KK2ogkkAGZri8SsBI8pDSNTfnqqnx"
    "d4qgrqVlO6AF7A48d7gC48uw7jnpsuRm8UeI62NgZVsz2s6QMBc4c/S/Za80tZO5r62PiBwGVzhkFu3JPDd3kmZ6msWnPiElUCwx"
    "CQ3JbZtyOqx0tHNUSDhzgOOthofxV7RzwUpiM+HucCSDLkvp7K/OF4FjDYIDeKd5ytc12UtPc7WWssk6Z2W3txrfD8mcXqBC4nVz"
    "j+K32xUdC0sfi0krhplcA78wssvhHF6Zxfh1W6qgzGzYHDiAA82nf2uop6qOKH4DFYI3tDiHOlbkc31vt7Ktm/dJ+PqaeY/jTTiW"
    "miE1M7cMdcX9NRdYYq6ljmfxmS0jjoSWHKCtyjwevkkL/DtUZwb3jBsbdCflI9bLs8PwPFJcL4niGnoqKmZYve8h5IOg0bpf3VLN"
    "NJducpfEZpGNkiq4HNI8wjcLD2K7PwziWPYyI6pmHvpWm4+PkmdDG4ejrl3/AG3VHKfA2AVMdRQYd8ZW3uyaZpcyMj+VjtCfYqvx"
    "7xhjFWMzq6anGUgOe/zD339hZZ6nwvu/L6u7HKTBouDX426slIBMcLAba7EE5iefJV9V47nqHCh8NYeZJpibmBoDndzbb3OnVfDI"
    "MUMcrn2lqS/QkttbvrzW/DUx1T/NUzRZhbI+Mhtunl0V/DSnnt0uPeKZzUmjqaxlRK9xa58JdKyDrYts0kdsyq44mVBdPU09e5pd"
    "pNEWkuHo7UK3wKShw9gfHFTzG9sxDXWH4EK3xDxU6ipJXQU8JBZbhiMEE+jhb6WKpLjvUi9mWt2uThq6OB5i/h2L1kYueE54a36D"
    "UrfwvExJLeg8HvLo9zI4saL+pFytjBPELZzHHNTwuMpDRJl2vzJH7LpMLxjDaOokmf54xIWOAcOIw6C+U7/sp5bMMd6OPHzy1tQ4"
    "j41rsKeKat8L0FKXMvGamLOHDqDexVJif/UDF8RYKWCthponeUwUUFgf3XRY3Jh054UhY5zLzFlSGgN3DSWuv5ncwFuYF4jpKCN7"
    "YfD9LDU2BD4Y2xv76WsfaytjjLN6Vytl1twlD4Y8T424PjwqsqIbm8szcjQO2aw+i6iD/p2+iYJq/E/h8g/2oX2b7uO/sFnxn/qD"
    "jMbJpW0cjIW6Fw82UHYkDb3XDYx4rrsVD3GqljY7Q3N3O+it+VU6ntu4tUSYZIaajqGzRscSDzbffXQi/Rc8/Gb1FnuMl/vDW1tv"
    "Udl6oKJmIPEclRLA0aai4PdxCuRgWFwsAdWR3BtmGzgrzU9q3d9PeCeIqaKMPkOSqj8sc+oJF9iT05eq6qHH6TEYizEaKjrnOsMz"
    "o2ue0djr+IXHR0uBxThpLqx+o3sB/nZYqqpZHUMjoqQvl0Memt+vVZZYTfTTHOyduxdB4b+Kz/By4bxWBrX07rs7nKQRrppdeKrw"
    "7DiUkbaTxTBVQOf5o5oy1+UbtGW4H0CpsD8H4zVn4zEJKhtNq+SKGW0jgBc2J0uvpNPN4S8K4fHJh7BWPqGB4cTcu7vO59OXNVu8"
    "fV2tNZfCrn8IUmLOFRjdY6CnLgymh4Z4ZttfUOd7bKhxLGcNw2F1FhsMEDY2g5meXLuC3MNxoDffVVnijxfNX1crzXAOccoEdy1g"
    "6XGnsNPVYqGXw9W0T6OXCzV1sgtG/iZXh3UZQDZTJdfl6Vtn/FueEqGpxiv+PneGU0Ic6PM7I0gDW3S+wWh4jq58YxrhNzvjgsHF"
    "7jlZpbU9hYfVdbU1tPhfhZtBHFDG4gOzg+caWDSOWq46GmxGSMmFrZcxJtBoT1NjqSrYTd8oZXWPixY1wqWjEEAuXnzSEWN7dNxp"
    "snhYuZT1ro3uZwKd73FvN3fqNFTYi6p45NSySMjQCRpBA910vhmqFB4ZxHEWsY+TOGMztuDcgEfT812ZYa45+648M98n9RzdbP8A"
    "E1UtRlymR2YhYEI10Fgi7JNTTlt3diIikEREEoiIFkREBERAREQFBUogBFBUoCKFKAiIghShUICIiApREBERAREQEREEKURAREQE"
    "REBERAREQEsl1KDyiIgIiIChSiAiIgIiICIiAiIgIiBBKIoQFKhAglEUIJREQFClEEIEUoCIiAiIghSFGiICFSoKAoUogmOR8ZLo"
    "3uYSLXabaLxzUoUAKQoUoJuV9A8IYLXDAJ3VLaRtLiNuE2dzidL62b8oPIntovn4V9/HpH4bBRMcKYQx5CRmOc2sSfbkub6jzuOs"
    "Y34PGZbyrXrMHxGne58VNLJGNWyxAvBHW4WCCsqYpIWFstM62Rzw0gHoSOfdblF4kxOkgZTx1UgiZsBot8eNMSMRhfJdpblzZRcD"
    "13VMpllNZRfG443eNa8AosXppGV1KYaqIECUNylw6jr6KuqJfg3GkxCI1ERb9nURtJ0XQU/jR8UmaWkpJg4gWlaTYAbDotybx5Ex"
    "reHh1JCx38jAL+647Mp8OqXG/LmsMxbgUrqaISzRFxBe25IaRbQfmF3dH4hH8BigLo5483DeDcWaG6ba+x6FUj/F1BLG7PSxQl1r"
    "uu5vP9VrVmLYfUl76eSKEPOobINR0N91Xyu/S2pr2tKzwJDXyfE4NUxxT/8AqCIeUO3+X87W9FRmj8UYQH0NRQtxCmc7QBmdhPbm"
    "09lYUGNuow+amrGsmYzTK8Wcep6afkuqq/HET8B4lTTxzSEiNrXeVpJHzOPPnt29Ult9psnw4KHBvEBeG4d4fr6R8jrG7rtcOga7"
    "RWQ8K+JyXySSR08EbC+R1Q4Oa0De7RddZh+HVNfTCfD8WdBU/MwNbowdLH9LKix6k8Y4fDLE976yKxGSJ5OXvwzr+atN7Us6V1LR"
    "fA1DnS47wgXCzGWsD7k6dtV0Elb4dcBxzHW1Tb3dMcxA7WFgPovmnGqGMyvpJ35ToA2wafzWZsYqIi51fFTs5sJsfxUWWe6t5T4j"
    "ucS8S1TqOSfBoGwUcPDhlDrWzuvazduR1Oq5eepxOsAa+pkLnOuGsNm39/0CqYaOjzu4eNNMl9QL6/ut8NxdsX+nbLVObsBAXBw+"
    "mijU+CZX5WGF4RWSz/bwnLe5cDZxHMXV7V4fhrWNfUYXVty6OeIXHT2vdUGHVniaJwDcIrIwD9wFmp9dFfU2J+Nmzi9DUxFun2rm"
    "Btu9yAouOXymZY/DVOKeGadhbDGzTbP5T7jdazseMpEtLhsb2C/mbTk3HqV2HxM9RTSHxSKA0pa05IWRlxN+cl/L7LWxzxJg9DQx"
    "miibHxrBshjJy6fLqNetwokm9Ju/bk6mLF65uVmFNpQ8X4j25G27ErVPhqrpqZ0lXiggBGbhMeTcdwtjEa3F8VP+li+Pa0eYGS1+"
    "fyuO3sufxOuxhjgysp5IHkWAmBAA7CwC3xl+GOVny9uM8IyxyQnIb6AXB9RZY34jUccyvBvJZrzYHN3WoKWpm88lZDH6FeJqJ4Y5"
    "0MnxJbu1rtVbUvtWWz0sZ62eocH09S1kgABYxwBFjputuCuxdkDo3kuif5i4G1+vYqgp8LqJXh0zRCzmNz6equqbB8QbdtEZoI2/"
    "M+Q5W/TZRdYzUqZ5W70v8DqMPdZ+IOdK8+XhhvyNB7X19rK9qcO8L1zDNBCGSC7uQOQbuuP1C4aspa6kv/qYp3A6uDLZewI1Woyo"
    "nMrIBTymZ2jWxnNfssrLl6raWY+47WPw1Tvc18NfLUxyatY5weGdNrXVPjfhzGY3l076eVlrRxH7IjpZpV/4boqimqKduLYtSUMU"
    "jcvwxqAZLO01LNG7/eOivcVxfC8GqJI6eB8tVF5eLO4y/QuuSfRVnljey+OU6cf4d8AVNXAZsVkFHC7QNjsXO9Ty9Bc+i7L4Lw54"
    "To5X0dOKqYNAHFGzrX15nv00XL//AFVWVFTw6dz5pCLWZYEe+w/Eqn8Q1nidj5czY/h8tniM3IaNwb62vvZNZ53s3jjOl1j3jDFa"
    "l74mEsjJAbDA0Mtp9B+JXLuoPEGLO4EcRIIuIWv+UdSenqsVBJV1TiGzx00TNXyuba3pfdeMQxR0bXx0NTUSPfbNK5+UG22gWmOF"
    "3qe2eWU1u+mxBgtFRF/xVW59RCcpjjAtmO4BPTmV0XhKWkoBVy4f9litQ4Mje5+Z+T+Vp5Ek6kcguJwunxHEqoR/EuawEGRzQBa/"
    "fqVbYzTPpmDMGkMs0FpBH+aJnhbfC3umGck8pOosfGtRPLHQU88wMlnF8j35naOItfci99+yrPiG0MTJaSvkMpNso5Ab6j8lTyPf"
    "IGB7rhgs0dBe6g8l18f09xklrm5Ofytsi/j8UYiwZZCydtrWlYHXHRbz8dppqCKjr6GM0khdII43cNuY87DbZciF6e57w3M4nKLN"
    "vyHRXv0+O+ulZz5fPbpcRo8Dnw0zYTFVCqZdz484e0NA31167LmSVLHvYCGPLQRY2Nl5WvHjljNW7ZZ5Y5XcmkoiLRQS6IglFClA"
    "REQEREBERAUIpQFCapyQEREBSihBKhEQSiIgIiICIiAiIghSiICIiAiKEEooUhAREQQiIgL0vKIIUoiAiIgIiICIiAiIgIiICKVC"
    "AiIgeiIiAiIgIiICIiApUIglERAREQFCIgJ6oiApso1UoIRSoQEsllKCEUqEBERBBREQegskboRE+N8IfnI+9YD2WIbIouMymqmW"
    "y7jIxwjBbG0NYd27j8VZ4PhdTWwyvgpGxw2IdISMrj0sf0VQtukr5oGCFz3up73MYda65+Xi/H8J224+T8vyvTxJh1LG2Rk7jHO1"
    "2VzXXGU9gsNPI6ngfAJBJA43yO2af5geRXquqH1lU+ol+Z1tL32WGw6Ks4srO1ry4y9OiofEMzIGx0lUSWAOdFmIOgsbdV2FP4hx"
    "XFHw01NXy0fwjWvlc05JJiR952psBa1tOfRfKxG3MHWAcDcEbhdHhuONja01eds0TQI542Ak25OHMW0WHN9PnMfx7bcXPjcvyXPi"
    "mSWARV7XzVJc7JI6Ya9QHE6nnbdUNTimGVMQZU4e0PJAzN1sOeh1/FaviLGcRxxggcIoKYEOMTLuLiL2JPa+ypoYHw7TSX6cvoVX"
    "j4cscfy9rcnNjcuvTs6OedrXMwivggaBlDXQtbf05rZdh/jYt4kEvxUTQSeBJy9CuQjnkY3zCNxvva35KzpcfqYKY00VRNBGZGyE"
    "NdmaSOo6aq2XFnPhGPLhflYyz11A1v8AGMUqaO4vwRmc/wDHyhVcmMCUujoXYhUGxsHzBgA9tV0UXjKR4bHVcCrjAtw5WgtI6WOy"
    "26ePwpishe/DYsIlBvxaV7xcdgAQT7BYdz+Ua+/4188fJjwcR9q0E3sHX/NepIcbrJIzNEHWGhNm/kvob/DXh4yeTxPUSF2rOIW2"
    "HrbUfRYpvDGJQxtNNS0tTG/RsjaoO/B5H5K3n/ivh/rkqKeuwyRr23Dx/wC27N+S6SHxaPPFXSCdj25clTFoz0Gg+q16uj/hxLsR"
    "bW0pvpw6S7CezrkKsOJ4IZLSUdXWHmXyNYPoAk3l8J3MflbtZ4RrJTBJLSiRovmYDER12dY+ys4cG8EwGLPWSOdJoG/FWt62H6rl"
    "34lReVlHQU1MOWZmb6kr1nrwHO/iOGRNcNBnBP4DRLjlDyxdFW0tPSh38HkpvmIaZsznD35rm54/ENdMWlkVSNgInEgfhYKlrJKz"
    "Pl+LjnG5LHOt+i692FQR4XFDPVyNj4bXlgf5A8i5FuuvJMp9uS5fJjfO6nwYf4QxSSE1OJVUdLAN2t1NvU/oFYV7fC2HUz6WiY+S"
    "RzMvxDzch3W1tR2uFSYljOIOijpauomIiaGN4vzcPdoJGp9+y5ySaQtyZiQOZ3/stcOO5dxlnnMeqzVtXI+cnM5wAAytAb6X5aLD"
    "iuJ4liNUZJCxjTplzb+qwNAabtaAfRZoWsdI3iO4bTu4NuQPRbfZvyxvLPhmwStq6SqY9kbGZNiDv2ss2K4hVT5abivLY3lxDhoS"
    "onqYI2mKijLQfmlf87uw6BaSnHh3d0y5rJqLjBMTbTzxmspop4wfM1osXjpdX0zvCtfKDDhU8bS05msID83Ii1hb1BXE3XvjS2tx"
    "HfVRl9Pd7xuk4881rKbWNHiNRhUj4oWx+WQnzNuQ4aXBC1a+umrXAy5QBc2bzPVat0XROPHflrth55a8d9IREWigFKIgIiICIiAi"
    "IgIpRBClEQEREBERARFCAiIgKURAREQFClQgIERBKIiAiIgIiICIhQERCgKFKICIiAiIghERA0RQl0EoiICIiAiIgIikIIUoiAiI"
    "ghERAREQEREBERAREQEREEhFClAREQEREEKURAREQFClQglFClAREQERQgIiICIiAiFEEIpUICIpQQpREHoySHTO63qvCKUk0b2j"
    "2QAXBIuOYva6lEGy2piYzLHQ07T/ADPaXn8VjNTNcESFttg3y2+iwoqeGK3lWy6vrHZc1TI7Kbi7r2R9fWOLfty0AWAaLD1t1Wsi"
    "fbw/R55ftusxbEWNLWVcjAbfK62xutxniStOlXT0dc3nx6dpcf8AuAuqVLKPtYfpP3M/2uX4hgczTxcDfBJr5qapLR9CCqZwub2Q"
    "BSrY4zH0rcrfYNOS3qfFK2F8bhMZOELMEozhvoCtFSmWOOXVhMrj3GSonlqJXSzPL3uOpKxqFKmSSaiLbe6iylFKkQiIgIiICIiA"
    "iIghFNkQEREBERAUooQEKIgBSiICIiAoUoghCpUICKVCApUKUBERAUFEQEREAKVCIJREQEREBERAUIUQSiIgIihAREQEREEIiICl"
    "EQEREBERARFKAiIgKFKWQQiFCgIiICIiAiKEEqFKFBHNSoRBKKUsghEUoIUoiAnqiIF0REBQpUFAuiIglFAUoIRSoQEUKUBFNkQQ"
    "pRQgIpUIIUoiAoUoghSEUoPKlECAiIgIpUWQFClEEKVAUoCIiAiIgIETkgIiICIVNkEIiICIiCVCIgIimyAoUoghEshQEUpZBClS"
    "VCAgRED2RSoQEREBEUoIRSoQQilQgIilBCKUIQQimyICIiAl0UWQSoUhQgIpRBClEQERCghQpUIF0RCghSoKDVB//9k="
)
