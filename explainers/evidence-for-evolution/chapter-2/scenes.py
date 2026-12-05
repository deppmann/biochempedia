"""Four Tests of Whale Ancestry.

Chapter-one color map: GREY sedimentary rock, GOLD fossils, RED volcanic ash,
BLUE DNA, GREEN anatomy, TEAL development, TEXT branches. Tree topology,
DNA blocks, and animal outlines are schematic.
"""
from pathlib import Path
from runpy import run_path

from bp_parts import *
from bp_style import EndCard


FIELD = "#28303C"
LESSON_TITLE = "Evidence for Evolution"
CHAPTER_TITLE = "Four Tests of Whale Ancestry"
ROOT = np.array([-2.55, -2.68, 0])
EARLY_FORK = np.array([-2.55, -1.68, 0])
FORK = np.array([-3.75, -0.44, 0])
TIPS = tuple(np.array([x, 1.91, 0]) for x in (-5.18, -2.97, -0.95))
SPECIES = ("whale", "hippo", "fish")
EVIDENCE = (("Fossils", GOLD), ("DNA", BLUE), ("Anatomy", GREEN), ("Development", TEAL))
QUESTION = "Where should matching\nmarkers appear today?"
OPTIONS = ("whale + hippo", "whale + fish", "all three")
CHOICES_AT = (3.62, -0.03, 0)
QUESTION_STYLE = dict(left=1.67, y=-2.51, max_w=4.55, size=34, chip_size=30, color=BLUE)


def field(width, height, at):
    return RoundedRectangle(width=width, height=height, corner_radius=0.22,
                            stroke_width=0, fill_color=FIELD, fill_opacity=1).move_to(at).set_z_index(-2)


def text_at(content, at, color=TEXT, size=30, weight=NORMAL):
    return T(content, size=size, color=color, weight=weight).move_to(at)


def path(points, color=TEXT, width=15):
    line = VMobject(stroke_color=color, stroke_width=width)
    line.set_points_as_corners(points)
    return line


def tree_world(dx=0, labels=True):
    """Fish splits off first. Whale and hippo share the younger fork."""
    shift = RIGHT * dx
    plate = field(6.05, 6.05, [-3.13 + dx, 0.05, 0])
    paths = VGroup(
        path([ROOT, EARLY_FORK]),
        path([EARLY_FORK, [-3.75, -1.05, 0], FORK]),
        path([EARLY_FORK, [-0.95, -0.83, 0], TIPS[2]]),
        path([FORK, [-5.18, 0.35, 0], TIPS[0]]),
        path([FORK, [-2.97, 0.33, 0], TIPS[1]]),
    ).shift(shift)
    nodes = VGroup(*[Dot(p + shift, radius=0.105, color=TEXT) for p in (EARLY_FORK, FORK)])
    tips = VGroup(*[Dot(p + shift, radius=0.105, color=TEXT) for p in TIPS])
    names = VGroup(*[place_label(T(name, 30), tip, dirs=(UP,), buff=0.23)
                     for name, tip in zip(SPECIES, tips)])
    picture = VGroup(plate, paths, nodes, tips, names) if labels else VGroup(plate, paths, nodes, tips)
    picture.plate, picture.paths, picture.nodes, picture.tips, picture.names = plate, paths, nodes, tips, names
    return picture


def finished_tree():
    return VGroup(tree_world(), scope_tag(size=28))


def chapter_one_cliff():
    """Reuse chapter one's rock beds and fossil silhouettes."""
    chapter_one = run_path(str(Path(__file__).resolve().parents[1] / "scenes.py"))
    if "cliff" not in chapter_one:
        return chapter_one["cliff_stack"](x=-3.55, width=5.15)
    rocks, fossils = chapter_one["cliff"]()
    rocks.stretch_to_fit_width(5.15).move_to([-3.55, 0.20, 0])
    fossils[0].move_to([-4.46, rocks[1].get_y(), 0])
    fossils[1].move_to([-2.63, rocks[2].get_y(), 0])
    return VGroup(rocks, fossils)


def fossil_timeline():
    x = 0.76
    axis = Arrow([x, -2.45, 0], [x, 2.48, 0], buff=0, color=GREY,
                 stroke_width=6, tip_length=0.21)
    ticks = VGroup(*[Line([x - 0.19, y, 0], [x + 0.19, y, 0], color=GREY, stroke_width=3)
                     for y in (-2.02, -1.25, -0.48, 0.29, 1.06, 1.83)])
    fossils = VGroup(*[Dot([x, y, 0], radius=0.10, color=GOLD) for y in (-1.25, 1.06)])
    return VGroup(axis, ticks, fossils)


def opening_lanes(include_fossils=False):
    items = EVIDENCE if include_fossils else EVIDENCE[1:]
    rows = (1.85, 0.68, -0.49, -1.66) if include_fossils else (0.68, -0.49, -1.66)
    return VGroup(*[Line([1.65, y, 0], [6.15, y, 0], color=color, stroke_width=8)
                    for (_, color), y in zip(items, rows)])


def marked_position(at, filled=True, width=0.37, height=0.42):
    return RoundedRectangle(width=width, height=height, corner_radius=0.07,
                            stroke_color=BLUE, stroke_width=3, fill_color=BLUE,
                            fill_opacity=1 if filled else 0).move_to(at)


def tip_slots():
    return VGroup(*[marked_position(p, filled=False) for p in TIPS])


def question_world():
    return VGroup(finished_tree(), marked_position(FORK), tip_slots(),
                  text_at("?", [-3.13, 3.48, 0], BLUE, 48, BOLD))


def prediction_card():
    card = question_card(QUESTION, OPTIONS, chips_at=CHOICES_AT, **QUESTION_STYLE)
    card.backing = field(5.16, 4.76, [3.85, -0.67, 0])
    card.add_to_back(card.backing)
    return card


def dna_row(species, y):
    """Arbitrary block patterns align by position, with one shared insertion."""
    patterns = {"whale": (1, 0, 1, 2, 0, 1, 0),
                "hippo": (1, 0, 1, 2, 0, 0, 0),
                "fish": (0, 1, 1, None, 1, 0, 1)}
    blocks = VGroup()
    for i, value in enumerate(patterns[species]):
        cell = marked_position([2.02 + 0.64 * i, y, 0], width=0.49, height=0.45)
        if value != 2:
            cell.set_fill(BLUE, 0 if value is None else (0.23 if value == 0 else 0.58))
        if value is None:
            cell.set_stroke(BLUE, width=2, opacity=0.6)
        blocks.add(cell)
    label = place_label(T(species, 28, BLUE), blocks, dirs=(UP,), buff=0.17)
    label.align_to(blocks, LEFT)
    return VGroup(blocks, label)


class S00Hook(TitleCard, SpokenScene):
    """Open on the chapter title and the fossil picture during the spoken hook."""
    LESSON = LESSON_TITLE
    TITLE = CHAPTER_TITLE

    def construct(self):
        cliff = chapter_one_cliff()
        title = T(self.TITLE.replace(" Whale", "\nWhale", 1), 44,
                  font=TITLE_FONT).move_to([3.0, 0.62, 0])
        lesson = text_at(self.LESSON, [3.0, -0.57, 0], GOLD, 28)
        self.add(cliff[0], title, lesson)
        self.at("first film placed")
        self.play(FadeIn(cliff[1][0]), run_time=0.58)
        self.play(FadeIn(cliff[1][1]), FadeOut(title), FadeOut(lesson), run_time=0.52)
        self.at("whales in time")
        self.add(cliff)
        timeline = fossil_timeline()
        tree = tree_world(labels=False)
        self.play(ReplacementTransform(cliff, timeline), run_time=1.36)
        self.play(FadeIn(tree), run_time=0.75)
        self.at("If that history")
        lines = opening_lanes()
        self.play(LaggedStart(*[Create(line) for line in lines], lag_ratio=0.21), run_time=1.25)
        self.at("what should we find")
        questions = VGroup(*[text_at("?", line.get_start() + UP * 0.35, color, 36, BOLD)
                             for line, (_, color) in zip(lines, EVIDENCE[1:])])
        self.play(FadeIn(questions), run_time=0.34)
        self.play(LaggedStart(*[q.animate.set_x(5.92) for q in questions], lag_ratio=0.19),
                  run_time=2.13)
        self.finish()


class S01Title(TitleCard):
    TITLE = CHAPTER_TITLE
    LESSON = LESSON_TITLE

    def construct(self):
        tree = tree_world(labels=False)
        tree.paths.set_stroke(opacity=0.16)
        tree.nodes.set_opacity(0.17)
        tree.tips.set_opacity(0.17)
        self.add(tree)
        title = fit(T(self.TITLE, 56, font=TITLE_FONT), max_w=11.65).move_to([0, 0.45, 0])
        lesson = text_at(self.LESSON, [0, -0.55, 0], GOLD, 28)
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.35)
        self.wait(0.63)
        self.play(FadeOut(title), FadeOut(lesson), run_time=0.28)
        self.play(LaggedStart(*[GrowFromEdge(line, LEFT) for line in opening_lanes(True)],
                              lag_ratio=0.16), run_time=0.65)
        self.finish()


class S02Tree(SpokenScene):
    def construct(self):
        tree = tree_world()
        ladder = VGroup(
            Line([3.25, -1.38, 0], [3.25, 1.88, 0], color=GREY, stroke_width=5),
            Line([4.43, -1.38, 0], [4.43, 1.88, 0], color=GREY, stroke_width=5),
            *[Line([3.25, y, 0], [4.43, y, 0], color=GREY, stroke_width=4)
              for y in np.linspace(-1.19, 1.69, 5)],
        ).set_opacity(0.46)
        self.add(tree.plate)
        self.at("Keep one branching")
        self.play(Create(tree.paths[0]), run_time=0.8)
        self.play(FadeIn(tree.nodes[0]), Create(tree.paths[1]), run_time=1.65)
        self.at("A common ancestor")
        self.play(GrowFromCenter(tree.nodes[1]), run_time=0.55)
        ring = Circle(radius=0.65, color=TEXT, stroke_width=4, fill_color=TEXT,
                      fill_opacity=0.27).move_to(FORK)
        ancestor = text_at("Common ancestor", [3.45, 0.62, 0], TEXT, 34, BOLD)
        population = text_at("Ancestral population", [3.45, -0.12, 0], TEXT)
        self.play(Create(ring), FadeIn(ancestor), run_time=0.84)
        self.at("an ancestral population")
        self.play(FadeIn(population), run_time=0.58)
        self.at("from which later")
        self.play(Create(tree.paths[2]), run_time=1.65)
        self.play(FadeOut(ancestor), FadeOut(population), run_time=0.34)
        self.play(FadeIn(ladder), run_time=0.38)
        self.at("Branches split")
        self.play(Create(tree.paths[3]), Create(tree.paths[4]), run_time=1.28)
        self.at("not form a ladder")
        self.play(FadeOut(ladder), FadeOut(ring), run_time=0.65)
        self.at("Living species sit", lead=0.85)
        present = RoundedRectangle(width=5.25, height=0.54, corner_radius=0.13,
                                   fill_color=TEXT, fill_opacity=0.31, stroke_width=0)
        present.move_to([-3.06, TIPS[0][1], 0]).set_z_index(-1)
        self.play(GrowFromEdge(present, LEFT),
                  LaggedStart(*[GrowFromCenter(dot) for dot in tree.tips], lag_ratio=0.20),
                  run_time=0.83)
        self.play(FadeIn(tree.names), FadeIn(scope_tag(size=28)), run_time=0.47)
        self.finish()


class S03Dna(SpokenScene):
    def construct(self):
        tree = tree_world()
        tag = scope_tag("schematic DNA blocks", size=28, color=BLUE)
        packet = VGroup(*[marked_position([0, 0, 0], width=0.13, height=0.24)
                          for _ in range(4)]).arrange(RIGHT, buff=0.055).move_to(ROOT)
        self.add(tree, tag)
        self.at("DNA passes from")
        template = dna_row("hippo", 1.05)[0]
        template[3].set_fill(opacity=0)
        template_name = place_label(T("Parent DNA", 29, BLUE), template, dirs=(UP,), buff=0.21)
        inherited = template.copy().shift(DOWN * 1.81)
        copy_name = place_label(T("Copied DNA", 29, BLUE), inherited, dirs=(DOWN,), buff=0.21)
        self.play(FadeIn(packet), GrowFromEdge(template, LEFT), run_time=0.57)
        self.play(FadeIn(template_name), MoveAlongPath(packet, tree.paths[0]), run_time=0.77)
        self.play(TransformFromCopy(template, inherited), MoveAlongPath(packet, tree.paths[1]),
                  run_time=1.43)
        self.play(FadeIn(copy_name), run_time=0.49)
        self.at("Small copied changes")
        marker = marked_position(FORK)
        self.play(FadeOut(packet), GrowFromCenter(marker), inherited[3].animate.set_fill(opacity=1),
                  run_time=0.76)
        self.at("can travel down")
        copies = VGroup(marker.copy(), marker.copy())
        self.add(copies)
        self.play(*[MoveAlongPath(copy, branch) for copy, branch in zip(copies, tree.paths[3:])],
                  run_time=1.86, rate_func=linear)
        self.play(FadeOut(VGroup(template, inherited, template_name, copy_name)), run_time=0.54)
        self.at("Nearby branches have")
        whale = dna_row("whale", 1.69)
        hippo = dna_row("hippo", 0.31)
        fish = dna_row("fish", -1.07)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in whale[0]], lag_ratio=0.17),
                  run_time=0.84)
        self.play(FadeIn(whale[1]), run_time=0.22)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in hippo[0]], lag_ratio=0.17), run_time=0.84)
        self.play(FadeIn(hippo[1]), run_time=0.22)
        self.at("collect different changes")
        self.play(LaggedStart(*[GrowFromCenter(b) for b in fish[0]], lag_ratio=0.17), run_time=1.08)
        self.play(FadeIn(fish[1]), run_time=0.38)
        self.at("Matching DNA stretches")
        # Connect the two copies in the same column, staying between the rows.
        link = DashedLine([3.94, 1.41, 0], [3.94, 0.59, 0], color=BLUE,
                          stroke_width=4, dash_length=0.10)
        same_region = RoundedRectangle(width=4.87, height=3.98, corner_radius=0.19,
                                       fill_color=BLUE, fill_opacity=0.17, stroke_width=0)
        same_region.move_to([3.94, 0.44, 0]).set_z_index(-1)
        self.play(GrowFromEdge(same_region, UP), Create(link), run_time=1.43)
        self.at("usually more similar")
        matches = (0, 1, 2, 3, 4, 6)
        self.play(*[row[0][i].animate.set_fill(BLUE, 0.98)
                    for row in (whale, hippo) for i in matches], run_time=0.86)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        tree, marker, slots, query = question_world()
        card = prediction_card()
        self.add(tree)
        self.at("Suppose an insertion")
        self.play(GrowFromCenter(marker), run_time=0.76)
        self.at("spread through the ancestral")
        fork = Circle(radius=0.92, color=BLUE, stroke_width=4, fill_color=BLUE,
                      fill_opacity=0.34).move_to(FORK).set_z_index(-1)
        self.play(GrowFromCenter(fork), run_time=1.5)
        self.at("before they split")
        ancestral_branch = tree[0].paths[1].copy().set_stroke(BLUE, width=26)
        self.play(Create(ancestral_branch), fork.animate.set_fill(opacity=0.76), run_time=1.16)
        self.at("was never lost")
        self.play(FadeOut(fork), FadeOut(ancestral_branch),
                  LaggedStart(*[Create(s) for s in slots], lag_ratio=0.24), run_time=1.27)
        self.at("Where should matching")
        self.play(FadeIn(query), FadeIn(card.question), run_time=0.78)
        self.at("Choose whale and hippo")
        self.play(FadeIn(card.chips[0]), run_time=0.62)
        self.at("whale and fish")
        self.play(FadeIn(card.chips[1]), run_time=0.54)
        self.at("all three")
        self.play(FadeIn(card.chips[2]), GrowFromEdge(card.backing, RIGHT), run_time=1.58,
                  rate_func=linear)
        self.finish()


class S05Pause(PredictPause):
    def backdrop(self):
        return question_world()

    def construct(self):
        self.add(self.backdrop(), prediction_card())
        self.wait(self.narration_s)


class S06Reveal(SpokenScene):
    def construct(self):
        tree, marker, slots, query = question_world()
        card = prediction_card()
        self.add(tree, marker, slots, query, card)
        self.at("The matching markers")
        self.play(FadeOut(card), FadeOut(query), run_time=0.38)
        answers = VGroup(marker.copy(), marker.copy())
        self.add(answers)
        self.play(*[MoveAlongPath(mark, branch) for mark, branch in zip(answers, tree[0].paths[3:])],
                  run_time=1.52, rate_func=linear)
        self.play(FadeIn(fossil_timeline()), run_time=0.55)
        self.at("Researchers found shared")
        whale, hippo = dna_row("whale", 1.54), dna_row("hippo", 0.25)
        alignment = field(4.85, 2.65, [3.95, 1.08, 0])
        self.play(GrowFromEdge(alignment, LEFT), GrowFromEdge(whale[0], LEFT), run_time=0.85)
        self.play(FadeIn(whale[1]), GrowFromEdge(hippo[0], LEFT), run_time=0.85)
        self.play(FadeIn(hippo[1]), run_time=0.32)
        self.at("the same spots")
        shared_site = RoundedRectangle(width=0.84, height=2.10, corner_radius=0.13,
                                       stroke_width=0, fill_color=BLUE, fill_opacity=0.42)
        shared_site.move_to([3.94, 0.90, 0]).set_z_index(-1)
        link = DashedLine([3.94, 1.25, 0], [3.94, 0.53, 0], color=BLUE,
                          stroke_width=4, dash_length=0.10)
        self.play(GrowFromEdge(shared_site, UP), Create(link), run_time=1.43, rate_func=linear)
        self.at("That pattern groups")
        fits = text_at("Fits shared ancestry", [3.91, -0.94, 0], BLUE, 34, BOLD)
        self.play(FadeIn(fits), run_time=0.68)
        self.at("hoofed mammals", lead=0.57)
        self.play(LaggedStart(*[Create(line.shift(DOWN * 0.84)) for line in opening_lanes()[1:]],
                              lag_ratio=0.27), run_time=1.18)
        self.finish()


class S07Relatives(SpokenScene):
    def construct(self):
        tree = tree_world()
        markers = VGroup(*[marked_position(p) for p in (FORK, *TIPS[:2])], marked_position(TIPS[2], False))
        self.add(tree, markers, scope_tag(size=28))
        wrong = Arrow([-3.23, 1.14, 0], [-4.92, 1.14, 0], buff=0, stroke_width=15,
                      tip_length=0.36, color=GREY)
        stop = Cross(wrong, stroke_color=TEXT, stroke_width=6, scale_factor=0.4)
        stop.stretch_to_fit_width(0.87).stretch_to_fit_height(0.87).move_to(wrong)
        self.at("That grouping does")
        self.play(GrowArrow(wrong), run_time=0.94)
        self.at("hippos became whales")
        self.play(Create(stop), run_time=0.66)
        self.at("Both living groups")
        tips = VGroup(*[RoundedRectangle(width=0.93, height=2.69, corner_radius=0.23,
                                          stroke_width=0, fill_color=TEXT, fill_opacity=0.28)
                        .move_to(p + DOWN * 1.18).set_z_index(-1) for p in TIPS[:2]])
        self.play(FadeOut(wrong), FadeOut(stop), FadeOut(markers),
                  LaggedStart(*[GrowFromEdge(spot, DOWN) for spot in tips], lag_ratio=0.23),
                  run_time=1.55)
        self.add(tips)
        self.at("share an earlier population")
        origin = Circle(radius=0.69, color=TEXT, stroke_width=4, fill_color=TEXT,
                        fill_opacity=0.37).move_to(FORK).set_z_index(-0.5)
        shared = text_at("Shared ancestral population", [3.3, 0.45, 0], TEXT, 31)
        self.play(Create(origin), FadeIn(shared), run_time=1.08)
        self.at("each branch continued")
        walkers = VGroup(*[Dot(FORK, radius=0.29, color=TEXT) for _ in range(2)])
        traces = [branch.copy().set_stroke(TEXT, width=28) for branch in tree.paths[3:]]
        self.add(walkers)
        self.play(*[MoveAlongPath(dot, branch) for dot, branch in zip(walkers, tree.paths[3:])],
                  *[Create(trace) for trace in traces], run_time=2.64, rate_func=linear)
        self.at("Relatives are not")
        separate = text_at("Separate living branches", [3.3, 0.45, 0], TEXT, 31)
        self.play(swap(shared, separate, run_time=1.0), run_time=1.0)
        self.finish()


# Schematic appendages. The upper bone, paired forearm bones and five digit
# rays keep their order in all three pictures.
LIMBS = {
    "common": ((-1.30, 1.75), (-1.10, 0.64), (-0.66, -0.35),
               ((-1.18, -1.35), (-0.71, -1.56), (-0.24, -1.60), (0.16, -1.43), (0.46, -1.12)),
               ((-1.62, 2.02), (-0.87, 2.10), (-0.56, 0.86), (0.67, -0.88),
                (0.74, -1.42), (0.11, -1.93), (-0.84, -1.99), (-1.54, -1.58), (-1.56, -0.09))),
    "whale flipper": ((-2.27, 1.39), (-1.22, 0.79), (-0.23, 0.15),
                      ((0.67, 0.38), (1.24, -0.07), (1.63, -0.54), (1.81, -0.97), (1.54, -1.28)),
                      ((-2.57, 1.75), (-2.06, 1.91), (-0.60, 1.11), (0.93, 0.51),
                       (2.14, -0.70), (2.30, -1.57), (1.26, -1.79), (-0.95, -0.60), (-1.92, 0.29))),
    "human arm": ((-1.39, 1.89), (-0.87, 0.65), (0.39, 0.24),
                  ((0.75, 0.86), (1.50, 0.63), (1.85, 0.32), (1.78, 0.07), (1.53, -0.18)),
                  ((-1.78, 1.96), (-0.99, 2.12), (-0.39, 0.90), (0.68, 0.84),
                   (1.93, 0.83), (2.20, 0.19), (1.70, -0.45), (-0.91, 0.05), (-1.36, 0.50))),
    "bat wing": ((-2.08, -0.37), (-1.34, 0.81), (-0.42, 1.31),
                 ((-0.30, 1.97), (1.80, 1.18), (2.36, 0.14), (1.54, -1.18), (0.15, -1.64)),
                 ((-2.40, -0.55), (-1.66, 0.93), (-0.41, 2.10), (0.08, 1.90),
                  (2.03, 1.43), (2.60, 0.16), (1.68, -1.46), (0.12, -1.91), (-0.84, -1.08))),
}


def bone(a, b, width, opacity):
    a, b = np.array([*a, 0]), np.array([*b, 0])
    vec = b - a
    return RoundedRectangle(width=np.linalg.norm(vec) * 0.94, height=width,
                            corner_radius=width * 0.32, stroke_color=GREEN, stroke_width=2,
                            fill_color=GREEN, fill_opacity=opacity).rotate(angle_of_vector(vec)).move_to((a + b) / 2)


def limb(kind):
    shoulder, elbow, wrist, digits, boundary = LIMBS[kind]
    outline = Polygon(*[(*p, 0) for p in boundary], stroke_color=GREEN, stroke_width=4,
                      fill_color=GREEN, fill_opacity=0.17)
    upper = bone(shoulder, elbow, 0.29, 0.9)
    fore = VGroup(*[bone((elbow[0], elbow[1] + dy), (wrist[0], wrist[1] + dy),
                         0.115, 0.69) for dy in (-0.10, 0.10)])
    rays = VGroup(*[bone((wrist[0], wrist[1] + (i - 2) * 0.07), p, 0.105, 0.58)
                    for i, p in enumerate(digits)])
    return VGroup(outline, upper, fore, rays).shift(RIGHT * 3.71 + UP * 0.09)


class S08Anatomy(SpokenScene):
    def construct(self):
        tree = tree_world()
        tag = scope_tag(size=28)
        self.add(tree, tag)
        self.at("Anatomy tests the tree")
        self.play(tree.animate.shift(LEFT * 0.34), run_time=0.9)
        appendage = limb("common")
        self.play(Create(appendage[0]), run_time=1.22)
        self.at("Homologous structures")
        self.play(LaggedStart(*[FadeIn(part) for part in appendage[1:]], lag_ratio=0.49), run_time=1.45)
        heading = text_at("Homologous structures", [3.63, 2.93, 0], GREEN, 33, BOLD)
        self.play(FadeIn(heading), run_time=0.55)
        self.at("in a common ancestor")
        name = text_at("Shared limb plan", [3.62, -2.34, 0], GREEN, 30)
        bone_labels = VGroup(*[
            text_at(label, at, GREEN, 28)
            for label, at in (("Upper arm", [4.10, 1.47, 0]), ("Forearm", [4.68, 0.27, 0]),
                              ("Digits", [5.15, -1.20, 0]))
        ])
        self.play(FadeIn(name), FadeIn(bone_labels), run_time=0.77)
        for kind, cue, lead, duration in (
            ("whale flipper", "whale flipper", 0.44, 0.86),
            ("human arm", "human arm", 0.33, 0.84),
            ("bat wing", "bat wing", 0.30, 0.92),
        ):
            self.at(cue, lead=lead)
            new_name = text_at(kind.capitalize(), [3.62, -2.34, 0], GREEN, 32)
            if kind == "whale flipper":
                self.play(FadeOut(bone_labels), run_time=0.18)
            self.play(Transform(appendage, limb(kind)), swap(name, new_name, run_time=duration),
                      run_time=duration)
            name = new_name
        self.at("arranged differently")
        flipper_name = text_at("Whale flipper", [3.62, -2.34, 0], GREEN, 32)
        self.play(Transform(appendage, limb("whale flipper")), swap(name, flipper_name, run_time=1.12),
                  run_time=1.12)
        self.finish()


def outline(start, segments, color, opacity=0.29, width=5):
    """Closed cubic outline for a schematic animal silhouette."""
    shape = VMobject(stroke_color=color, stroke_width=width, fill_color=color, fill_opacity=opacity)
    shape.start_new_path([*start, 0])
    for a, b, end in segments:
        shape.add_cubic_bezier_curve_to([*a, 0], [*b, 0], [*end, 0])
    shape.close_path()
    return shape


def living_whale():
    body = outline((-3.91, 0.46), (
        ((-2.5, 0.67), (-0.71, 2.36), (2.42, 1.99)),
        ((5.10, 1.88), (5.88, 1.08), (5.59, 0.08)),
        ((5.42, -0.63), (3.71, -1.52), (1.69, -1.52)),
        ((-0.63, -1.53), (-2.27, -0.61), (-3.99, -0.02)),
        ((-4.94, -0.03), (-5.12, -0.96), (-5.98, -1.01)),
        ((-5.67, -0.32), (-5.56, 0.24), (-5.15, 0.54)),
        ((-5.60, 0.69), (-5.85, 1.53), (-5.83, 2.19)),
        ((-5.15, 1.83), (-4.78, 0.72), (-3.91, 0.46)),
    ), GREY, 0.36)
    flipper = outline((1.77, -0.83), (
        ((1.37, -1.59), (0.31, -2.27), (-0.74, -2.43)),
        ((-0.91, -2.02), (-0.28, -1.36), (0.18, -0.88)),
        ((0.66, -0.71), (1.13, -0.67), (1.77, -0.83)),
    ), GREY, 0.46, 4)
    eye = Dot([4.38, 0.69, 0], radius=0.085, color=TEXT)
    return VGroup(flipper, body, eye)


def hip_bones():
    return VGroup(*[RoundedRectangle(width=0.54, height=0.19, corner_radius=0.075,
                                      stroke_color=GREEN, stroke_width=3, fill_color=GREEN,
                                      fill_opacity=0.82).rotate(angle).move_to([x, y, 0])
                    for x, y, angle in ((-1.95, -0.23, 0.28), (-1.38, -0.38, -0.21))])


def mating_muscle():
    return outline((-1.99, -0.23), (
        ((-1.80, -0.21), (-1.47, -0.28), (-1.33, -0.40)),
        ((-1.55, -0.49), (-1.08, -0.61), (-0.49, -0.73)),
        ((-1.10, -0.81), (-1.76, -0.72), (-1.99, -0.23)),
    ), GREEN, 0.54, 3)


class S09Vestigial(SpokenScene):
    def construct(self):
        tree = tree_world(-0.34)
        flipper, whale = limb("whale flipper"), living_whale()
        self.add(tree, flipper)
        self.at("Living whales also")
        self.play(FadeOut(tree), FadeOut(flipper[1:]), ReplacementTransform(flipper[0], whale[0]),
                  FadeIn(whale[1:]), run_time=1.08)
        self.add(whale)
        self.at("small hip bones", lead=0.38)
        hips = hip_bones()
        self.play(LaggedStart(*[GrowFromCenter(hip) for hip in hips], lag_ratio=0.25), run_time=0.78)
        self.at("support no legs")
        highlight = Ellipse(width=2.7, height=1.54, color=GREEN, stroke_width=3,
                            fill_color=GREEN, fill_opacity=0.33).move_to(hips)
        no_legs = text_at("No legs attached", [-2.83, -2.97, 0], GREEN, 32)
        self.play(GrowFromCenter(highlight), run_time=1.02)
        self.bring_to_front(hips)
        self.play(FadeIn(no_legs), run_time=0.52)
        self.at("They are vestigial")
        vestigial = text_at("Vestigial", [-1.65, 2.95, 0], GREEN, 38, BOLD)
        self.play(FadeIn(vestigial), run_time=0.55)
        self.at("reduced parts that")
        inset_at = np.array([4.18, -2.58, 0])
        detail = RoundedRectangle(width=3.64, height=1.84, corner_radius=0.2,
                                  stroke_color=GREEN, stroke_width=3, fill_color=FIELD,
                                  fill_opacity=1).move_to(inset_at)
        magnification = 1.83
        enlarged = hip_bones().scale(magnification).move_to(inset_at + LEFT * 0.65)
        # Route the leader beneath the flipper to keep its outline readable.
        leader = DashedVMobject(path([hips.get_bottom() + DOWN * 0.11,
                                      [-1.12, inset_at[1], 0],
                                      detail.get_left() + LEFT * 0.10], GREEN, 3),
                               num_dashes=23, dashed_ratio=0.55)
        self.play(FadeOut(highlight), GrowFromCenter(detail), run_time=0.83)
        self.play(TransformFromCopy(hips, enlarged), Create(leader), run_time=1.10)
        self.at("the job they did")
        lost = text_at("Leg support lost", [-2.83, -2.97, 0], GREEN, 32)
        self.play(swap(no_legs, lost, run_time=0.98), run_time=0.98)
        self.at("Vestigial does not")
        muscle = mating_muscle()
        magnified = muscle.copy().scale(magnification, about_point=hips.get_center())
        magnified.shift(enlarged.get_center() - hips.get_center())
        self.play(FadeOut(vestigial), FadeOut(lost), Create(muscle), Create(magnified), run_time=1.52)
        self.bring_to_front(hips, enlarged)
        self.at("In males these")
        anchor = text_at("Muscle anchor", [-2.83, -2.97, 0], GREEN, 32)
        self.play(FadeIn(anchor), run_time=0.83)
        self.at("muscles used in mating")
        self.play(magnified.animate.set_fill(opacity=0.95), run_time=0.62)
        self.play(FadeOut(VGroup(magnified, enlarged, detail, leader)),
                  muscle.animate.set_fill(opacity=0.95), run_time=0.78)
        self.finish()


def dolphin_embryo():
    form = outline((-2.71, 0.49), (
        ((-2.82, 1.71), (-1.16, 2.42), (0.79, 2.21)),
        ((2.65, 2.07), (3.45, 0.98), (3.08, -0.17)),
        ((2.78, -1.06), (1.77, -1.32), (0.99, -0.89)),
        ((0.58, -0.70), (0.23, -0.24), (0.48, 0.17)),
        ((0.64, 0.48), (1.20, 0.64), (1.50, 0.36)),
        ((1.64, 1.19), (0.54, 1.72), (-0.68, 1.41)),
        ((-1.53, 1.20), (-1.60, 0.15), (-0.91, -0.50)),
        ((-0.38, -0.97), (0.66, -1.46), (0.11, -1.91)),
        ((-1.04, -1.87), (-2.55, -0.95), (-2.71, 0.49)),
    ), TEAL, 0.37)
    eye = Dot([2.38, 0.2, 0], radius=0.075, color=TEXT)
    return VGroup(form, eye)


def limb_buds():
    return VGroup(*[Ellipse(width=w, height=h, stroke_color=TEAL, stroke_width=4,
                            fill_color=TEAL, fill_opacity=0.8).rotate(angle).move_to([x, y, 0])
                    for w, h, x, y, angle in ((0.64, 0.29, -1.48, -1.23, 0.82),
                                              (0.53, 0.24, -1.12, -1.47, 0.88))])


class S10Development(SpokenScene):
    def construct(self):
        whale = living_whale()
        anatomy = VGroup(hip_bones(), mating_muscle().set_fill(opacity=0.95),
                          text_at("Muscle anchor", [-2.83, -2.97, 0], GREEN, 32))
        self.add(whale, anatomy)
        embryo, buds = dolphin_embryo(), limb_buds()
        self.at("Development supplies a")
        self.play(FadeOut(anatomy), ReplacementTransform(whale, embryo), run_time=1.45)
        tag = scope_tag("schematic embryo", size=28, color=TEAL)
        name = text_at("Spotted dolphin embryo", [0, 2.86, 0], TEAL, 36, BOLD)
        self.at("A spotted dolphin", lead=0.5)
        self.play(FadeIn(name), FadeIn(tag), run_time=0.63)
        self.at("begins hindlimb buds", lead=0.35)
        self.play(LaggedStart(*[GrowFromCenter(bud) for bud in buds], lag_ratio=0.16), run_time=1.57)
        self.at("The signals that keep")
        growing = text_at("Growth signals", [0, -2.75, 0], TEAL, 32)
        self.play(FadeIn(growing), *[b.animate.scale(1.22, about_point=b.get_top()) for b in buds],
                  run_time=1.32)
        self.at("switch off early")
        off = text_at("Signals stop or never appear", [0, -2.75, 0], TEAL, 32)
        self.play(swap(growing, off, run_time=1.03), run_time=1.03)
        self.at("The buds stop")
        earlier = VGroup(dolphin_embryo(), buds.copy()).scale(0.79).move_to([-3.61, -0.04, 0])
        earlier.set_opacity(0.34)
        left, right = text_at("Earlier stage", [-3.61, 2.25, 0], TEAL), text_at("Later stage", [3.61, 2.25, 0], TEAL)
        self.play(FadeOut(off), FadeOut(name),
                  *[b.animate.scale(0.06, about_point=b.get_top()).set_opacity(0) for b in buds],
                  run_time=1.43)
        self.play(embryo.animate.scale(0.79).move_to([3.61, -0.04, 0]),
                  FadeIn(earlier), run_time=1.03)
        self.at("The embryo is")
        direction = Arrow([-0.82, -0.04, 0], [0.82, -0.04, 0], buff=0, color=TEAL,
                          stroke_width=5, tip_length=0.24)
        self.play(GrowArrow(direction), FadeIn(left), FadeIn(right), run_time=1.2)
        development = caption("Development", color=TEAL, size=32, y=-2.74)
        development.set_x(0)
        self.play(FadeIn(development), run_time=0.68)
        self.finish()


LANE_LAYOUT = ((-6.36, 1.55), (3.46, 1.55), (-6.36, -1.45), (3.46, -1.45))
LIMITS = ("Not direct\nparents", "Compare\nmatching regions", "Function may\nremain")


def evidence_lane(i, result=True, limits=False):
    title, color = EVIDENCE[i]
    x, y = LANE_LAYOUT[i]
    rail = RoundedRectangle(width=2.37, height=0.34, corner_radius=0.11,
                            stroke_color=color, stroke_width=2.5, fill_color=color,
                            fill_opacity=0.55).move_to([x + 1.185, y, 0])
    label = fit(T(title, size=34, color=color, weight=BOLD), max_w=2.85)
    label.move_to([x + 1.49, y + 0.48, 0])
    mark_at = np.array([x + 2.72, y, 0])
    if result:
        marker = path([mark_at + [-0.16, 0, 0], mark_at + [-0.045, -0.12, 0],
                       mark_at + [0.17, 0.15, 0]], color, 5.4)
    else:
        marker = text_at("?", mark_at, color, 35, BOLD)
    backing = RoundedRectangle(width=3.20, height=1.44, corner_radius=0.19,
                               stroke_width=0, fill_color=color, fill_opacity=0.24)
    backing.move_to([x + 1.49, y + 0.16, 0]).set_z_index(-1)
    lane = VGroup(backing, rail, label, marker)
    lane.backing, lane.rail, lane.label, lane.marker = backing, rail, label, marker
    if i < len(LIMITS):
        note_at = [x + 1.49, y - 1.12, 0]
        note_plate = field(3.20, 0.87, note_at).set_z_index(-1)
        note_label = fit(T(LIMITS[i], size=28, color=color), max_w=2.95).move_to(note_at)
        lane.limit = VGroup(note_plate, note_label)
        if limits:
            lane.add(lane.limit)
    return lane


def evidence_world(result=True, limits=False):
    tree = tree_world(3.13)
    lanes = VGroup(*[evidence_lane(i, result, limits) for i in range(4)])
    return tree, lanes


def lane_trace(i, color=None):
    x, y = LANE_LAYOUT[i]
    return Line([x + 0.13, y, 0], [x + 2.24, y, 0],
                color=color or EVIDENCE[i][1], stroke_width=5)


class S11Converge(SpokenScene):
    def construct(self):
        tree, lanes = evidence_world()
        self.at("Now bring the lanes")
        self.play(FadeIn(tree.plate), Create(tree.paths), run_time=1.83)
        self.play(FadeIn(tree.nodes), FadeIn(tree.tips), FadeIn(tree.names),
                  FadeIn(scope_tag(size=28)), run_time=0.63)
        for i, cue, duration in (
            (0, "Gold fossils show", 1.46),
            (1, "Blue DNA places", 1.84),
            (2, "Green anatomy and", 0.71),
            (3, "teal development preserve", 1.47),
        ):
            self.at(cue, lead=0.3)
            current = lanes[i]
            self.play(GrowFromEdge(current.rail, LEFT), FadeIn(current.backing),
                      run_time=duration * 0.60)
            self.play(FadeIn(current.label), Create(current.marker),
                      run_time=duration * 0.40)
        self.at("inherited patterns")
        lines = VGroup(lane_trace(2, TEXT), lane_trace(3, TEXT))
        self.play(LaggedStart(*[Create(line) for line in lines], lag_ratio=0.2), run_time=1.0)
        self.at("Different methods fit")
        self.play(FadeOut(lines), run_time=0.46)
        origin = Circle(radius=0.69, color=TEXT, stroke_width=4, fill_color=TEXT,
                        fill_opacity=0.33).move_to(FORK + RIGHT * 3.13)
        self.play(GrowFromCenter(origin), run_time=0.93)
        self.play(FadeOut(origin), run_time=0.62)
        self.finish()


class S12Limits(SpokenScene):
    def construct(self):
        tree, lanes = evidence_world()
        self.add(tree, lanes, scope_tag(size=28))
        heading = text_at("What each test shows", [0, 3.48, 0], TEXT, 33, BOLD)
        self.at("Agreement is not")
        self.play(FadeIn(heading), run_time=0.78)
        self.at("each test has limits")
        focus = lanes[0]
        self.play(focus.backing.animate.set_fill(opacity=0.47), run_time=1.32)
        for i, cue in enumerate(("Fossil sequences do", "Similarity matters only", "A useful structure")):
            self.at(cue, lead=0.35)
            current = lanes[i]
            if i:
                self.play(focus.backing.animate.set_fill(opacity=0.24),
                          current.backing.animate.set_fill(opacity=0.47), run_time=1.04)
            self.play(FadeIn(current.limit), run_time=0.6)
            focus = current
        self.at("still record ancestry")
        self.play(focus.backing.animate.set_fill(opacity=0.24), FadeOut(heading), run_time=0.72)
        self.finish()


class S13Theory(SpokenScene):
    def construct(self):
        tree, lanes = evidence_world(limits=True)
        _, questions = evidence_world(result=False)
        self.add(tree, lanes, scope_tag(size=28))
        self.at("A scientific theory")
        self.play(*[FadeOut(lane.limit) for lane in lanes[:3]], run_time=0.75)
        self.at("a tested explanation")
        heading = text_at("Scientific theory", [0, 3.47, 0], TEXT, 34, BOLD)
        self.play(FadeIn(heading), run_time=0.71)
        self.at("connects many observations")
        traces = VGroup(*[lane.rail.copy().scale(0.86).set_fill(TEXT, 0.90).set_stroke(width=0)
                          for lane in lanes])
        self.play(LaggedStart(*[GrowFromEdge(trace, LEFT) for trace in traces], lag_ratio=0.45),
                  run_time=2.36)
        replay = evidence_world()[1]
        self.at("Evolution predicts related")
        self.play(FadeOut(heading), FadeOut(traces), LaggedStart(*[swap(a.marker, b.marker, run_time=0.65)
                                                for a, b in zip(lanes, questions)], lag_ratio=0.38),
                  run_time=1.75)
        self.at("before each evidence")
        self.play(LaggedStart(*[lane.backing.animate.set_fill(opacity=0.05) for lane in lanes],
                              lag_ratio=0.28), run_time=1.64)
        self.at("Confidence grows when")
        self.play(LaggedStart(*[AnimationGroup(swap(q.marker, r.marker, run_time=0.85),
                                               row.backing.animate.set_fill(opacity=0.24))
                                for q, r, row in zip(questions, replay, lanes)], lag_ratio=0.56),
                  run_time=3.05)
        self.at("because any label")
        detail = text_at("Agreement across methods", [0, 3.47, 0], TEXT, 34, BOLD)
        self.play(FadeIn(detail), run_time=0.81)
        self.finish()


class S14Rule(SpokenScene):
    def construct(self):
        tree, lanes = evidence_world()
        _, questions = evidence_world(result=False)
        tag = scope_tag(size=28).set_y(-2.83)
        self.add(tree, lanes, tag)
        self.at("Each method could")
        self.play(LaggedStart(*[AnimationGroup(swap(a.marker, b.marker, run_time=0.72),
                                                a.backing.animate.set_fill(opacity=0.05))
                                for a, b in zip(lanes, questions)], lag_ratio=0.35),
                  run_time=2.35)
        self.at("their patterns agree")
        self.play(LaggedStart(*[AnimationGroup(swap(b.marker, a.marker, run_time=0.75),
                                                a.backing.animate.set_fill(opacity=0.24))
                                for a, b in zip(lanes, questions)], lag_ratio=0.32),
                  run_time=1.64)
        self.at("Independent evidence that")
        enclosure = RoundedRectangle(width=13.57, height=6.55, corner_radius=0.33,
                                     stroke_color=TEXT, stroke_width=5.0, stroke_opacity=0.72).move_to([0, 0.06, 0])
        self.play(Create(enclosure), run_time=1.72)
        self.at("strengthens an explanation")
        # The four tests stay separate while the tree's shared fork is identified.
        fork = FORK + RIGHT * 3.13
        ring = Circle(radius=0.68, color=TEXT, stroke_width=4.5, fill_color=TEXT,
                      fill_opacity=0.33).move_to(fork)
        self.play(GrowFromCenter(ring), run_time=1.18)
        self.at("common descent")
        self.play(Create(tree.paths[1].copy().set_stroke(TEXT, 11)), run_time=0.76)
        self.finish()


class S15End(EndCard):
    LINE = "Independent evidence that agrees strengthens an explanation of common descent."
