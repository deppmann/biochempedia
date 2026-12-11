"""Word-synced schematics for Long-Read Sequencing."""

from bp_parts import (
    AnimationGroup, Arrow, BOLD, Create, DashedLine, DOWN, EndCard,
    FadeIn, FadeOut, GrowArrow, LEFT, LaggedStart, Line, M, MoveToTarget,
    Rectangle, RIGHT, RoundedRectangle, Scene, SpokenScene, T, TITLE_FONT, VMobject,
    TEXT, TitleCard, UP, VGroup, WHITE, fit_text,
    linear, np, question_card, scope_tag, smooth, squish_rate_func, swap,
)
from kx_manim import TAIL

# Reference palette: steel blue repeat, teal Unique A, purple Unique B,
# coral mismatch, and the neutral blue-gray used for the sequencing fragment.
SLATE = "#11161F"
REPEAT = "#31677E"
UNIQUE_A = "#267D82"
UNIQUE_B = "#7151A0"
FRAGMENT = "#466579"
CORAL = "#FC8074"
MUTED = "#A8B8CC"
GOLD = "#F5D585"
GRAY_READ = "#384353"

REPEAT_BASES = "ACGTA"
A_BASES = "TTCGA"
B_BASES = "GGCTA"
COPY_LEFT = -3.35
COPY_RIGHT = 3.35
SEGMENT = 3.08
TRACK_Y = 1.55
READ_Y = 0.12
ROW_Y = (READ_Y, -0.82, -1.76, -2.70)
PROMPT = "Which read fits only one copy?"


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=32, color=TEXT, **kwargs):
    return T(text, size, color, **kwargs).move_to(point(x, y))


def left_label(text, y, size=33, color=TEXT, x=-6.42):
    return T(text, size, color).move_to(point(0, y)).align_to(point(x, y), LEFT)


def plate(x, y, width, height, fill, edge=None):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.12,
        fill_color=fill, fill_opacity=1,
        stroke_width=2.3 if edge else 0, stroke_color=edge or fill,
    ).move_to(point(x, y))


def schematic():
    tag = scope_tag("Schematic", size=24, color=MUTED)
    return tag.move_to(point(5.89 - tag.width / 2, 3.46))


def stage(scene):
    scene.camera.background_color = SLATE
    tag = schematic()
    scene.add(tag)
    return tag


def segment(x, y, bases, color, *, height=0.72, name=None, size=31):
    box = Rectangle(width=SEGMENT, height=height, stroke_width=0,
                    fill_color=color, fill_opacity=1).move_to(point(x, y))
    letters_y = y - 0.25 if name else y
    letters = VGroup(*(M(base, size, WHITE, weight=BOLD).move_to(
        point(x + (i - 2) * 0.53, letters_y)) for i, base in enumerate(bases))).set_z_index(1)
    group = VGroup(box, letters)
    if name:
        group.add(label(name, x, y + 0.30, 30).set_z_index(1))
    group.box, group.letters = box, letters
    return group


def copy_track():
    """The reference letters and copy labels occupy fixed coordinates."""
    pairs = []
    for number, (x, name, bases, hue) in enumerate(
        ((COPY_LEFT, "Unique A", A_BASES, UNIQUE_A),
         (COPY_RIGHT, "Unique B", B_BASES, UNIQUE_B)), 1
    ):
        repeat = segment(x - SEGMENT / 2, TRACK_Y, REPEAT_BASES, REPEAT,
                         height=1.42, name="Repeat")
        tail = segment(x + SEGMENT / 2, TRACK_Y, bases, hue,
                       height=1.42, name=name)
        pairs.append(VGroup(repeat, tail, label(f"Copy {number}", x, 2.58, 31)))
    return VGroup(*pairs)


def short_read(x, y, color=REPEAT):
    return segment(x, y, REPEAT_BASES, color)


def long_read(x, y, bases=REPEAT_BASES, *, colors=(REPEAT, UNIQUE_B)):
    return VGroup(
        segment(x - SEGMENT / 2, y, bases, colors[0]),
        segment(x + SEGMENT / 2, y, B_BASES, colors[1]),
    )


def read_stack():
    return VGroup(*(long_read(COPY_RIGHT, y) for y in ROW_Y))


def read_tag(text, strip):
    return label(text, strip.get_x(), strip.get_bottom()[1] - 0.39, 31)


def candidates():
    one = short_read(0, -0.92, GRAY_READ)
    two = long_read(0, -2.44, colors=(GRAY_READ, GRAY_READ))
    return VGroup(*(
        VGroup(strip, label(f"Read {number}", -4.88, strip.get_y(), 31))
        for number, strip in enumerate((one, two), 1)
    ))


def prompt():
    return question_card(PROMPT, y=0.24, size=40, color=GOLD).move_to(point(0, 0.24))


def focus(box, color=WHITE):
    return box.animate.set_stroke(color, width=6)


def clear_focus(box):
    return box.animate.set_stroke(width=0)


class S01Question(SpokenScene, TitleCard):
    TITLE = "Long-Read Sequencing"
    LESSON = "Sequencing and Genomes"

    def construct(self):
        stage(self)
        title = label(self.TITLE, 0, 2.69, 55, font=TITLE_FONT)
        rail = Line(point(-6.35, -1.36), point(6.35, -1.36),
                    color=FRAGMENT, stroke_width=9)
        ends = [plate(x, -1.36, 4.10, 1.86, REPEAT) for x in (COPY_LEFT, COPY_RIGHT)]
        names = [label("Repeat", x, -1.36, 38, weight=BOLD) for x in (COPY_LEFT, COPY_RIGHT)]
        fragment = plate(COPY_LEFT, 0.64, 3.10, 1.05, REPEAT)
        mark = label("?", COPY_LEFT + 2.05, 0.64, 57, GOLD, weight=BOLD)
        self.add(title, rail, *ends, *names, fragment, mark)
        self.at("where a repeated")
        travel = RIGHT * (COPY_RIGHT - COPY_LEFT)
        self.play(fragment.animate.shift(travel), mark.animate.shift(travel), run_time=2.22)
        self.at("with long", lead=1.35)
        self.play(fragment.animate.set_x(0), FadeOut(mark, shift=LEFT * COPY_RIGHT),
                  run_time=2.20)
        self.at("a longer strip")
        self.play(fragment.animate.stretch_to_fit_width(6.8).set_fill(FRAGMENT),
                  run_time=2.62)
        self.at("place the repeat")
        self.play(*(focus(end) for end in ends), run_time=0.79)
        self.play(*(clear_focus(end) for end in ends), run_time=0.85)
        self.finish()


class S01bTitle(TitleCard):
    TITLE = "Long-Read Sequencing"
    LESSON = "Sequencing and Genomes"


class S02Read(SpokenScene):
    def construct(self):
        stage(self)
        fragment = plate(-1.95, 1.06, 8.05, 1.72, FRAGMENT)
        fragment_name = label("Single DNA fragment", -1.95, 1.06, 43, weight=BOLD)
        recorded = plate(-1.95, -0.76, 7.85, 1.28, REPEAT)
        letter_spacing = 1.22
        bases = VGroup(*(M(base, 45, WHITE, weight=BOLD).move_to(
            point(-5.12 + i * letter_spacing, -0.76))
            for i, base in enumerate((*REPEAT_BASES, "…")))).set_z_index(1)
        name = label("Read", recorded.get_x(), -2.15, 37, weight=BOLD)
        self.add(fragment, fragment_name)
        self.at("records the order")
        self.play(fragment.animate.set_stroke(WHITE, width=6).set_y(1.48),
                  fragment_name.animate.set_y(1.48), run_time=1.55)
        self.at("single dna fragment")
        self.play(clear_focus(fragment), run_time=1.15)
        self.at("those letters are")
        self.play(FadeIn(recorded), run_time=0.57)
        self.play(LaggedStart(*(FadeIn(base) for base in bases), lag_ratio=0.65),
                  run_time=2.53)
        self.at("called a read")
        self.play(FadeIn(name, shift=UP * 0.12), run_time=0.82)
        self.at("keeping a longer fragment")
        self.play(fragment.animate.stretch_to_fit_width(11.9, about_edge=LEFT),
                  fragment_name.animate.shift(RIGHT * 1.925), run_time=2.89)
        self.at("more letters on one strip")
        continuation = bases[-1]
        for base in "CGT":
            letter = M(base, 45, WHITE, weight=BOLD).move_to(continuation).set_z_index(1)
            self.play(recorded.animate.stretch_to_fit_width(
                          recorded.width + letter_spacing, about_edge=LEFT),
                      continuation.animate.shift(RIGHT * letter_spacing),
                      name.animate.shift(RIGHT * (letter_spacing / 2)),
                      FadeIn(letter, rate_func=squish_rate_func(smooth, 0.43, 1)),
                      run_time=0.55)
        self.finish()


class S03RepeatUnique(SpokenScene):
    def construct(self):
        stage(self)
        track = copy_track()
        one, two = track
        repeat_key = label("Repeat: matches two spots", COPY_LEFT, 0.38, 29)
        unique_key = label("Unique DNA: matches one spot", COPY_RIGHT, 0.38, 29)
        read = short_read(one[0].get_x(), -0.50)
        name = read_tag("Read", read)
        floating = VGroup(read, name)
        self.add(track)
        self.at("the same five")
        self.play(focus(one[0].box), focus(two[0].box), run_time=2.85)
        self.at("that pattern is")
        self.play(FadeIn(repeat_key, shift=UP * 0.10),
                  clear_focus(one[0].box), clear_focus(two[0].box), run_time=1.48)
        self.at("a pattern in only")
        self.play(focus(one[1].box), focus(two[1].box), run_time=2.15)
        self.at("like unique a")
        self.play(FadeIn(unique_key, shift=UP * 0.10), run_time=1.05)
        self.at("a short read holding")
        self.play(clear_focus(one[1].box), clear_focus(two[1].box),
                  FadeIn(floating, shift=UP * 0.24), run_time=1.49)
        self.at("fits copy 1")
        self.play(floating.animate.shift(RIGHT * (COPY_RIGHT - COPY_LEFT)), run_time=2.05)
        self.at("so you cannot place it")
        self.play(floating.animate.shift(LEFT * (two[0].get_x())), run_time=0.93)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        stage(self)
        track, reads = copy_track(), candidates()
        self.add(track)
        self.at("now look at")
        self.play(LaggedStart(*(FadeIn(read, shift=UP * 0.22) for read in reads),
                              lag_ratio=0.47), run_time=2.70)
        self.at("copy 1 sits")
        self.play(focus(track[0][0].box), focus(track[0][1].box),
                  run_time=1.54)
        self.at("copy 2 sits")
        self.play(clear_focus(track[0][0].box), clear_focus(track[0][1].box),
                  focus(track[1][0].box), focus(track[1][1].box),
                  run_time=1.52)
        self.at("which read fits", lead=0.65)
        self.play(clear_focus(track[1][0].box), clear_focus(track[1][1].box),
                  run_time=0.47)
        self.play(FadeIn(prompt(), shift=UP * 0.24, rate_func=linear), run_time=2.90)
        self.finish()


class S05Think(Scene):
    def construct(self):
        stage(self)
        self.add(copy_track(), candidates(), prompt())
        self.wait(4.5)


class S06Reveal(SpokenScene):
    def construct(self):
        stage(self)
        track = copy_track()
        (one, one_name), (two, two_name) = candidates()
        self.add(track, one, one_name, two, two_name)
        self.at("read 1 matches")
        self.play(one_name.animate.set_y(read_tag("Read 1", one).get_y()),
                  two_name.animate.set_y(read_tag("Read 2", two).get_y()), run_time=0.36)
        one.generate_target()
        one.target.move_to(point(track[0][0].get_x(), READ_Y))
        one.target.box.set_fill(REPEAT)
        self.play(MoveToTarget(one), one_name.animate.move_to(read_tag("Read 1", one.target)),
                  run_time=1.01)
        self.at("and copy 2 equally")
        travel = RIGHT * (COPY_RIGHT - COPY_LEFT)
        self.play(one.animate.shift(travel), one_name.animate.shift(travel),
                  two_name.animate.set_x(two.get_x()), run_time=1.34)
        self.at("because it never leaves")
        self.play(one.animate.set_x(-4.85), one_name.animate.set_x(-4.85), run_time=0.82)
        one.generate_target()
        one.target.set_y(-2.58)
        one.target.box.set_fill(GRAY_READ)
        one.target.letters.set_color(MUTED)
        self.play(MoveToTarget(one),
                  one_name.animate.move_to(read_tag("Read 1", one.target)).set_color(MUTED),
                  run_time=1.11)
        self.at("now try read 2")
        two.generate_target()
        two.target.move_to(point(0, READ_Y))
        two.target[0].box.set_fill(REPEAT)
        two.target[1].box.set_fill(UNIQUE_B)
        self.play(MoveToTarget(two), FadeOut(two_name), run_time=1.13)
        self.play(two.animate.move_to(point(COPY_LEFT, READ_Y)), run_time=1.59)
        self.at("purple tail clashes")
        mismatch = label("×", COPY_LEFT + SEGMENT / 2, -0.97, 56, CORAL, weight=BOLD)
        self.play(FadeIn(mismatch, shift=DOWN * 0.14),
                  focus(two[1].box, CORAL), run_time=0.94)
        self.at("with teal unique a")
        self.play(focus(track[0][1].box), run_time=1.28)
        self.at("under copy 2")
        self.play(FadeOut(mismatch), clear_focus(two[1].box),
                  clear_focus(track[0][1].box), run_time=0.38)
        self.play(two.animate.move_to(point(COPY_RIGHT, READ_Y)), run_time=1.42)
        self.at("tail matches unique b")
        tail = two[1]
        self.play(focus(tail.box), focus(track[1][1].box),
                  run_time=1.29)
        self.at("placing that unbroken read")
        self.play(clear_focus(tail.box), clear_focus(track[1][1].box),
                  run_time=1.68)
        # Round the tail to the nearest video frame to preserve the existing cut.
        fps = self.camera.frame_rate
        cut = round((self.narration_s + TAIL) * fps) / fps
        self.wait(cut - self.elapsed() + 0.001)
        self.finish()


class S07Alignment(SpokenScene):
    def construct(self):
        stage(self)
        track, stack = copy_track(), read_stack()
        heading = left_label("Alignment", 3.34, 40)
        name = label("Long reads", -3.0, -1.36, 36, weight=BOLD)
        self.add(track, stack[0])
        self.at("bring more reads")
        self.play(LaggedStart(*(FadeIn(row, shift=RIGHT * 3.9) for row in stack[1:]),
                              lag_ratio=0.64), run_time=3.77)
        self.at("the matching unique b")
        self.play(LaggedStart(focus(track[1][1].box), *(focus(row[1].box) for row in stack),
                              lag_ratio=0.43), run_time=3.60)
        self.at("that stacked view")
        self.play(FadeIn(name, shift=RIGHT * 0.14), run_time=1.05)
        self.at("called an alignment")
        self.play(FadeIn(heading, shift=UP * 0.14), run_time=0.90)
        self.at("all four long reads")
        self.play(LaggedStart(*(focus(row[0].box) for row in stack),
                              lag_ratio=0.36), run_time=2.28)
        self.at("so they stack neatly")
        self.play(clear_focus(track[1][1].box),
                  LaggedStart(*(AnimationGroup(clear_focus(row[0].box),
                                               clear_focus(row[1].box)) for row in stack),
                              lag_ratio=0.30), run_time=1.75)
        self.finish()


class S08Control(SpokenScene):
    def construct(self):
        stage(self)
        track, stack = copy_track(), read_stack()
        row = stack[1]
        g = row[0].letters[2]
        c = M("C", 31, WHITE, weight=BOLD).move_to(g).set_z_index(3)
        heading = left_label("Alignment", 3.34, 40)
        control = left_label("Control", 3.34, 37)
        long_reads = label("Long reads", -3.0, -1.36, 36, weight=BOLD)
        self.add(track, stack, heading, long_reads)
        self.at("came from copy2")
        self.play(focus(track[1][0].box), focus(track[1][1].box), run_time=1.2)
        self.at("the known letters")
        self.play(swap(heading, control, run_time=1.85),
                  *(focus(part.box) for part in track[0][:2]),
                  FadeOut(long_reads, run_time=1.85))
        self.at("first check that")
        self.play(*(clear_focus(part.box) for part in (*track[0][:2], track[1][0])),
                  LaggedStart(*(focus(read[1].box) for read in stack),
                              lag_ratio=0.59), run_time=3.39)
        self.at("then compare each strip")
        self.play(clear_focus(track[1][1].box), focus(track[1][0].box),
                  LaggedStart(*(AnimationGroup(clear_focus(read[1].box), focus(read[0].box))
                                for read in stack),
                              lag_ratio=0.46), run_time=3.21)
        self.at("one letter differs", lead=0)
        error_cell = plate(c.get_x(), c.get_y(), 0.45, 0.55, "#783B41", edge=CORAL)
        error_cell.set_z_index(2)
        known_g = track[1][0].letters[2]
        callout = T("1 differing letter", 35, CORAL).next_to(row[0].box, LEFT, buff=0.72)
        leader = Line(callout.get_right() + RIGHT * 0.16, row[0].box.get_left() + LEFT * 0.07,
                      color=CORAL, stroke_width=3)
        self.play(swap(g, c, run_time=0.65),
                  *(clear_focus(read[0].box) for read in stack), run_time=0.65)
        self.play(FadeIn(error_cell), FadeIn(callout), Create(leader),
                  known_g.animate.set_color(CORAL), run_time=0.74)
        self.at("c sits under a g")
        self.play(clear_focus(track[1][0].box), run_time=1.46)
        self.at("unique b still places")
        self.play(focus(track[1][1].box), focus(row[1].box), run_time=1.06)
        self.play(clear_focus(track[1][1].box), clear_focus(row[1].box), run_time=0.78)
        self.finish()


class S09FailedRun(SpokenScene):
    def construct(self):
        stage(self)
        track = copy_track()
        previous = read_stack()
        previous[1][0].letters[2].become(M("C", 31, WHITE, weight=BOLD)
                                        .move_to(previous[1][0].letters[2]))
        heading = left_label("Failed run", 3.34, 37)
        short = VGroup(*(short_read(2.15, y) for y in (-0.50, -1.29, -2.08, -2.87)))
        self.add(track, previous)
        self.at("look at a failed run")
        self.play(FadeOut(previous, shift=LEFT * 0.38), FadeIn(heading), run_time=1.36)
        self.at("all four repeat")
        self.play(LaggedStart(*(FadeIn(row, shift=UP * 0.25) for row in short), lag_ratio=0.4),
                  run_time=1.41)
        brace_x = short.get_left()[0] - 0.24
        top = short.get_top()[1]
        bottom = short.get_bottom()[1]
        bracket = VGroup(
            Line(point(brace_x + 0.14, top), point(brace_x, top)),
            Line(point(brace_x, top), point(brace_x, bottom)),
            Line(point(brace_x, bottom), point(brace_x + 0.14, bottom)),
        ).set_stroke(MUTED, width=2.4)
        name = T("Repeat-only reads", 35, TEXT, weight=BOLD).next_to(bracket, LEFT, buff=0.28)
        self.at("stop before unique a")
        self.play(FadeIn(name), FadeIn(bracket), run_time=1.44)
        self.at("without unique dna")
        self.play(*(part.animate.shift(LEFT * 2.15) for part in (short, bracket, name)),
                  run_time=2.24)
        junction = point(short.get_x(), 0.31)
        dash_style = dict(color=MUTED, stroke_width=3.5, dash_length=0.10)
        stem = DashedLine(short.get_top() + UP * 0.06, junction, **dash_style)
        repeats = [pair[0].box for pair in track]
        elbows = [point(box.get_x(), junction[1]) for box in repeats]
        self.at("every read still fits")
        self.play(Create(stem), run_time=0.40)
        self.play(*(Create(DashedLine(junction, elbow, **dash_style)) for elbow in elbows),
                  run_time=1.05)
        self.play(*(Create(DashedLine(elbow, box.get_bottom() + DOWN * 0.06, **dash_style))
                    for elbow, box in zip(elbows, repeats)), run_time=0.54)
        self.play(*(focus(box) for box in repeats), run_time=0.90)
        self.at("placement fails")
        self.play(*(clear_focus(box) for box in repeats), run_time=1.42)
        self.finish()


STUDY_CHILD_Y = -1.34
STUDY_PARENT_Y = (1.68, 0.22)


def study_strip(bases, y, *, changed=False):
    """Use the same base positions for both parent strips and the child's read."""
    xs = np.linspace(-2.90, 4.75, len(bases))
    bar = plate(0.97, y, 8.70, 1.04, FRAGMENT)
    marker = plate(xs[-1], y, 0.70, 0.77, UNIQUE_B).set_fill(opacity=0)
    letters = VGroup(*(M(base, 36, WHITE, weight=BOLD).move_to(point(x, y))
                       for x, base in zip(xs, bases))).set_z_index(1)
    strip = VGroup(bar, marker, letters)
    if changed:
        change = plate(xs[2], y, 0.70, 0.77, "#783B41", edge=CORAL)
        strip.add(change)
    strip.marker = marker
    return strip


def child_change(y=STUDY_CHILD_Y):
    strip = study_strip("ACTTAGGCTG", y, changed=True)
    x = strip[2][2].get_x()
    leader = Line(point(x, y - 0.59), point(x, y - 0.94),
                  color=CORAL, stroke_width=3)
    callout = label("Child DNA change", x, y - 1.28, 34, CORAL)
    return VGroup(strip, leader, callout)


class S10Example(SpokenScene):
    def construct(self):
        stage(self)
        heading = left_label("2023 study — 58 families", 3.30, 40)
        child = child_change()
        child.shift(UP * 2.02 + RIGHT * 0.68)
        parents = [study_strip(bases, y) for bases, y in
                   zip(("ACGTAGGCTG", "ACGTAGGCTA"), STUDY_PARENT_Y)]
        parent_rows = [VGroup(strip, label(f"Parent {i}", -4.96, strip.get_y(), 34))
                       for i, strip in enumerate(parents, 1)]
        read = label("Long read", -4.96, STUDY_CHILD_Y, 34)
        left, right = child[1].get_x() - 0.68, parents[0].marker.get_x()
        span = VMobject().set_points_as_corners([
            point(left, -0.74), point(left, -0.60),
            point(right, -0.60), point(right, -0.74),
        ]).set_stroke(GOLD, width=4)
        parent_y = STUDY_PARENT_Y[0]
        guide = VGroup(
            Line(point(5.46, STUDY_CHILD_Y), point(6.13, STUDY_CHILD_Y),
                 color=GOLD, stroke_width=5),
            Line(point(6.13, STUDY_CHILD_Y), point(6.13, parent_y),
                 color=GOLD, stroke_width=5),
            Arrow(point(6.13, parent_y), point(5.46, parent_y), buff=0,
                  color=GOLD, stroke_width=5),
        )
        self.add(child)
        self.at("answers real questions")
        self.play(child.animate.shift(DOWN * 2.02), run_time=4.25, rate_func=linear)
        self.at("2023 study", lead=0.65)
        self.play(FadeIn(heading, shift=UP * 0.16), run_time=1.25)
        self.at("used long read sequencing")
        self.play(FadeIn(read), LaggedStart(
            *(FadeIn(row, shift=UP * 0.18) for row in parent_rows),
            lag_ratio=0.45), run_time=2.32)
        self.at("which parent a dna change")
        self.play(child.animate.shift(LEFT * 0.68),
                  parents[0].marker.animate.set_fill(UNIQUE_B, opacity=1),
                  parents[1].marker.animate.set_fill(UNIQUE_A, opacity=1),
                  run_time=2.60, rate_func=linear)
        self.at("one long read links")
        self.play(Create(span, rate_func=linear),
                  child[0].marker.animate.set_fill(UNIQUE_B, opacity=1), run_time=1.64)
        self.play(LaggedStart(Create(guide[0]), Create(guide[1]), GrowArrow(guide[2]),
                              lag_ratio=0.84), run_time=2.07)
        self.at("parent 1 or parent 2")
        self.play(FadeOut(heading), parents[1].marker.animate.set_fill(opacity=0.4),
                  run_time=1.18)
        self.finish()


class S11Limit(SpokenScene):
    def construct(self):
        stage(self)
        child = child_change()
        child[0].marker.set_fill(UNIQUE_B, opacity=1)
        takeaway = fit_text(
            "Read evidence alone does not say what a DNA change means for a person.",
            size=45, min_size=41, max_w=11.5, max_lines=2,
        ).move_to(point(0, -1.16))
        self.add(child)
        self.at("long reads have")
        child.generate_target()
        child.target.shift(UP * (1.32 - STUDY_CHILD_Y))
        child.target[0].marker.set_fill(opacity=0)
        self.play(MoveToTarget(child), run_time=1.54)
        self.at("read evidence alone")
        self.play(FadeIn(takeaway, shift=UP * 0.20), run_time=2.60)
        self.finish()


class S12End(EndCard):
    LINE = "A long read can place a repeat by matching neighboring unique DNA."
