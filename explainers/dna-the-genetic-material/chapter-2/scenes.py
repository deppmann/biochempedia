"""How One Strand Specifies Another — DNA Is the Genetic Material, Chapter 2.

COLOR MAP, carried from Chapter 1
BLUE: DNA and the parental strands. GOLD: the question and emphasis (protein in Chapter 1).
GREEN: outlines of newly built DNA. TEAL: the density apparatus and the hybrid band.
GREY: the bench and neutral guides. Dark blue and pale green identify the density markers.
"""
from bp_parts import *  # noqa: F401,F403


LESSON_TITLE = "DNA Is the Genetic Material"
CHAPTER_TITLE = "How One Strand Specifies Another"
HOOK_QUESTION = "How can DNA make a copy?"
PREDICT_QUESTION = "Which blocks fill the empty rail?"
TEMPLATE = "GATTAC"
COMPLEMENT = TEMPLATE.translate(str.maketrans("ATGC", "TACG"))
HEAVY = "#397CAD"
LIGHT = "#BBE6A8"
GEN_X = (-4.18, 0, 4.18)
OBS_X = (-1.6, 1.6)
DAUGHTER_X = (-3.16, 3.16)
BAND_Y = {"heavy": -2.27, "hybrid": -0.55, "light": 1.08}
BAND_COLOR = {"heavy": HEAVY, "hybrid": TEAL, "light": LIGHT}
SAMPLES = ((32, 32, 18, 18), (19, 19, 31, 31))
BASE_NAMES = ("adenine", "thymine", "guanine", "cytosine")


def bench():
    """The softly lit Chapter 1 bench, with a fixed background."""
    return RoundedRectangle(
        corner_radius=0.28, width=13.0, height=6.25, stroke_width=0,
        fill_color=GREY, fill_opacity=0.16,
    ).set_z_index(-20)


def schematic():
    return scope_tag(size=28, color=TEXT)


def heading(text, size=34, color=TEXT, y=3.26):
    return fit_text(text, max_w=11.8, size=size, color=color).move_to([0, y, 0])


def title_lines():
    return VGroup(
        T(LESSON_TITLE.upper(), 26, TEXT),
        fit_text(CHAPTER_TITLE, max_w=11.8, size=47, font=TITLE_FONT),
        Line(LEFT * 0.8, RIGHT * 0.8, color=GOLD, stroke_width=4),
    ).arrange(DOWN, buff=0.18).move_to([0, 2.25, 0])


def block(base, width=1.35, height=1.20, color=BLUE, labelled=True, closed=True):
    box = RoundedRectangle(
        corner_radius=min(width, height) * 0.14, width=width, height=height,
        stroke_color=color, stroke_width=3.6 if labelled else 3,
        fill_color=color, fill_opacity=(0.33 if color == BLUE else 0.13) if closed else 0.04,
    )
    if labelled and base:
        return VGroup(box, T(base, 42, TEXT, weight=BOLD).move_to(box))
    return VGroup(box)


def rail(y, direction, x=0, span=9.95, color=BLUE, width=13):
    left, right = x - span / 2, x + span / 2
    a, b = (left, right) if direction == 1 else (right, left)
    return Arrow([a, y, 0], [b, y, 0], buff=0, color=color,
                 stroke_width=width, tip_length=0.30, max_stroke_width_to_length_ratio=12)


def strand(sequence, y, direction, *, color=BLUE, x=0, scale=1.0, labelled=True, ends=False):
    """Tiles and their outward backbone, with fixed horizontal landmarks."""
    backbone = rail(y + direction * 0.79 * scale, direction, x=x, span=9.95 * scale,
                    color=color, width=13 if labelled else 7)
    bases = VGroup(*[
        block(sequence[i] if sequence else "", 1.35 * scale, 1.20 * scale,
              color=color, labelled=labelled, closed=bool(sequence))
        .move_to([x + (i - 2.5) * 1.57 * scale, y, 0])
        for i in range(6)
    ])
    result = VGroup(backbone, bases)
    marks = VGroup()
    if ends:
        left, right = ("5′", "3′") if direction == 1 else ("3′", "5′")
        for edge, label in ((-1, left), (1, right)):
            marks.add(T(label, 32, TEXT).move_to([x + edge * 5.56 * scale, y, 0]))
        result.add(marks)
    result.backbone, result.bases, result.marks = backbone, bases, marks
    return result


def duplex(gap=0.71, example=False, masked=False):
    top, bottom = ("TACGGT", "ATGCCA") if example else (TEMPLATE, COMPLEMENT)
    rows = VGroup(strand(top, gap, 1), strand(bottom, -gap, -1))
    if masked:
        for row in rows:
            for i in (2, 3, 4, 5):
                row.bases[i].remove(row.bases[i][1])
    return rows


def prediction_strands(answer=False):
    return VGroup(
        strand(TEMPLATE, 1.03, 1, ends=True),
        strand(COMPLEMENT if answer else "", -1.03, -1, color=GREEN, ends=True),
    )


def tile_boxes(row):
    return VGroup(*(VGroup(tile[0]) for tile in row.bases))


def focus_cups(row):
    for tile in row.bases:
        tile[0].set_stroke(width=9).set_fill(GREEN, 0.16)
    return row


def predict_question():
    return question_card(PREDICT_QUESTION, size=34, y=-2.72).question


def daughter(index, y=0.10, scale=0.53, x=None):
    if x is None:
        x = DAUGHTER_X[index]
    return VGroup(
        strand(TEMPLATE, y + 0.76 * scale, 1, color=BLUE if index == 0 else GREEN,
               x=x, scale=scale, labelled=False),
        strand(COMPLEMENT, y - 0.76 * scale, -1, color=GREEN if index == 0 else BLUE,
               x=x, scale=scale, labelled=False),
    )


def scan_direction(row, color):
    return ShowPassingFlash(
        Line(row.backbone.get_start(), row.backbone.get_end(), color=color, stroke_width=17),
        time_width=0.42,
    )


def emphasize(bases, width=8):
    return [base[0].animate.set_stroke(width=width) for base in bases]


def read_strand(scene, row, *, reverse, run_time):
    """Read the bases from the 5′ end, highlighting adjacent blocks in order."""
    color, resting, lit = (GREEN, 0.24, 0.57) if reverse else (BLUE, 0.33, 0.72)
    halves = (row.bases[3:], row.bases[:3]) if reverse else (row.bases[:3], row.bases[3:])
    first, second = ([b[0] for b in half] for half in halves)
    scene.play(*[b.animate.set_fill(color, lit) for b in first], run_time=run_time * 0.28)
    scene.play(*[b.animate.set_fill(color, resting) for b in first],
               *[b.animate.set_fill(color, lit) for b in second], run_time=run_time * 0.44)
    scene.play(*[b.animate.set_fill(color, resting) for b in second], run_time=run_time * 0.28)


def composition_axes():
    return Plot(box=(-5.3, 6.1, -2.23, 2.45), xr=(-0.62, 3.62), yr=(0, 38),
                yticks=[(0, "0"), (10, "10"), (20, "20"), (30, "30")],
                color=GREY, size=28)


def composition_bar(index, value, axes):
    bottom, top = axes.pt(index, 0), axes.pt(index, value)
    return RoundedRectangle(
        corner_radius=0.10, width=2.10, height=top[1] - bottom[1], color=BLUE,
        stroke_width=4, fill_color=BLUE, fill_opacity=0.49,
    ).move_to((bottom + top) / 2)


def sample_tag(number):
    return T(f"Sample {number} · schematic", 28, TEXT).move_to([0, -3.32, 0])


def composition(sample):
    axes = composition_axes()
    bars = VGroup(*[composition_bar(i, value, axes) for i, value in enumerate(SAMPLES[sample - 1])])
    names = VGroup(*[T(name, 28, TEXT).move_to(axes.pt(i, 0) + DOWN * 0.48)
                     for i, name in enumerate(BASE_NAMES)])
    numbers = VGroup(*[M(f"{value}%", 30, TEXT).next_to(bar, UP, buff=0.16)
                       for value, bar in zip(SAMPLES[sample - 1], bars)])
    labels = VGroup(heading("Base composition (%)"), names, numbers, sample_tag(sample))
    return axes, bars, labels


def compare_tops(bars, color=TEXT):
    a, b = (bar.get_top() + DOWN * 0.17 for bar in bars)
    return DashedLine(a, b, dash_length=0.13, dashed_ratio=0.63, color=color, stroke_width=4.2)


def strand_pair(x, y, colors, width=2.0, height=0.24, gap=0.12):
    """Bars represent a duplex, with its two strands always travelling together."""
    return VGroup(*[
        RoundedRectangle(corner_radius=height * 0.32, width=width, height=height,
                         stroke_width=3, stroke_color=color, fill_color=color,
                         fill_opacity=0.82 if color in (HEAVY, BLUE) else 0.40)
        .move_to([x, y + offset * (height + gap) / 2, 0])
        for offset, color in zip((1, -1), colors)
    ])


def tube(x, width=3.16):
    return RoundedRectangle(
        corner_radius=0.40, width=width, height=4.25, stroke_color=TEAL,
        stroke_width=4, fill_color=TEAL, fill_opacity=0.34,
    ).move_to([x, -0.72, 0])


def band(x, level, share=1.0, width=2.34):
    return RoundedRectangle(
        corner_radius=0.095, width=width * share, height=0.48, stroke_width=0,
        fill_color=BAND_COLOR[level], fill_opacity=1,
    ).move_to([x, BAND_Y[level], 0])


def tube_head(text, x, y=2.76):
    return T(text, 29, TEXT).move_to([x, y, 0])


def density_pattern(xs, start=0, width=3.16):
    entries = (
        ("Before transfer", (("heavy", 1.0),)),
        ("Generation 1", (("hybrid", 1.0),)),
        ("Generation 2", (("hybrid", 0.5), ("light", 0.5))),
    )
    return VGroup(*[
        VGroup(tube(x, width), tube_head(name, x),
               VGroup(*[band(x, level, share, width=width - 0.82) for level, share in levels]))
        for x, (name, levels) in zip(xs, entries[start:])
    ])


def deposit(scene, pair, dest, run_time, slide=True):
    """Let a strand pair settle, then resolve the pair into its density band."""
    if slide:
        scene.play(pair.animate.move_to(dest), run_time=run_time * 0.81, rate_func=smooth)
    scene.play(ReplacementTransform(pair, dest), run_time=run_time * (0.19 if slide else 1))


def predicted_tubes():
    return VGroup(*(tube(x) for x in DAUGHTER_X))


def marked_pairs(y=2.15):
    return VGroup(strand_pair(DAUGHTER_X[0], y, (HEAVY, LIGHT)),
                  strand_pair(DAUGHTER_X[1], y, (LIGHT, HEAVY)))


class BenchScene(SpokenScene):
    def setup(self):
        super().setup()
        self.add(bench())


class S01Hook(BenchScene, TitleCard):
    LESSON = LESSON_TITLE
    TITLE = CHAPTER_TITLE

    def construct(self):
        paths = VGroup(
            Arrow([-6.43, 0.65, 0], [-2.70, -0.15, 0], buff=0, color=BLUE, stroke_width=12),
            Arrow([-6.43, -1.33, 0], [-2.70, -0.26, 0], buff=0, color=BLUE, stroke_width=12),
        )
        title = title_lines()
        picture = duplex(example=True)
        question = heading(HOOK_QUESTION, 42, GOLD, y=2.65)
        self.add(title)
        self.at("The first film")
        self.play(AnimationGroup(*[GrowArrow(path) for path in paths], lag_ratio=0.24), run_time=1.22)
        self.at("inherited information")
        self.play(paths.animate.shift(RIGHT * 0.42), run_time=1.17)
        self.play(ReplacementTransform(paths, VGroup(*(r.backbone for r in picture))), run_time=1.65)
        self.at("How can DNA")
        self.play(swap(title, question, run_time=0.78))
        self.at("the clue is", lead=2.08)
        self.play(
            AnimationGroup(*[
                FadeIn(VGroup(picture[0].bases[i][0], picture[1].bases[i][0]), scale=0.81)
                for i in range(6)
            ], lag_ratio=0.34), run_time=4.0,
        )
        self.at("matching rule", lead=0.2)
        self.play(AnimationGroup(*[
            AnimationGroup(*emphasize([picture[0].bases[i], picture[1].bases[i]], 8))
            for i in range(6)
        ], lag_ratio=0.42), run_time=3.12)
        self.at("carry the first", lead=0)
        self.play(FadeIn(schematic()), *emphasize([*picture[0].bases, *picture[1].bases], 3.6), run_time=0.78)
        self.at("a picture made", lead=0.65)
        self.play(AnimationGroup(*[
            FadeIn(VGroup(picture[0].bases[i][1], picture[1].bases[i][1]))
            for i in range(6)
        ], lag_ratio=0.48), run_time=2.9)
        self.finish()


class S02Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = CHAPTER_TITLE

    def construct(self):
        picture = duplex(example=True)
        question = heading(HOOK_QUESTION, 42, GOLD, y=2.65)
        self.add(bench(), picture, schematic(), question)
        card = title_lines()
        self.play(swap(question, card, run_time=0.65),
                  picture.animate.set_opacity(0.26), run_time=0.65)
        self.wait(0.53)
        self.play(FadeOut(card), Transform(picture, duplex(example=True)), run_time=0.82)


class S03Composition(BenchScene):
    def construct(self):
        picture = duplex(example=True)
        axes, bars, labels = composition(1)
        title, names, numbers, sample = labels
        tag = schematic()
        self.add(picture, tag)
        self.at("Start with base composition")
        self.play(FadeOut(VGroup(picture[0].bases, picture[1].bases, tag)), run_time=0.45)
        self.play(ReplacementTransform(VGroup(picture[0].backbone, picture[1].backbone), axes),
                  FadeIn(title), FadeIn(sample), run_time=1.05)
        self.at("the percentages of")
        seeds = VGroup(*[block(base).move_to(axes.pt(i, 10)) for i, base in enumerate("ATGC")])
        self.play(AnimationGroup(*[FadeIn(seed, shift=UP * 0.42) for seed in seeds], lag_ratio=0.52),
                  run_time=3.18)
        self.at("Across double stranded", lead=0.45)
        self.play(AnimationGroup(*[FadeOut(seed[1]) for seed in seeds], lag_ratio=0.24), run_time=0.58)
        self.play(AnimationGroup(
            AnimationGroup(*(ReplacementTransform(seeds[i][0], bars[i]) for i in (0, 1))),
            AnimationGroup(*(ReplacementTransform(seeds[i][0], bars[i]) for i in (2, 3))),
            lag_ratio=0.27), FadeIn(names), run_time=1.65)
        self.at("adenine lies close")
        matches = [compare_tops(bars[:2]), compare_tops(bars[2:])]
        self.play(Create(matches[0]), FadeIn(numbers[:2]),
                  *[b.animate.set_fill(BLUE, 0.77) for b in bars[:2]], run_time=1.55)
        self.at("guanine lies close")
        self.play(Create(matches[1]), FadeIn(numbers[2:]),
                  *[b.animate.set_fill(BLUE, 0.77) for b in bars[2:]], run_time=1.64)
        self.at("explain both matches", lead=0.4)
        self.play(*[b.animate.set_fill(BLUE, 0.49) for b in bars], run_time=0.92)
        self.at("different samples", lead=0.5)
        _, second, second_labels = composition(2)
        self.play(FadeOut(numbers), FadeOut(VGroup(*matches)), FadeOut(sample), run_time=0.47)
        self.play(*[ReplacementTransform(a, b) for a, b in zip(bars, second)],
                  FadeIn(second_labels[3]), run_time=1.67)
        self.play(FadeIn(second_labels[2]), run_time=0.60)
        self.finish()


class S04Pairing(BenchScene):
    def construct(self):
        axes, bars, labels = composition(2)
        final = duplex(masked=True)
        top, bottom = final
        self.add(axes, bars, labels)
        self.at("Place two blue rails")
        self.play(FadeOut(labels), run_time=0.44)
        self.play(FadeOut(axes), ReplacementTransform(bars[:2], top.backbone),
                  ReplacementTransform(bars[2:], bottom.backbone), run_time=1.54)
        self.at("running in opposite")
        self.play(scan_direction(top, TEXT), run_time=0.86)
        self.play(scan_direction(bottom, TEXT), run_time=0.86)
        self.at("canonical Watson Crick", lead=0.25)
        at, gc = 1, 0
        cups = {i: block("", closed=False).move_to(bottom.bases[i]) for i in (at, gc)}
        self.play(FadeIn(VGroup(*cups.values())), run_time=0.65)
        for i, cue in ((at, "adenine pairs"), (gc, "guanine pairs")):
            self.at(cue, lead=0.50)
            self.play(FadeIn(top.bases[i], shift=LEFT * 0.17), run_time=0.62)
            self.play(ReplacementTransform(cups[i], bottom.bases[i][0]), run_time=0.64)
            self.play(FadeIn(bottom.bases[i][1]), run_time=0.46)
        self.at("The paired blocks")
        self.play(AnimationGroup(*[
            FadeIn(VGroup(top.bases[i], bottom.bases[i]), shift=UP * 0.13)
            for i in (2, 3, 4, 5)
        ], lag_ratio=0.38), run_time=2.72)
        self.at("rails are schematic", lead=0.46)
        self.play(FadeIn(schematic()), run_time=0.63)
        self.play(AnimationGroup(*[
            AnimationGroup(*emphasize([top.bases[i], bottom.bases[i]], 7))
            for i in range(6)
        ], lag_ratio=0.50), run_time=1.63)
        self.play(*emphasize([*top.bases, *bottom.bases], 3.6), run_time=0.50)
        self.finish()


class S05Predict(BenchScene):
    def construct(self):
        original = duplex(masked=True)
        top, empty = prediction_strands()
        tag = schematic()
        self.add(original, tag)
        self.at("unzip one short", lead=0.8)
        self.play(original[0].animate.shift(UP * 0.32), original[1].animate.shift(DOWN * 0.78),
                  run_time=1.91)
        self.at("leaving its partner")
        self.play(FadeOut(original[1], shift=DOWN * 0.26), run_time=0.78)
        self.remove(original[0])
        self.add(top.backbone, *(b[0] for b in top.bases), top.bases[0][1], top.bases[1][1])
        self.play(FadeIn(top.marks), run_time=0.66)
        self.at("old blocks remain")
        self.play(AnimationGroup(*[FadeIn(b[1]) for b in top.bases[2:]], lag_ratio=0.40),
                  *[b[0].animate.set_fill(BLUE, 0.59) for b in top.bases], run_time=1.36)
        self.at("New blocks will")
        self.play(AnimationGroup(*[FadeIn(slot, shift=DOWN * 0.3) for slot in empty.bases],
                                 lag_ratio=0.36),
                  *[b[0].animate.set_fill(BLUE, 0.33) for b in top.bases], run_time=1.47)
        self.play(GrowArrow(empty.backbone), FadeIn(empty.marks), run_time=0.85)
        self.at("Predict the new")
        self.play(FadeIn(predict_question()), run_time=0.54)
        self.at("the sequence shown", lead=0.48)
        read_strand(self, top, reverse=False, run_time=2.42)
        self.at("adenine selects", lead=0.32)
        a_tiles = [top.bases[i][0] for i, base in enumerate(TEMPLATE) if base == "A"]
        self.play(*[b.animate.set_fill(BLUE, 0.72).set_stroke(width=9) for b in a_tiles], run_time=1.22)
        self.at("guanine selects", lead=0.34)
        self.play(*[b.animate.set_fill(BLUE, 0.33).set_stroke(width=3.6) for b in a_tiles],
                  top.bases[0][0].animate.set_fill(BLUE, 0.72).set_stroke(width=9), run_time=1.41)
        self.at("Which blocks fill")
        self.play(top.bases[0][0].animate.set_fill(BLUE, 0.33).set_stroke(width=3.6),
                  scan_direction(empty, LIGHT), run_time=1.26)
        self.at("the empty rail", lead=0.40)
        self.play(AnimationGroup(*[b[0].animate.set_stroke(width=9).set_fill(GREEN, 0.16)
                                   for b in empty.bases], lag_ratio=0.23),
                  run_time=self.narration_s + 0.4 - self.elapsed(), rate_func=linear)
        self.finish()


class S06Pause(PredictPause):
    QUESTION = PREDICT_QUESTION
    SECONDS = 4.5

    def construct(self):
        self.add(self.backdrop(), predict_question())
        self.wait(self.SECONDS)

    def backdrop(self):
        top, empty = prediction_strands()
        return VGroup(bench(), top, focus_cups(empty), schematic())


class S07Reveal(BenchScene):
    def construct(self):
        top, empty = prediction_strands()
        answer = prediction_strands(answer=True)[1]
        question = predict_question()
        tag = schematic()
        self.add(top, focus_cups(empty), question, tag)
        for tile in answer.bases:
            tile[0].set_fill(GREEN, 0.24)
        self.at("Each position admits")
        first = answer.bases[0]
        self.remove(question)
        self.play(ReplacementTransform(empty.bases[0][0], first[0]),
                  FadeIn(first[1]), run_time=0.17, rate_func=linear)
        self.play(AnimationGroup(*[
            AnimationGroup(
                ReplacementTransform(empty.bases[i][0], answer.bases[i][0]),
                FadeIn(answer.bases[i][1], shift=DOWN * 0.46),
            ) for i in range(1, 6)
        ], lag_ratio=0.80), run_time=3.30)
        self.at("The second rail")
        compare = [
            AnimationGroup(*emphasize([top.bases[i], answer.bases[i]], 8))
            for i in range(6)
        ]
        self.play(AnimationGroup(*compare, lag_ratio=0.53), run_time=2.7)
        self.play(*emphasize([*top.bases, *answer.bases], 3.6), run_time=0.75)
        self.at("Reverse the reading", lead=0.3)
        read_strand(self, answer, reverse=True, run_time=1.76)
        self.at("the two strands", lead=0.1)
        read_strand(self, top, reverse=False, run_time=1.29)
        read_strand(self, answer, reverse=True, run_time=1.12)
        self.at("both old rails", lead=0.66)
        self.play(FadeOut(VGroup(empty.backbone, empty.marks, answer.bases)), FadeOut(top.marks),
                  run_time=0.46)
        parent = strand(COMPLEMENT, -1.03, -1)
        self.play(FadeIn(parent), run_time=0.36)
        children = (daughter(0), daughter(1))
        self.play(FadeOut(VGroup(*(b[1] for b in top.bases), *(b[1] for b in parent.bases))),
                  run_time=0.30)
        self.play(
            ReplacementTransform(VGroup(top.backbone, tile_boxes(top)), children[0][0]),
            ReplacementTransform(VGroup(parent.backbone, tile_boxes(parent)), children[1][1]),
            run_time=1.12,
        )
        self.at("each can guide", lead=0.2)
        for child, i in zip(children, (1, 0)):
            self.play(GrowArrow(child[i].backbone),
                      AnimationGroup(*[FadeIn(b) for b in child[i].bases], lag_ratio=0.25),
                      run_time=1.29)
        self.at("two matching duplexes", lead=1.43)
        self.play(AnimationGroup(*[
            AnimationGroup(scan_direction(child[0], TEXT), scan_direction(child[1], TEXT))
            for child in children
        ], lag_ratio=0.75), run_time=2.48)
        self.finish()


class S08Prediction(BenchScene):
    def construct(self):
        children = (daughter(0), daughter(1))
        self.add(*children, schematic())
        self.at("That is a copying")
        bars = VGroup(strand_pair(DAUGHTER_X[0], 0.30, (BLUE, GREEN), width=4.45, height=0.66, gap=0.35),
                      strand_pair(DAUGHTER_X[1], 0.30, (GREEN, BLUE), width=4.45, height=0.66, gap=0.35))
        self.play(ReplacementTransform(children[0], bars[0]), ReplacementTransform(children[1], bars[1]),
                  run_time=2.45)
        self.at("It predicts that")
        legend = VGroup(heading("Copying proposal", 34, y=2.73))
        self.play(FadeIn(legend), run_time=0.6)
        self.at("keeps one old")
        self.play(bars[0][0].animate.set_fill(BLUE, 0.94), bars[1][1].animate.set_fill(BLUE, 0.94),
                  run_time=1.4)
        self.at("receives one new")
        self.play(bars[0][1].animate.set_stroke(width=9), bars[1][0].animate.set_stroke(width=9),
                  run_time=1.55)
        self.at("Give old strands")
        heavy = chip("heavy", BLUE, size=30, pad=0.15)
        heavy[0].set_fill(HEAVY, 0.45).set_stroke(HEAVY, 4)
        heavy[1].set_color(TEXT)
        place_label(heavy, bars[0][0], dirs=(UP,), buff=0.25)
        self.play(FadeIn(heavy), bars[0][0].animate.set_color(HEAVY),
                  bars[1][1].animate.set_color(HEAVY), run_time=1.56)
        self.at("new strands a light")
        light = chip("light", LIGHT, size=30, pad=0.15)
        place_label(light, bars[1][0], dirs=(UP,), buff=0.25)
        self.play(FadeIn(light), bars[0][1].animate.set_stroke(LIGHT, 4),
                  bars[1][0].animate.set_stroke(LIGHT, 4), run_time=1.42)
        self.at("Their combined density")
        apparatus, pairs = predicted_tubes(), marked_pairs()
        self.play(FadeOut(legend), FadeOut(VGroup(heavy, light)), run_time=0.45)
        self.play(ReplacementTransform(bars[0], pairs[0]), ReplacementTransform(bars[1], pairs[1]),
                  FadeIn(apparatus), run_time=1.58)
        levels = VGroup(T("Light", 29, LIGHT).move_to([0, BAND_Y["light"], 0]),
                        T("Heavy", 29, BLUE).move_to([0, BAND_Y["heavy"], 0]))
        self.play(FadeIn(levels), run_time=0.86)
        self.finish()


class S09Bands(BenchScene):
    def construct(self):
        apparatus, pairs = predicted_tubes(), marked_pairs()
        pattern = density_pattern(GEN_X)
        levels = VGroup(T("Light", 29, LIGHT).move_to([0, BAND_Y["light"], 0]),
                        T("Heavy", 29, BLUE).move_to([0, BAND_Y["heavy"], 0]))
        self.add(apparatus, pairs, levels, schematic())
        self.at("Before transfer")
        self.play(FadeOut(pairs), FadeOut(levels), run_time=0.44)
        self.play(ReplacementTransform(apparatus[0], pattern[0][0]),
                  ReplacementTransform(apparatus[1], pattern[1][0]), FadeIn(pattern[2][0]),
                  run_time=1.0)
        labels = VGroup(*(p[1] for p in pattern))
        heavy_pair = strand_pair(GEN_X[0], 2.14, (HEAVY, HEAVY))
        self.play(FadeIn(labels), FadeIn(heavy_pair), run_time=0.6)
        deposit(self, heavy_pair, pattern[0][2][0], 1.63)
        self.at("After one generation")
        old = strand_pair(GEN_X[1], 2.20, (HEAVY, HEAVY), width=2.63, height=0.28, gap=0.12)
        self.play(TransformFromCopy(pattern[0][2][0], old, path_arc=-0.35), run_time=2.50)
        self.at("every duplex should")
        hybrid = strand_pair(GEN_X[1], 2.20, (HEAVY, LIGHT), width=2.63, height=0.28, gap=0.12)
        self.play(FadeOut(old[1], shift=LEFT * 0.55), run_time=0.63)
        self.at("one heavy", lead=0.26)
        self.play(old[0].animate.set_stroke(TEXT, width=5), run_time=0.55)
        self.at("and one light", lead=0.45)
        hybrid[1].set_fill(LIGHT, 0.85)
        self.play(FadeIn(hybrid[1], shift=RIGHT * 1.2),
                  old[0].animate.set_stroke(HEAVY, width=3), run_time=1.34)
        self.at("That gives one", lead=0.44)
        deposit(self, VGroup(old[0], hybrid[1]), pattern[1][2][0], 2.14)
        self.at("After another generation")
        split = strand_pair(GEN_X[2], 2.23, (HEAVY, LIGHT), width=1.1).shift(LEFT * 0.64)
        light = strand_pair(GEN_X[2], 2.23, (LIGHT, LIGHT), width=1.1).shift(RIGHT * 0.64)
        self.play(TransformFromCopy(pattern[1][2][0], split, path_arc=-0.30), run_time=1.36)
        self.at("half the duplexes")
        deposit(self, split, pattern[2][2][0], 1.83)
        self.at("while half contain", lead=0.32)
        self.play(FadeIn(light, shift=UP * 0.28), run_time=0.48)
        deposit(self, light, pattern[2][2][1], 1.68)
        self.finish()


class S10Alternatives(BenchScene):
    def construct(self):
        initial = density_pattern(GEN_X)
        observed = density_pattern(OBS_X, start=1, width=2.60)
        tag = schematic()
        self.add(initial, tag)
        self.at("If parental strands")
        self.play(FadeOut(initial[0]), FadeOut(VGroup(initial[1][1], initial[2][1])), run_time=0.51)
        self.play(ReplacementTransform(VGroup(initial[1][0], initial[1][2]), VGroup(observed[0][0], observed[0][2])),
                  ReplacementTransform(VGroup(initial[2][0], initial[2][2]), VGroup(observed[1][0], observed[1][2])),
                  run_time=0.77)
        obs_labels = VGroup(observed[0][1], observed[1][1])
        left_x, right_x = -4.86, 4.86
        left = VGroup(tube(left_x, 2.60), tube_head("Strands stay\ntogether", left_x, y=2.58))
        self.play(FadeIn(left, shift=LEFT * 0.26), FadeIn(obs_labels), run_time=0.78)
        self.at("separate heavy and light", lead=0.22)
        separate = VGroup(band(left_x, "heavy", share=0.5, width=1.78),
                          band(left_x, "light", share=0.5, width=1.78))
        self.play(GrowFromCenter(separate[0]), run_time=0.77)
        self.play(GrowFromCenter(separate[1]), left[0].animate.set_fill(TEAL, 0.46),
                  run_time=0.77)
        first_gen = T("Generation 1", 28, TEXT).move_to([left_x, 1.81, 0])
        self.at("after the first")
        self.play(FadeIn(first_gen), run_time=0.75)
        self.at("If old material")
        right = VGroup(tube(right_x, 2.60), tube_head("Old material\ndisperses", right_x, y=2.58))
        self.play(FadeOut(VGroup(left, separate, first_gen)), FadeIn(right, shift=RIGHT * 0.26), run_time=1.32)
        blend = band(right_x, "hybrid", width=1.78)
        self.at("one band would")
        self.play(GrowFromCenter(blend), run_time=0.56)
        self.play(blend.animate.shift(UP * 0.74).set_fill(interpolate_color(ManimColor(TEAL), ManimColor(LIGHT), 0.52)),
                  run_time=2.25, rate_func=linear)
        self.at("The observed hybrid", lead=0.22)
        observed_label = heading("Observed", 28, y=3.53)
        self.play(FadeOut(VGroup(right, blend)), FadeIn(observed_label), run_time=0.54)
        self.play(observed[0][2][0].animate.set_stroke(TEXT, width=4), run_time=0.75)
        self.at("followed by hybrid")
        self.play(*[b.animate.set_stroke(TEXT, width=4) for b in observed[1][2]], run_time=1.27)
        self.at("matched strand retention")
        survivors = VGroup(
            strand_pair(OBS_X[0], 2.14, (BLUE, GREEN), width=1.70),
            strand_pair(OBS_X[1] - 0.53, 2.14, (BLUE, GREEN), width=0.88),
            strand_pair(OBS_X[1] + 0.53, 2.14, (GREEN, GREEN), width=0.88),
        )
        self.play(FadeIn(survivors[0], shift=UP * 0.27), run_time=0.65)
        self.play(FadeIn(survivors[1:], shift=UP * 0.27), run_time=0.80)
        self.at("The pattern", lead=0)
        self.play(observed[0][2][0].animate.set_stroke(width=0),
                  *[b.animate.set_stroke(width=0) for b in observed[1][2]],
                  run_time=0.56)
        self.at("is the test", lead=0.56)
        self.play(FadeOut(survivors), FadeOut(observed_label), run_time=0.83)
        self.finish()


class S11Conclusion(BenchScene):
    def construct(self):
        observed = density_pattern(OBS_X, start=1, width=2.60)
        tag = schematic()
        self.add(observed, tag)
        self.at("Pairing does two jobs")
        self.play(FadeOut(VGroup(*(p[1] for p in observed))), run_time=0.34)
        inset = VGroup(*(VGroup(p[0], p[2]) for p in observed))
        self.play(inset.animate.scale(0.24).move_to([3.5, -2.35, 0]), run_time=0.75)
        central = duplex()
        self.play(FadeIn(central, shift=UP * 0.35), run_time=0.84)
        self.at("It explains why", lead=0.65)
        panels = TwoPanel("Matching totals", "Copying a strand", colors=(BLUE, BLUE),
                          top=3.05, bottom=-1.50, width=12.45, gap=0.56, size=32)
        self.play(FadeOut(VGroup(*(tile[1] for row in central for tile in row.bases))), run_time=0.38)
        tallies = VGroup()
        for i, base in enumerate("ATGC"):
            x = -5.16 + i * 1.32
            height = (TEMPLATE.count(base) + COMPLEMENT.count(base)) * 0.68
            tallies.add(VGroup(
                RoundedRectangle(corner_radius=0.08, width=1.0, height=height, stroke_color=BLUE,
                                 stroke_width=4, fill_color=BLUE, fill_opacity=0.50)
                .move_to([x, -0.85 + height / 2, 0]),
                T(base, 30, TEXT, weight=BOLD).move_to([x, -1.19, 0]),
            ))
        old_top, old_bottom = daughter(0, y=1.11, scale=0.44, x=3.25), daughter(1, y=-0.62, scale=0.44, x=3.25)
        self.play(
            FadeIn(panels),
            ReplacementTransform(VGroup(*(tile_boxes(row) for row in central)),
                                 VGroup(*(t[0] for t in tallies))),
            ReplacementTransform(central[0].backbone, old_top[0].backbone),
            ReplacementTransform(central[1].backbone, old_bottom[1].backbone),
            run_time=0.97,
        )
        self.at("complementary bases match", lead=0.20)
        matches = VGroup(compare_tops([tallies[0][0], tallies[1][0]]),
                         compare_tops([tallies[2][0], tallies[3][0]]))
        self.play(FadeIn(VGroup(*(t[1] for t in tallies))), Create(matches[0]), run_time=0.82)
        self.play(Create(matches[1]), run_time=0.88)
        self.at("lets each old", lead=0.33)
        self.play(FadeIn(old_top[0].bases), FadeIn(old_bottom[1].bases), run_time=0.60)
        self.play(AnimationGroup(
            FadeIn(old_top[1], shift=DOWN * 0.14), FadeIn(old_bottom[0], shift=UP * 0.14),
            lag_ratio=0.84), run_time=2.10)
        connector = Line(LEFT * 0.18, RIGHT * 0.18, color=BLUE, stroke_width=4).shift(UP * 0.62)
        self.play(GrowFromCenter(connector), run_time=0.44)
        self.at("The density bands")
        inset_title = T("Strand retention", 28, TEXT).move_to([0.0, -2.68, 0])
        self.play(FadeIn(inset_title), inset.animate.scale(1.12), run_time=1.08)
        self.at("each daughter keeps", lead=0.38)
        for row in (old_top[0], old_bottom[1]):
            self.play(scan_direction(row, TEXT), *[b[0].animate.set_fill(BLUE, 0.84) for b in row.bases],
                      run_time=1.30)
        self.at("They do not test")
        scope = caption("Tests strand retention, not enzyme steps", size=26, y=-2.45).shift(LEFT * 1.1)
        self.play(swap(inset_title, scope, run_time=1.20),
                  *[b[0].animate.set_fill(BLUE, 0.33) for row in (old_top[0], old_bottom[1]) for b in row.bases],
                  run_time=1.20)
        self.play(inset[0][1][0].animate.set_stroke(TEXT, width=3),
                  *[b.animate.set_stroke(TEXT, width=3) for b in inset[1][1]], run_time=1.22)
        self.at("Structure supplied")
        self.play(FadeOut(VGroup(inset, scope)),
                  *[t[0].animate.set_stroke(width=8) for t in tallies], run_time=1.2)
        self.at("Experiment tested", lead=0.32)
        self.play(scan_direction(old_top[1], LIGHT), scan_direction(old_bottom[0], LIGHT), run_time=1.37)
        self.finish()


class S12End(EndCard):
    LINE = "Complementary pairing lets each DNA strand specify a new partner."
