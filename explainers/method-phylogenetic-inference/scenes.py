"""Word-timed animation for How Phylogenetic Trees Map Relatedness.

Slate is tree structure, blue is sequence evidence, teal is ancestral state,
gold is shared derived state and ancestry, coral is conflict, and green is support.
"""
import base64
from functools import lru_cache
from io import BytesIO

from PIL import Image
from bp_parts import *


CANVAS = "#0E131B"
PANEL = "#273646"
TILE = {"A": "#1D4C51", "C": "#304B6C", "G": "#56451F", "T": "#503C59",
        "U": "#503C59", "-": "#344456", " ": "#344456"}
INK = {"A": "#9DE7E5", "C": "#B9D9FF", "G": "#FFE09A", "T": "#E8CBEF",
       "U": "#E8CBEF", "-": TEXT, " ": TEXT}
CORAL = RED
BRANCH = GREY
ROWS_Y = (2.21, 0.71, -0.79, -2.29)
ORDER = ("lamprey", "shark", "human", "trout")
ROTATED = ("lamprey", "shark", "trout", "human")
TOPOLOGY = ("lamprey", ("shark", ("human", "trout")))
ALTERNATIVE = ("lamprey", (("shark", "trout"), "human"))
NAMES = {
    "lamprey": "Lamprey", "shark": "Shark", "trout": "Trout", "human": "Human",
    "outgroup2": "Outgroup 2", "outgroup3": "Outgroup 3",
    "annelid": "Annelids", "nematode": "Nematodes", "arthropod": "Arthropods",
    "velvet": "Other moulting\nanimals", "moss": "Mosses", "liverwort": "Liverworts",
    "hornwort": "Hornworts", "fern": "Vascular plants",
}
SEQUENCES = {
    "lamprey": "ACGTCACTGAT", "shark": "ACTTCACCGAT",
    "trout": "AC-TCGCTGTT", "human": "ACGTCG-TGTT",
}


def xy(x, y):
    return np.array([float(x), float(y), 0.0])


def surface(width, height, x=0, y=0, color=PANEL):
    return RoundedRectangle(width=width, height=height, corner_radius=min(0.18, height / 2),
                            fill_color=color, fill_opacity=1, stroke_width=0
                            ).move_to(xy(x, y)).set_z_index(-4)


def heading(words, color=TEXT, x=0, y=3.29, size=34):
    return T(words, size, color, weight=BOLD).move_to(xy(x, y))


def teaching_card(words, color=TEXT, x=0, y=3.28, size=33, fill="#293C50"):
    text = heading(words, color, x, y, size)
    return VGroup(surface(text.width + 0.60, text.height + 0.37, x, y, fill), text)


def left_label(words, x, y, size=29, color=TEXT):
    return T(words, size, color, line_spacing=0.87).move_to(xy(x, y), aligned_edge=LEFT)


def scope():
    return scope_tag(size=28, color=TEXT)


@lru_cache(maxsize=16)
def pixels(key):
    return np.array(Image.open(BytesIO(base64.b64decode(ILLUSTRATIONS[key]))).convert("RGBA"))


def specimen(key, center, diameter=1.12):
    image = ImageMobject(pixels(key)).set_height(diameter).move_to(center)
    ring = Circle(diameter / 2, stroke_color="#819CB2", stroke_width=2.1).move_to(center)
    return Group(image, ring)


def outgroup_marker(center, diameter):
    ring = Circle(diameter / 2, stroke_color=GREEN, stroke_width=2.1).move_to(center)
    dots = [Dot(center + xy(x, y) * diameter, radius=0.07 * diameter, color=GREEN)
            for x, y in ((-0.17, -0.06), (0.02, 0.16), (0.17, -0.08))]
    return VGroup(ring, *dots)


def linework(points, color=BRANCH, width=4, opacity=1, radius=0.15):
    """A single stroked path, with a tangent cubic at each bend."""
    points = [np.array(p) for p in points]
    path = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    path.set_cap_style(CapStyleType.ROUND)
    path.start_new_path(points[0])
    for a, b, c in zip(points, points[1:], points[2:]):
        ab, bc = np.linalg.norm(b - a), np.linalg.norm(c - b)
        r = min(radius, ab / 2, bc / 2)
        if r < 0.001:
            continue
        before, after = b - r * (b - a) / ab, b + r * (c - b) / bc
        path.add_line_to(before)
        path.add_cubic_bezier_curve_to(interpolate(before, b, 0.5523),
                                       interpolate(after, b, 0.5523), after)
    path.add_line_to(points[-1])
    return path


def elbow(parent, child, color=BRANCH, width=4, opacity=1):
    return linework((parent, xy(parent[0], child[1]), child), color, width, opacity)


def node(point, color="#AEBDD1", radius=0.105):
    return Circle(radius, stroke_color=color, stroke_width=3, fill_color=CANVAS,
                  fill_opacity=1).move_to(point).set_z_index(3)


def taxa(clade):
    if isinstance(clade, str):
        return (clade,)
    return tuple(name for child in clade for name in taxa(child))


class Tree(Group):
    """One geometry for every cladogram and phylogram in the film.

    Edge and node keys are their descendant sets. Each incoming edge ends at the
    exact point where its children start, including during the projected turn.
    """

    def __init__(self, topology, order, cols=(-6.03, -4.8, -3.0, -0.75, 2.45),
                 ys=ROWS_Y, *, tip_x=None, names=None, diameter=1.12, dim=False,
                 portraits=True, label_size=29, compact=False, label_offset=0.18):
        super().__init__()
        self.edges, self.nodes, self.pos, self.parents = {}, {}, {}, {}
        self.icons, self.labels = {}, {}
        point_y = dict(zip(order, ys))
        tip_x = tip_x or {}
        names = NAMES if names is None else names
        self.root = frozenset(order)
        self.diameter = diameter

        def position(clade, depth):
            if isinstance(clade, str):
                self.pos[clade] = xy(tip_x.get(clade, cols[-1]), point_y[clade])
                return clade
            children = [position(child, depth + 1) for child in clade]
            key = frozenset(taxa(clade))
            self.pos[key] = xy(cols[depth + 1], np.mean([self.pos[c][1] for c in children]))
            for child in children:
                self.parents[child] = key
            return key

        position(topology, 0)
        base = self.pos[self.root]
        self.stem = linework((xy(cols[0], base[1]), base))
        self.add(self.stem)
        for child, parent in self.parents.items():
            color = "#657990" if dim and child == "lamprey" else BRANCH
            self.edges[child] = elbow(self.pos[parent], self.pos[child], color)
            self.add(self.edges[child])
        for key in self.pos:
            if isinstance(key, frozenset):
                self.nodes[key] = node(self.pos[key], radius=0.082 if compact else 0.105)
                self.add(self.nodes[key])
        for key in order:
            end = self.pos[key]
            name_x = end[0] + label_offset
            if portraits:
                center = end + RIGHT * diameter / 2
                self.icons[key] = (specimen(key, center, diameter) if key in ILLUSTRATIONS
                                   else outgroup_marker(center, diameter))
                self.add(self.icons[key])
                name_x = end[0] + diameter + 0.16
            if key in names:
                self.labels[key] = left_label(names[key], name_x, end[1], label_size)
                self.add(self.labels[key])

    def highlight(self, child, color=GOLD, width=7):
        return self.edges[child].copy().set_stroke(color, width=width, opacity=1).set_z_index(2)

    def along(self, child, fraction):
        return self.edges[child].point_from_proportion(fraction)

    def flash_nodes(self, keys, color=GOLD):
        return AnimationGroup(*[
            self.nodes[key].animate.set_stroke(color, width=5) for key in keys
        ], lag_ratio=0.2)


RECENT = frozenset(("human", "trout"))
OLDER = frozenset(("shark", "human", "trout"))
SCALED_X = {"lamprey": 1.05, "shark": 1.9, "human": 0.91, "trout": 2.45}


def vertebrates(order=ORDER, *, dim=True):
    return Tree(TOPOLOGY, order, dim=dim)


def tip_stage(tree, *, right=6.46):
    leaves = [point for key, point in tree.pos.items() if isinstance(key, str)]
    left = leaves[0][0]
    top = max(point[1] for point in leaves) + tree.diameter / 2 + 0.10
    bottom = min(point[1] for point in leaves) - tree.diameter / 2 - 0.10
    return surface(right - left, top - bottom, (right + left) / 2, (top + bottom) / 2)


def resize_tree(tree, target):
    """Match landmarks so the same branches and tips move in straight lines."""
    motions = [Transform(tree.stem, target.stem)]
    motions += [Transform(tree.edges[key], target.edges[key]) for key in tree.edges]
    motions += [Transform(tree.nodes[key], target.nodes[key]) for key in tree.nodes]
    motions += [icon.animate.scale(target.diameter / tree.diameter).move_to(target.icons[key])
                for key, icon in tree.icons.items()]
    motions += [label.animate.move_to(target.labels[key]) for key, label in tree.labels.items()]
    return motions


def ancestor_rings(tree):
    return VGroup(*(node(tree.pos[key], GOLD, radius=0.135) for key in (OLDER, RECENT)))


THINKING = "#675332"


def prediction(thinking=False):
    question = question_card("Closer to shark now?", y=3.28, size=36, color=TEXT)
    card = surface(6.15, 0.77, -0.5, 3.28, color=THINKING if thinking else "#293C50")
    return VGroup(card, question)


def progress_track():
    return linework((xy(-3.2, 2.78), xy(2.2, 2.78)), "#60788C", width=3)


def progress_fill():
    return surface(5.40, 0.14, -0.50, 2.78, GOLD).set_z_index(1)


def traced(edge, color=GOLD, width=11, time_width=0.7):
    flash = edge.copy().set_stroke(color, width=width, opacity=1).set_z_index(4)
    return ShowPassingFlash(flash, time_width=time_width, rate_func=linear)


def trace_tree(tree, keys, color=GOLD, width=11, lag_ratio=0.26):
    return AnimationGroup(*(traced(tree.edges[key], color, width) for key in keys),
                          lag_ratio=lag_ratio)


def tick(point, color=GOLD, half=0.20):
    return linework((point + DOWN * half, point + UP * half), color, width=6).set_z_index(4)


def travel_tick(tree, key, color, duration):
    path = tree.edges[key]
    mark = tick(path.get_start(), color)
    return UpdateFromAlphaFunc(
        mark, lambda m, a: m.move_to(path.point_from_proportion(a)).set_opacity(np.sin(PI * a) ** 0.4),
        run_time=duration, rate_func=linear, remover=True,
    )


def turn(scene, tree, stage, duration):
    """Carry each terminal branch, portrait and label around one side of an ellipse."""
    keys = ("human", "trout")
    pivot = tree.pos[RECENT]
    start = {key: tree.pos[key].copy() for key in keys}
    middle = (start["human"] + start["trout"]) / 2
    rest = (start["human"] - start["trout"]) / 2
    rotating = Group(stage, *(Group(tree.edges[key], tree.icons[key], tree.labels[key]) for key in keys))
    icon_offsets = {key: tree.icons[key].get_center() - start[key] for key in keys}
    label_offsets = {key: tree.labels[key].get_center() - start[key] for key in keys}
    left, right = stage.get_left()[0], stage.get_right()[0]
    height, stage_y = stage.height, stage.get_y()

    def rotate(group, alpha):
        theta = PI * alpha
        lane = np.sin(theta)
        offset = rest * np.cos(theta) + RIGHT * 1.52 * lane
        for tip, key, end in zip(group[1:], keys, (middle + offset, middle - offset)):
            edge, icon, label = tip
            if key == "human" and lane > 0.001:
                # The long arm bends around the other tip's portrait and label.
                shoulder = end[1] + 1.25 * lane ** 2
                bend_x = end[0] - 0.20
                route = (pivot, xy(pivot[0], shoulder), xy(bend_x, shoulder),
                         xy(bend_x, end[1]), end)
                edge.become(linework(route))
            else:
                edge.become(elbow(pivot, end))
            icon.move_to(end + icon_offsets[key])
            label.move_to(end + label_offsets[key])
        expanded_left = left - 1.52 * lane
        expanded_right = right + 0.20 * lane
        group[0].become(surface(expanded_right - expanded_left, height,
                                (expanded_right + expanded_left) / 2, stage_y))

    scene.play(UpdateFromAlphaFunc(rotating, rotate, rate_func=smooth), run_time=duration)
    tree.pos["human"], tree.pos["trout"] = start["trout"], start["human"]


def tiles(letters, center, pitch=0.80, height=0.70, size=29):
    row = VGroup()
    for i, letter in enumerate(letters):
        pos = center + RIGHT * (i - (len(letters) - 1) / 2) * pitch
        tile = RoundedRectangle(width=pitch * 0.90, height=height, corner_radius=0.09,
                                stroke_color="#718398", stroke_width=1.0,
                                fill_color=TILE[letter], fill_opacity=1).move_to(pos)
        row.add(VGroup(tile, M(letter, size, INK[letter]).move_to(pos).set_z_index(1)) if letter != " " else tile)
    return row


def alignment(order=ORDER):
    rows, ends = {}, {}
    for index, key in enumerate(order):
        y = ROWS_Y[index + (4 - len(order))]
        rows[key] = tiles(SEQUENCES[key], xy(-1.56, y), pitch=0.82)
        icon = specimen(key, xy(3.74, y), 1.17)
        name = "Lamprey\n(Outgroup)" if key == "lamprey" else NAMES[key]
        ends[key] = Group(icon, left_label(name, 4.51, y))
    return rows, ends


def alignment_panel():
    return surface(12.91, 5.76, -0.05, -0.04)


def sequence_tracks():
    return VGroup(*(linework((xy(-0.76, y), xy(2.70, y)), "#59718A", 3)
                    for y in ROWS_Y[1:]))


def column_outline(top=2.68, bottom=-2.76, index=5, color=GOLD):
    return RoundedRectangle(width=0.80, height=top - bottom, corner_radius=0.13,
                            stroke_color=color, stroke_width=3.5
                            ).move_to(xy(-1.56 + (index - 5) * 0.82, (top + bottom) / 2))


def gene_strips(x, y, *, rna=False, spacing=0.70):
    a, b, c = ("ACGUACUC", "ACGUAUUC", "ACAUACUC") if rna else ("ACGTACGC", "ACTTAGGC", "ACGTAAGC")
    return VGroup(*(tiles(letters, xy(x, y - spacing * i), pitch=0.52, height=min(0.54, spacing - 0.06), size=28)
                    for i, letters in enumerate((a, b, c))))


def support_badges(tree, values):
    pills = VGroup()
    for key, value in zip((OLDER, RECENT), values):
        badge = boxed_label(value, color=GREEN, size=29, pad=0.12, stroke=2)
        badge.box.set_fill("#183025", opacity=1)
        upper_arm = max(tree.pos[child][1] for child, parent in tree.parents.items() if parent == key)
        badge.move_to(xy(tree.pos[key][0], upper_arm + 0.42))
        pills.add(badge)
    return pills


def column_band():
    """Cycle readable tiles through a fixed window, fading the two clipped edges."""
    left, pitch = -2.12, 0.55
    row = tiles("ACGTCAGCTGATCT", xy(0, 3.27), pitch=pitch, height=0.56, size=28)
    count = len(row)

    def scroll(group, alpha):
        for i, tile in enumerate(group):
            slot = (i - 8.5 * alpha) % count
            tile.set_x(left + slot * pitch)
            tile.set_opacity(min(1, slot / 0.95, (count - slot) / 0.95))

    scroll(row, 0)
    title = heading("Thousands of columns", BLUE, x=-4.55, y=3.27, size=29)
    return row, title, scroll


class S01Hook(SpokenScene, TitleCard):
    TITLE = "How Phylogenetic Trees Map Relatedness"
    LESSON = "Building and reading phylogenetic trees"

    def construct(self):
        self.camera.background_color = CANVAS
        _, ends = alignment(ROTATED[1:])
        stage = surface(3.50, 4.76, 4.63, -0.79)
        mark = T("?", 140, GOLD, font=TITLE_FONT).move_to(xy(-2.95, -0.66))
        pairs = [ArcBetweenPoints(xy(2.95, ROWS_Y[i]), xy(2.95, ROWS_Y[i + 1]),
                                 angle=-2.05, color=GOLD, stroke_width=4) for i in (1, 2)]
        dotted = [DashedVMobject(pair, num_dashes=13, dashed_ratio=0.42).set_opacity(0.55) for pair in pairs]
        self.add(stage, *ends.values(), mark)
        self.at("Is a trout")
        self.play(LaggedStart(*(Create(d) for d in dotted), lag_ratio=0.32), run_time=1.92)
        title = fit_text(self.TITLE, max_w=11.4, size=43, min_size=36, font=TITLE_FONT).move_to(xy(-0.5, 3.29))
        self.play(FadeIn(title), run_time=0.35)
        self.at("Shark and trout")
        bracket = linework((xy(2.83, 0.71), xy(2.43, 0.71), xy(2.43, -0.79), xy(2.83, -0.79)), BLUE, 5)
        self.play(FadeOut(title), FadeOut(mark), *(FadeOut(x) for x in dotted),
                  Create(bracket), run_time=0.65)
        self.play(traced(bracket, BLUE, width=13), run_time=1.65)
        self.at("To test who")
        tracks = sequence_tracks()
        data = heading("Sequence data", BLUE, x=-3.86, y=2.17)
        self.play(FadeOut(bracket), Transform(stage, alignment_panel()),
                  FadeIn(data), LaggedStart(*(Create(row) for row in tracks), lag_ratio=0.28),
                  run_time=1.18)
        self.at("biologists read DNA")
        self.play(LaggedStart(*(traced(row, BLUE, width=8) for row in tracks), lag_ratio=0.21),
                  run_time=1.55)
        self.finish()


class S02SequenceAlign(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        rows, ends = alignment(ROTATED[1:])
        panel, tracks = alignment_panel(), sequence_tracks()
        data = heading("Sequence data", BLUE, x=-3.86, y=2.17)
        tissue = heading("Tissue", TEXT, x=-4.76, y=2.17)
        self.add(panel, tracks, data, *ends.values(), scope())
        self.at("Start with tissue")
        self.play(swap(data, tissue, run_time=0.62))
        samples = Group()
        for key, name, phrase, y in (("fin", "Fin clip", "a fin clip", -0.04),
                                     ("blood", "Blood", "blood or a leaf", -2.29)):
            self.at(phrase, lead=0.40)
            picture = specimen(key, xy(-5.87, y), 0.98)
            label = left_label(name, -5.23, y)
            sample = Group(picture, label)
            samples.add(sample)
            self.play(FadeIn(sample), run_time=0.48)
        self.at("Scientists extract DNA", lead=0.85)
        extracts = VGroup()
        incoming = VGroup()
        for y in (-0.04, -2.29):
            chip = teaching_card("DNA or RNA", BLUE, x=-1.96, y=y, size=28)
            extracts.add(chip)
            incoming.add(Arrow(xy(-3.81, y), chip.get_left() + LEFT * 0.08,
                               buff=0, color=BLUE, stroke_width=3, tip_length=0.13))
        self.play(FadeIn(extracts), LaggedStart(*(GrowArrow(a) for a in incoming), lag_ratio=0.25),
                  run_time=0.78)

        routes = VGroup()
        preview = VGroup()
        for key, y in zip(ROTATED[1:], ROWS_Y[1:]):
            source_y = -2.29 if key == "human" else -0.04
            start = extracts[1 if key == "human" else 0].get_right() + RIGHT * 0.08
            # The fan from the fin sample feeds both fish rows.
            curve = linework((start, xy(-0.30, source_y), xy(-0.30, y), xy(-0.04, y)),
                             BLUE, width=3)
            arrow = Arrow(xy(-0.09, y), xy(0.10, y), color=BLUE, buff=0,
                          stroke_width=3, tip_length=0.13)
            routes.add(VGroup(curve, arrow))
            preview.add(tiles(SEQUENCES[key].replace("-", "")[:4], xy(1.44, y),
                              pitch=0.61, height=0.66))
        self.at("sequence shared genes", lead=0.42)
        self.play(FadeOut(tracks), run_time=0.23)
        self.play(LaggedStart(*(AnimationGroup(Create(route[0]), GrowArrow(route[1]), FadeIn(row))
                                for route, row in zip(routes, preview)), lag_ratio=0.16), run_time=0.89)
        offsets = {"shark": 0.10, "trout": 0.52, "human": 0.23}
        letters, gaps = {}, {}
        for key, row in rows.items():
            letters[key] = VGroup(*(tile for char, tile in zip(SEQUENCES[key], row) if char != "-"))
            gaps[key] = VGroup(*(tile for char, tile in zip(SEQUENCES[key], row) if char == "-"))
            for i, tile in enumerate(letters[key]):
                tile.set_x(-1.56 + (i - 5) * 0.82 + offsets[key])
        self.at("or whole genomes", lead=0)
        self.play(FadeOut(Group(tissue, samples, extracts, incoming, routes)), run_time=0.59)
        self.play(FadeOut(preview), run_time=0.19)
        self.play(LaggedStart(*(FadeIn(r) for r in letters.values()), lag_ratio=0.20), run_time=0.92)
        self.at("Software lines the letters")
        moves = []
        for key, row in letters.items():
            columns = [i for i, char in enumerate(SEQUENCES[key]) if char != "-"]
            moves.extend(tile.animate.set_x(-1.56 + (i - 5) * 0.82) for tile, i in zip(row, columns))
        self.play(*moves, run_time=1.92)
        self.at("Each column holds")
        outline = column_outline(top=1.18, index=5)
        aligned_column = surface(0.90, 4.00, -1.56, -0.79, "#4F513E").set_z_index(-2)
        self.play(Create(outline), FadeIn(aligned_column), panel.animate.set_fill("#31465A"), run_time=1.50)
        self.at("with gaps where")
        gap_title = teaching_card("Gaps", INK["C"], x=-1.56, y=2.24, size=33)
        present_gaps = [g for g in gaps.values() if len(g)]
        self.play(FadeIn(gap_title), FadeOut(outline), FadeOut(aligned_column),
                  LaggedStart(*(FadeIn(g) for g in present_gaps), lag_ratio=0.30),
                  panel.animate.set_fill("#354154"), run_time=1.09)
        self.at("gained or lost")
        self.play(FadeOut(gap_title), FadeIn(outline), FadeIn(aligned_column),
                  panel.animate.set_fill(PANEL), run_time=1.16)
        self.finish()


def candidate(topology, order, x):
    return Tree(topology, order, cols=tuple(x + d for d in (-2.73, -2.33, -1.74, -1.10, 0.0)),
                ys=(1.57, 0.52, -0.53, -1.58), diameter=0.72, compact=True, label_size=28)


class S03ScoreTrees(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        rows, ends = alignment(ROTATED)
        panel = alignment_panel()
        outline = column_outline(top=1.18)
        focus = surface(0.90, 4.00, -1.56, -0.79, "#4F513E").set_z_index(-2)
        self.add(panel, scope(), outline, focus,
                 *(rows[k] for k in ROTATED[1:]), *(ends[k] for k in ROTATED[1:]))
        self.at("Add an out")
        self.play(FadeOut(outline), FadeOut(focus), run_time=1.06)
        self.at("like a lamprey", lead=0.45)
        self.play(FadeIn(ends["lamprey"]), FadeIn(rows["lamprey"], shift=RIGHT * 0.30), run_time=1.04)
        self.at("In one schematic column")
        outline = column_outline()
        focus = surface(0.90, 5.55, -1.56, -0.04, "#4F513E").set_z_index(-2)
        self.play(Create(outline), FadeIn(focus), run_time=1.10)
        self.at("lamprey and shark")
        at_a = [rows[k][5][0] for k in ("lamprey", "shark")]
        at_g = [rows[k][5][0] for k in ("trout", "human")]
        dim_others = [cell[0].animate.set_fill("#293746") for row in rows.values()
                      for i, cell in enumerate(row) if i != 5]
        self.play(LaggedStart(*(a.animate.set_fill("#276C72") for a in at_a), lag_ratio=0.36),
                  *dim_others, run_time=1.32)
        self.at("and human share G", lead=0.50)
        self.play(LaggedStart(*(g.animate.set_fill("#806729") for g in at_g), lag_ratio=0.4), run_time=1.5)
        self.at("Lamprey's A is")
        a_note = teaching_card("A   Ancestral state", INK["A"], x=-0.90, y=-3.20, size=31,
                               fill="#284249")
        g_note = teaching_card("G   Shared derived state", INK["G"], x=-0.90, y=-3.20, size=31,
                               fill="#453A26")
        self.play(FadeIn(a_note), run_time=0.5)
        self.at("shared derived state", lead=0.55)
        self.play(swap(a_note, g_note, run_time=0.71))
        self.at("Grouping trout with human", lead=0.91)
        self.play(*(FadeOut(m) for m in (*self.mobjects,)), run_time=0.51)
        self.add(scope())
        left = candidate(TOPOLOGY, ORDER, -3.52)
        right = candidate(ALTERNATIVE, ("lamprey", "shark", "trout", "human"), 3.04)
        panels = VGroup(surface(6.33, 5.8, -3.31, -0.02), surface(6.33, 5.8, 3.31, -0.02))
        self.play(FadeIn(panels), FadeIn(left), FadeIn(right), run_time=0.65)
        self.at("needs one change", lead=0.25)
        one = caption("1 change", 34, INK["G"], y=-2.33).set_x(-3.31)
        one_mark = tick(left.along(RECENT, 0.83), GOLD, 0.15)
        one_event = heading("A → G", INK["G"], x=-5.70, y=2.33, size=28)
        self.play(Create(one_mark), FadeIn(one), FadeIn(one_event), run_time=0.62)
        self.at("shark with trout needs two", lead=0.25)
        two = caption("2 changes", 34, CORAL, y=-2.33).set_x(3.31)
        two_marks = VGroup(*(tick(right.along(k, 0.80), CORAL, 0.15) for k in ("trout", "human")))
        two_event = heading("A → G", CORAL, x=0.94, y=2.33, size=28)
        self.play(LaggedStart(*(Create(m) for m in two_marks), lag_ratio=0.5),
                  FadeIn(two), FadeIn(two_event), run_time=1.12)
        self.at("Real studies score", lead=0.62)
        tree = vertebrates()
        stage = tip_stage(left, right=-0.17)
        strip, screen, scroll = column_band()
        self.add(stage)
        self.play(*(FadeOut(m) for m in (right, panels, one, two, one_mark, two_marks, one_event, two_event)),
                  run_time=0.31)
        self.play(*resize_tree(left, tree), Transform(stage, tip_stage(tree)), run_time=1.02)
        self.remove(left)
        self.add(tree)
        self.play(FadeIn(strip), FadeIn(screen), run_time=0.35)
        self.play(UpdateFromAlphaFunc(strip, scroll, rate_func=linear), run_time=1.75)
        self.at("often by likelihood")
        self.play(FadeOut(strip), FadeOut(screen), trace_tree(tree, (OLDER, RECENT), TEAL), run_time=1.12)
        self.at("report support", lead=0.38)
        self.play(FadeIn(support_badges(tree, ("99%", "98%"))), FadeIn(heading("Support", GREEN)),
                  stage.animate.set_fill("#2D443F"),
                  tree.flash_nodes((OLDER, RECENT), GREEN), run_time=0.65)
        self.finish()


class S04Reading(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        tree = vertebrates()
        badges = support_badges(tree, ("99%", "98%"))
        support = heading("Support", GREEN)
        stage = tip_stage(tree).set_fill("#2D443F")
        self.add(stage, tree, badges, support, scope())
        self.at("Every branching point")
        self.play(FadeOut(badges), FadeOut(support), stage.animate.set_fill(PANEL),
                  tree.flash_nodes((tree.root, OLDER, RECENT)), run_time=1.56)
        self.at("marks a common ancestor")
        label = teaching_card("Common ancestors", INK["G"], fill="#453A26")
        self.play(FadeIn(label), trace_tree(tree, ("lamprey", OLDER, RECENT), GOLD, width=13),
                  run_time=2.62)
        self.at("Characters change along")
        change = teaching_card("Change along branches", INK["A"], fill="#284249")
        self.play(swap(label, change, run_time=0.68))
        self.play(LaggedStart(travel_tick(tree, "shark", TEAL, 1.83),
                              travel_tick(tree, RECENT, GOLD, 1.28), lag_ratio=0.42))
        self.at("Trout is closer")
        recent = tree.highlight(RECENT)
        pair = VGroup(tree.highlight("human"), tree.highlight("trout"))
        clade_band = surface(4.26, 2.88, 4.41, -1.50, "#493F2F").set_z_index(-3)
        self.play(FadeOut(change), FadeIn(clade_band),
                  LaggedStart(*(Create(m) for m in pair), lag_ratio=0.38), run_time=1.10)
        self.at("than to a shark")
        old = teaching_card("Older ancestor", INK["G"], x=-4.75, y=-1.11, size=29, fill="#453A26")
        self.play(FadeIn(old), GrowFromCenter(node(tree.pos[OLDER], GOLD, 0.145)), run_time=0.74)
        self.at("Your ancestor with trout", lead=0.40)
        self.play(Create(recent), run_time=0.98, rate_func=linear)
        new = teaching_card("More recent ancestor", INK["G"], x=0.27, y=-0.23, size=29, fill="#453A26")
        self.play(FadeIn(new), GrowFromCenter(node(tree.pos[RECENT], GOLD, 0.145)), run_time=0.72)
        self.at("It descends from")
        self.play(traced(recent, GOLD, 13), clade_band.animate.set_fill("#594831"), run_time=1.82)
        self.finish()


class S05PredictQ(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        tree = vertebrates()
        stage = tip_stage(tree)
        self.add(stage, tree, ancestor_rings(tree), scope())
        self.at("Now watch")
        pivot = tree.pos[RECENT]
        arrow = Arc(radius=0.47, start_angle=PI * 1.12, angle=-PI * 1.25,
                    arc_center=pivot, color=GOLD, stroke_width=7).add_tip(tip_length=0.18)
        arrow.set_z_index(5)
        self.play(Create(arrow), run_time=1.55)
        self.at("node spins so", lead=0.40)
        turn(self, tree, stage, duration=1.33)
        self.at("trout sits beside", lead=0.02)
        self.play(FadeOut(arrow), traced(tree.edges["trout"], GOLD), run_time=1.22)
        self.at("Does spinning that")
        self.play(FadeIn(prediction(), shift=DOWN * 0.14), Create(progress_track()), run_time=0.65)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = CANVAS
        tree = vertebrates(ROTATED)
        rings = ancestor_rings(tree)
        track = progress_track()
        full = progress_fill()
        line = full.copy().stretch(0.001, 0, about_edge=LEFT)
        card = prediction()
        self.add(tip_stage(tree), tree, rings, scope(), card, track, line)
        seconds = float(os.environ.get("KX_DURATION", "4.5"))

        def pulse_ring(ring, phase):
            def update(m, alpha):
                peak = max(0, np.sin(TAU * alpha + phase))
                m.become(node(ring.get_center(), GOLD, 0.135 + 0.18 * peak))
            return UpdateFromAlphaFunc(ring, update, rate_func=linear)

        self.play(Transform(line, full, rate_func=linear, run_time=seconds),
                  pulse_ring(rings[0], 0).set_run_time(seconds),
                  pulse_ring(rings[1], PI).set_run_time(seconds),
                  card[0].animate(run_time=0.70).set_fill(THINKING))


def molecular_paths(tree):
    paths, guides = {}, VGroup()
    for key, x in SCALED_X.items():
        end = tree.pos[key]
        measured = xy(x, end[1])
        paths[key] = elbow(tree.pos[tree.parents[key]], measured)
        if x < end[0]:
            guides.add(DashedLine(measured, end, color="#688197", stroke_width=3.2,
                                  dash_length=0.09))
    return paths, guides


def hatches(tree):
    marks = VGroup()
    for child, parent in tree.parents.items():
        a, b = tree.pos[parent], tree.pos[child]
        end = SCALED_X.get(child, b[0])
        for x in np.arange(a[0] + 0.39, end - 0.19, 0.42):
            marks.add(tick(xy(x, b[1]), BLUE, 0.067).set_stroke(width=2.7))
    return marks


def side_lineages(tree):
    human_y = tree.pos["human"][1]
    tip_x = tree.pos["human"][0]
    lineages = Group()
    for i, (x, dy) in enumerate(((0.38, 0.75), (1.02, -0.75)), start=1):
        fork, end = xy(x, human_y), xy(tip_x, human_y + dy)
        leaf = Dot(end + RIGHT * 0.09, radius=0.09, color=BRANCH)
        lineages.add(Group(elbow(fork, end), node(fork, radius=0.08), leaf,
                           left_label(f"Side lineage {i}", tip_x + 1.28, end[1], 28)))
    return lineages


def clock_label():
    face = Circle(0.20, color=TEXT, stroke_width=2.8).move_to(xy(1.0, -3.24))
    hands = linework((face.get_top() + DOWN * 0.10, face.get_center(),
                      face.get_center() + xy(0.08, -0.04)), TEXT, width=2.4)
    strike = linework((face.get_corner(DL), face.get_corner(UR)), CORAL, width=4)
    return VGroup(face, hands, strike, left_label("Not years", 1.38, -3.24))


class S07RevealScale(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        tree = vertebrates(ROTATED)
        question = prediction(thinking=True)
        progress = progress_fill()
        stage, rings = tip_stage(tree), ancestor_rings(tree)
        self.add(stage, tree, rings, scope(), question, progress)
        self.at("No")
        no = teaching_card("No", INK["G"], x=-0.5, size=43, fill="#453A26")
        self.play(swap(question, no, run_time=0.75), FadeOut(progress))
        self.at("Rotating changes only")
        link = tree.highlight(RECENT)
        self.play(Create(link), run_time=0.47)
        turn(self, tree, stage, duration=1.72)
        self.at("which ancestor is more recent")
        self.play(traced(link, GOLD, 13), run_time=1.12)
        self.at("Relatedness lives")
        related = teaching_card("Relatedness at nodes", INK["G"], fill="#453A26")
        self.play(swap(no, related, run_time=0.84), tree.flash_nodes((OLDER, RECENT)))
        self.at("Change lives on")
        change = teaching_card("Change along branches", INK["A"], fill="#284249")
        self.play(swap(related, change, run_time=0.75), FadeOut(link))
        self.play(travel_tick(tree, "trout", TEAL, 1.65))
        self.at("Extraside branches", lead=0.55)
        lineages = side_lineages(tree)
        extra = teaching_card("Extra side branches", TEXT, fill="#354C60")
        self.play(swap(change, extra, run_time=0.76), stage.animate.set_fill("#33465A"),
                  LaggedStart(*(AnimationGroup(Create(edge), FadeIn(fork),
                                               FadeIn(leaf), FadeIn(label), lag_ratio=0.38)
                                for edge, fork, leaf, label in lineages), lag_ratio=0.27),
                  run_time=1.50)
        self.at("move that shared")
        shared = tree.highlight(RECENT, INK["G"], width=8)
        unchanged = teaching_card("Same shared ancestor", INK["G"], fill="#453A26")
        self.play(Create(shared), swap(extra, unchanged, run_time=0.75), run_time=1.05)
        self.play(FadeOut(lineages), FadeOut(shared), run_time=0.65)
        self.at("On scaled molecular")
        paths, guides = molecular_paths(tree)
        aligned = {key: tree.edges[key].copy() for key in paths}
        self.play(*(Transform(tree.edges[key], path) for key, path in paths.items()),
                  FadeIn(guides), FadeOut(unchanged), stage.animate.set_fill("#2B3E54"), run_time=1.76)
        self.at("branch lengths show")
        measure = caption("Sequence change", 31, BLUE, y=-3.24).set_x(-3.58)
        marks = hatches(tree)
        self.play(LaggedStart(*(GrowFromCenter(t) for t in marks), lag_ratio=0.043),
                  FadeIn(measure), run_time=1.51)
        self.at("not years", lead=0.38)
        clock = clock_label()
        self.play(FadeIn(clock), run_time=0.48)
        self.play(trace_tree(tree, (OLDER, RECENT), BLUE, width=8), run_time=0.78)
        self.play(*(Transform(tree.edges[key], path) for key, path in aligned.items()),
                  FadeOut(Group(marks, guides, measure, clock, rings)),
                  stage.animate.set_fill(PANEL),
                  tree.flash_nodes((OLDER, RECENT), "#AEBDD1"), run_time=0.66)
        self.finish()


CHECKED_ORDER = ("outgroup2", "outgroup3", *ORDER)
CHECKED_TOPOLOGY = ("outgroup2", "outgroup3", "lamprey", ("shark", ("human", "trout")))


def checked_tree():
    return Tree(CHECKED_TOPOLOGY, CHECKED_ORDER, ys=np.linspace(2.39, -2.39, 6),
                diameter=0.70, compact=True, dim=True)


class S08ControlsBuild(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        tree = vertebrates()
        stage = tip_stage(tree)
        self.add(stage, tree, scope())
        self.at("Trees are hypotheses")
        hypothesis = teaching_card("A testable hypothesis", fill="#354C60")
        self.play(FadeIn(hypothesis), stage.animate.set_fill("#33475C"), run_time=0.62)
        self.play(trace_tree(tree, (OLDER, RECENT, "trout"), BLUE, width=8), run_time=2.22)
        self.at("Distant lineages can")
        events = VGroup(*(tick(tree.along(k, 0.78), CORAL) for k in ("shark", "trout")))
        tip_bands = VGroup(*(surface(stage.width, 1.32, stage.get_x(), tree.pos[key][1], "#493340")
                             .set_z_index(-3) for key in ("shark", "trout")))
        self.play(FadeOut(hypothesis), travel_tick(tree, "shark", CORAL, 1.1),
                  Create(events[0]), FadeIn(tip_bands[0]), run_time=1.15)
        self.play(travel_tick(tree, "trout", CORAL, 1.2), Create(events[1]), FadeIn(tip_bands[1]), run_time=1.25)
        self.at("called convergence")
        warning = teaching_card("Convergence", "#FF9B91", fill="#503030")
        self.play(FadeIn(warning),
                  trace_tree(tree, ("shark", "trout"), CORAL, width=8), run_time=1.16)
        self.at("Outgroups can change")
        out = tick(tree.along("lamprey", 0.62), CORAL)
        self.play(FadeOut(warning), FadeOut(events), FadeOut(tip_bands),
                  stage.animate.set_fill(PANEL), Create(out), run_time=0.70)
        self.at("one gene's history", lead=0.4)
        species = candidate(TOPOLOGY, ORDER, -3.52)
        conflict = candidate(("lamprey", (("shark", "human"), "trout")), ORDER, 3.04)
        species_title = heading("Species tree", TEXT, x=-3.31)
        one_gene = heading("One gene’s tree", CORAL, x=3.31)
        conflict_clade = frozenset(("shark", "human"))
        conflict.edges[conflict_clade].set_stroke(CORAL, width=6)
        conflict.edges["shark"].set_stroke(CORAL, width=6)
        conflict.edges["human"].set_stroke(CORAL, width=6)
        left_panel = surface(6.33, 4.86, -3.31, 0)
        right_panel = surface(6.33, 4.86, 3.31, 0)
        self.play(*resize_tree(tree, species), FadeOut(stage), FadeOut(out),
                  FadeIn(left_panel), FadeIn(species_title), run_time=1.08)
        self.play(FadeIn(right_panel), FadeIn(one_gene),
                  Create(conflict.stem), FadeIn(Group(*conflict.icons.values(), *conflict.labels.values())),
                  LaggedStart(*(Create(edge) for edge in conflict.edges.values()), lag_ratio=0.12),
                  FadeIn(VGroup(*conflict.nodes.values())), run_time=1.48)
        self.at("differ from the species", lead=0.06)
        self.play(trace_tree(species, (RECENT, "trout", "human"), GOLD, width=8),
                  trace_tree(conflict, (conflict_clade, "shark", "human"), CORAL, width=8),
                  run_time=1.35)
        self.at("So studies check", lead=0.38)
        checked = checked_tree()
        checks = heading("Several outgroups", GREEN)
        self.play(FadeOut(Group(tree, conflict, left_panel, right_panel, species_title, one_gene)),
                  run_time=0.38)
        self.play(FadeIn(tip_stage(checked)), FadeIn(checked), FadeIn(checks), run_time=0.56)
        self.play(trace_tree(checked, CHECKED_ORDER[:3], GREEN, width=8, lag_ratio=0.40),
                  run_time=1.25)
        self.at("use many genes", lead=0.25)
        genes = heading("Many genes", BLUE)
        self.play(swap(checks, genes, run_time=0.50),
                  trace_tree(checked, (OLDER, RECENT), BLUE, width=8), run_time=1.17)
        self.at("report node support", lead=0.25)
        badges = support_badges(checked, ("99%", "95%"))
        self.play(swap(genes, heading("Node support", GREEN), run_time=0.65), FadeIn(badges),
                  checked.flash_nodes((OLDER, RECENT), GREEN), run_time=0.82)
        self.finish()


def time_axis(tree):
    x0, x1, y = -6.02, tree.pos["trout"][0], -3.03
    spine = linework((xy(x0, y), xy(x1, y)), GREY, 3)
    labels = ((x0, "Earlier"), (tree.pos[OLDER][0], "Fossil age"), (x1, "Present"))
    ticks = VGroup(*(VGroup(tick(xy(x, y), GOLD, 0.09).set_stroke(width=3),
                            heading(text, TEXT, x=x, y=y - 0.41, size=28))
                     for x, text in labels))
    return spine, ticks


def plot_traits():
    """A schematic fit using the lesson example's shared-branch covariance."""
    groups = (
        np.array([(0.8, 1.0), (1.2, 1.3), (1.55, 1.05), (1.96, 1.34)]),
        np.array([(4.96, 5.0), (5.33, 5.18), (5.79, 5.10), (6.14, 5.37)]),
    )
    plot = Plot(box=(0.52, 6.05, -2.36, 2.34), xr=(0, 7), yr=(0, 6.1),
                xlabel="Trait A", ylabel="Trait B", label_size=29, color=TEXT)
    data = np.concatenate(groups)
    clade = np.repeat(np.arange(len(groups)), [len(g) for g in groups])
    covariance = 0.12 + 0.87 * (clade[:, None] == clade) + 0.025 * np.eye(len(data))
    factor = np.linalg.cholesky(covariance)
    design = np.column_stack([np.ones(len(data)), data[:, 0]])
    ordinary = np.linalg.lstsq(design, data[:, 1], rcond=None)[0]
    adjusted = np.linalg.lstsq(np.linalg.solve(factor, design),
                               np.linalg.solve(factor, data[:, 1]), rcond=None)[0]
    lines = [plot.curve(lambda x: coeff[0] + coeff[1] * x, color=color, width=5,
                        x0=0.40, x1=6.50) for coeff, color in ((ordinary, GREY), (adjusted, TEAL))]
    dots = VGroup(*(VGroup(*(Dot(plot.pt(x, y), radius=0.105, color=color).set_z_index(5)
                              for x, y in group)) for group, color in zip(groups, (TEAL, GOLD))))
    return plot, dots, lines


class S09ControlsUse(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        checked = checked_tree()
        checks_stage = tip_stage(checked)
        badges = support_badges(checked, ("99%", "95%"))
        checked.nodes[OLDER].set_stroke(GREEN, width=5)
        checked.nodes[RECENT].set_stroke(GREEN, width=5)
        support = heading("Node support", GREEN)
        self.add(checks_stage, checked, badges, support, scope())
        self.at("Using trees has")
        tree = vertebrates()
        stage = tip_stage(tree)
        self.play(FadeOut(Group(checked, checks_stage, badges, support)), run_time=0.43)
        self.play(FadeIn(Group(tree, stage)), trace_tree(tree, (OLDER, RECENT), BLUE, width=8), run_time=1.2)
        self.at("Turning change into time")
        axis, ticks = time_axis(tree)
        time = heading("Time (calibrated)", INK["G"], x=-0.19, y=-3.44, size=28)
        time_band = surface(10.27, 0.98, -1.48, -3.26, "#263648")
        self.play(FadeIn(time_band), Create(axis), LaggedStart(*(FadeIn(t) for t in ticks), lag_ratio=0.18),
                  FadeIn(time), run_time=1.18)
        self.at("usually fossils")
        anchor = tree.pos[OLDER]
        fossil = specimen("fossil", anchor + UP * 0.64, 0.78)
        pin = linework((fossil.get_bottom(), anchor), GOLD, 4)
        self.play(FadeIn(fossil, shift=UP * 0.38), Create(pin),
                  time_band.animate.set_fill("#43392B"), run_time=0.84)
        self.at("anchored at nodes")
        self.play(Indicate(tree.nodes[OLDER], color=GOLD), time_band.animate.set_fill("#304255"), run_time=1.30)
        self.at("Parham and colleagues", lead=0.44)
        reference = teaching_card("Parham and colleagues, 2012", INK["G"], fill="#453A26")
        self.play(FadeIn(reference), run_time=0.66)
        self.at("a misplaced or")
        displacement = xy(-0.79, 0.49)
        tick_shifts = (0.68, -0.65, 0)
        self.play(fossil.animate.shift(displacement), pin.animate.shift(displacement).set_stroke(CORAL, 4),
                  *(mark.animate.shift(RIGHT * dx).set_color(CORAL) for mark, dx in zip(ticks, tick_shifts)),
                  time_band.animate.set_fill("#4B3039"),
                  run_time=1.45)
        self.play(fossil.animate.shift(-displacement), pin.animate.shift(-displacement).set_stroke(GOLD, 4),
                  *(AnimationGroup(mark[0].animate.shift(LEFT * dx).set_color(GOLD),
                                   mark[1].animate.shift(LEFT * dx).set_color(TEXT))
                    for mark, dx in zip(ticks, tick_shifts)),
                  time_band.animate.set_fill("#304255"),
                  run_time=1.30)
        self.at("Related species share", lead=0.70)
        compact = Tree(TOPOLOGY, ORDER, cols=(-6.33, -5.62, -4.87, -4.25, -3.22),
                       diameter=0.75, compact=True)
        plot, points, (ordinary, adjusted) = plot_traits()
        plot_stage = surface(6.84, 6.31, 3.24, 0.06)
        self.play(FadeOut(VGroup(axis, ticks, time_band, time, pin, reference)), FadeOut(fossil), run_time=0.44)
        self.play(*resize_tree(tree, compact), Transform(stage, tip_stage(compact, right=-0.38)), run_time=0.88)
        self.play(FadeIn(plot_stage), Create(plot.axes), FadeIn(plot.xlabel), FadeIn(plot.ylabel), run_time=0.63)
        colors = VGroup(compact.highlight("shark", TEAL), compact.highlight(RECENT, GOLD),
                        compact.highlight("trout", GOLD), compact.highlight("human", GOLD))
        clades = VGroup(heading("Shark clade", INK["A"], x=2.58, y=2.72, size=28),
                        heading("Trout + human", INK["G"], x=5.11, y=2.72, size=28))
        self.play(LaggedStart(*(Create(path) for path in colors), lag_ratio=0.10),
                  LaggedStart(*(FadeIn(cluster, scale=0.75) for cluster in points), lag_ratio=0.28),
                  FadeIn(clades), run_time=1.22)
        self.at("independent data points")
        simple = heading("Ordinary regression", TEXT, x=3.17, y=3.43, size=30)
        self.play(Create(ordinary), FadeIn(simple), plot_stage.animate.set_fill("#34475A"), run_time=1.32)
        self.at("Phylogenetic regression")
        fit_label = heading("Phylogenetic regression", INK["A"], x=3.17, y=3.43, size=30)
        self.play(Transform(ordinary, adjusted), swap(simple, fit_label, run_time=1.05),
                  plot_stage.animate.set_fill("#24434C"), run_time=2.05)
        self.at("ancestry when testing")
        self.play(trace_tree(compact, ("shark", RECENT, "trout", "human"), GOLD), run_time=1.2)
        self.finish()


DOMAIN_NAMES = {"bacteria": "Bacteria", "archaea": "Archaea", "asgard": "Asgard archaea",
                "eukarya": "Eukarya"}


def domain_tree(modern=False):
    cols = (-6.03, -4.80, -2.9, -0.70, 2.45)
    if modern:
        names = {**DOMAIN_NAMES, "archaea": "Other archaea"}
        return Tree(("bacteria", ("archaea", ("asgard", "eukarya"))),
                    ("bacteria", "archaea", "asgard", "eukarya"),
                    cols, portraits=False, names=names, label_offset=0.28)
    return Tree(("bacteria", "archaea", "eukarya"), ("bacteria", "archaea", "eukarya"),
                cols, ys=(2.21, -0.04, -2.29), portraits=False, names=DOMAIN_NAMES,
                label_offset=0.28)


class S10UnlockedDomains(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        panel = alignment_panel()
        pieces = heading("rRNA pieces from different microbes", BLUE, x=-0.45, y=3.28)
        samples = Group()
        for i, (y, letters) in enumerate(zip((2.21, -0.04, -2.29),
                                               ("ACGUACUAC", "ACGUUCUGC", "ACAUACUCC")), start=1):
            samples.add(Group(left_label(f"Microbe {i}", -5.47, y),
                              tiles(letters, xy(1.15, y), pitch=0.72, height=0.75)))
        self.add(panel, scope(), pieces, samples)
        self.at("Trees reshaped biology")
        self.play(LaggedStart(*(traced(linework((xy(row[1].get_left()[0], row[1].get_bottom()[1] - 0.10),
                                                xy(row[1].get_right()[0], row[1].get_bottom()[1] - 0.10))),
                                             BLUE, width=6).set_run_time(1.2)
                                for row in samples), lag_ratio=0.38),
                  panel.animate.set_fill("#334A61"), run_time=2.15)
        self.at("In 1977")
        tag = teaching_card("1977", INK["G"], x=-4.98, y=1.15, fill="#453A26")
        self.play(FadeIn(tag), panel.animate.set_fill(PANEL), run_time=0.72)
        self.at("compared short ribosomal")
        frame = RoundedRectangle(width=0.70, height=5.38, corner_radius=0.08,
                                 stroke_color=TEAL, stroke_width=2.4).move_to(xy(1.15, -0.04))
        self.play(Create(frame), panel.animate.set_fill("#375067"), run_time=1.30)
        second_column = frame.copy().shift(RIGHT * 0.72)
        self.play(swap(frame, second_column, run_time=1.18), panel.animate.set_fill("#2B4053"))
        self.at("In 1990", lead=0.32)
        tree = domain_tree()
        stage = tip_stage(tree)
        next_date = teaching_card("1990", INK["G"], x=-4.8, fill="#453A26")
        self.remove(panel, samples, tag, pieces, second_column)
        self.add(stage, tree, next_date)
        self.play(stage.animate.set_fill("#31485E"),
                  trace_tree(tree, ("bacteria", "archaea", "eukarya"), BLUE, width=11), run_time=1.92)
        self.at("proposed three domains")
        proposed = teaching_card("Three domains", INK["G"], x=-4.8, fill="#453A26")
        self.play(trace_tree(tree, ("bacteria", "archaea", "eukarya"), BLUE, width=9, lag_ratio=0.65),
                  swap(next_date, proposed, run_time=0.9), stage.animate.set_fill(PANEL), run_time=2.65)
        self.at("Many gene trees", lead=0.27)
        modern = domain_tree(modern=True)
        many = heading("Many genes", BLUE, x=-4.8)
        strip = tiles("ACGUACUACGU", xy(-0.33, 1.05), pitch=0.53, height=0.56)
        self.play(swap(proposed, many, run_time=0.63), FadeIn(strip, shift=RIGHT * 0.35), run_time=0.80)
        self.at("nest eukaryotes inside", lead=0.52)
        self.play(FadeOut(strip), run_time=0.28)
        archaea_clade = frozenset(("archaea", "asgard", "eukarya"))
        pair = frozenset(("asgard", "eukarya"))
        # Both pre-existing tips stay attached to the growing Archaea backbone.
        previous = tree.pos[tree.root]
        stems = VGroup(elbow(previous, previous + RIGHT * 0.001, GOLD),
                       elbow(previous, previous + RIGHT * 0.001, GOLD))
        active = VGroup(tree.edges["archaea"], tree.edges["eukarya"], *stems)

        def attach(group, alpha):
            outer = interpolate(previous, modern.pos[archaea_clade], alpha)
            inner = interpolate(previous, modern.pos[pair], alpha)
            end_archaea = interpolate(tree.pos["archaea"], modern.pos["archaea"], alpha)
            origin = interpolate(previous, modern.pos[modern.root], alpha)
            group[0].become(elbow(outer, end_archaea))
            group[1].become(elbow(inner, modern.pos["eukarya"]))
            group[2].become(elbow(origin, outer, GOLD))
            group[3].become(elbow(outer, inner, GOLD))

        self.play(UpdateFromAlphaFunc(active, attach), Transform(stage, tip_stage(modern)),
                  tree.labels["archaea"].animate.set_y(modern.pos["archaea"][1]),
                  Transform(tree.stem, modern.stem),
                  Transform(tree.edges["bacteria"], modern.edges["bacteria"]),
                  tree.nodes[tree.root].animate.move_to(modern.pos[modern.root]), run_time=1.42)
        self.remove(tree.labels["archaea"])
        self.add(modern.labels["archaea"], modern.nodes[archaea_clade], modern.nodes[pair])
        domain = heading("Archaea", INK["G"], x=-3.85, y=-0.97, size=29)
        self.play(FadeIn(domain), run_time=0.38)
        self.at("closest to Asgard", lead=0.46)
        self.play(Create(modern.edges["asgard"]), FadeIn(modern.labels["asgard"]), run_time=0.83)
        self.at("placement is debated", lead=0.50)
        p = modern.pos[pair]
        arc = Arc(radius=0.50, start_angle=0.32 * PI, angle=1.45 * PI,
                  arc_center=p, color=GOLD, stroke_width=3.2)
        arc = DashedVMobject(arc, num_dashes=10, dashed_ratio=0.52)
        uncertainty = heading("Placement debated", INK["G"], x=-3.82, y=-2.70, size=29)
        self.play(Create(arc), FadeIn(uncertainty), FadeOut(many), run_time=0.92)
        self.finish()


ANIMALS = ("annelid", "nematode", "arthropod", "velvet")
PLANTS = ("moss", "liverwort", "hornwort", "fern")


def animal_tree():
    return Tree(("annelid", ("nematode", ("arthropod", "velvet"))), ANIMALS,
                cols=(-6.03, -4.8, -3.0, -0.75, 2.14))


def plant_tree():
    # The three bryophyte branches leave a single unresolved fork.
    return Tree((("moss", "liverwort", "hornwort"), "fern"), PLANTS,
                cols=(-6.03, -4.8, -2.8, -0.75, 2.30))


class S11UnlockedAnimals(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        tree = animal_tree()
        ladder = linework(tuple(xy(x, y) for x, y in ((-5.9, -2.13), (-4.3, -2.13),
                          (-4.3, -1.28), (-2.85, -1.28), (-2.85, 0.22), (-1.47, 0.22),
                          (-1.47, 1.72), (1.83, 1.72))), GREY, width=5)
        first_tips = tuple(Group(tree.icons[k], tree.labels[k]) for k in ANIMALS[:3])
        stage = surface(4.32, 4.35, 4.30, 0.71)
        ranking = heading("Old ranking", TEXT, x=-3.04)
        rank_stage = surface(7.95, 4.76, -2.18, -0.16)
        self.add(stage, scope(), rank_stage, ranking, ladder, *first_tips)
        self.at("Gene trees broke")
        self.play(traced(ladder, BLUE, 12), rank_stage.animate.set_fill("#31475A"), run_time=2.24)
        self.at("old rankings", lead=0)
        self.play(ladder.animate.set_stroke(opacity=0.52), run_time=1.34)
        self.at("In 1997", lead=0.32)
        date = heading("1997", INK["G"], x=-4.86)
        strips = VGroup(*(tiles(letters, xy(-2.17, y), pitch=0.61, height=0.65)
                          for y, letters in zip(ROWS_Y, ("ACGUACUACCU", "ACGUAAUACCU", "ACGUAAUACCG"))))
        data_panel = surface(12.76, 4.35, 0.08, 0.71)
        gene = heading("18S ribosomal RNA", BLUE, x=-1.43, size=31)
        self.play(FadeOut(ladder), swap(ranking, date, run_time=0.68), FadeIn(gene),
                  Transform(rank_stage, data_panel),
                  LaggedStart(*(FadeIn(row, shift=RIGHT * 0.28) for row in strips), lag_ratio=0.35),
                  run_time=1.65)
        self.at("colleagues compared", lead=0.5)
        frame = column_outline(top=2.65, bottom=-1.24)
        frame.stretch_to_fit_width(0.65).set_x(strips[0][5].get_x())
        self.play(Create(frame), rank_stage.animate.set_fill("#32495E"), run_time=0.92)
        second_column = frame.copy().set_x(strips[0][8].get_x())
        self.play(swap(frame, second_column, run_time=1.59))
        frame = second_column
        self.at("They grouped roundworms", lead=0.56)
        forking = tuple(reversed(tree.edges))
        velvet = Group(tree.icons["velvet"], tree.labels["velvet"])
        self.play(FadeOut(Group(strips, gene, date, frame, rank_stage)), run_time=0.34)
        self.play(Transform(stage, tip_stage(tree)),
                  LaggedStart(Create(tree.stem), *(Create(tree.edges[key]) for key in forking),
                              FadeIn(velvet), lag_ratio=0.52),
                  FadeIn(VGroup(*tree.nodes.values())), run_time=1.90)
        self.at("with arthropods", lead=0.27)
        clade = frozenset(ANIMALS[1:])
        self.play(Create(tree.highlight(clade)), run_time=0.80)
        self.at("other molting animals", lead=0.36)
        self.play(trace_tree(tree, ("nematode", "arthropod", "velvet"), GOLD), run_time=1.25)
        self.at("not segmented")
        self.play(trace_tree(tree, ("annelid", clade), GOLD), run_time=1.22)
        self.finish()


class S12UnlockedPlantsClose(SpokenScene):
    def construct(self):
        self.camera.background_color = CANVAS
        tree = plant_tree()
        stage = tip_stage(tree)
        self.add(stage, scope(), *tree.icons.values(), *tree.labels.values())
        self.at("Plant trees shifted")
        guide = DashedLine(xy(2.14, -2.75), xy(2.14, 2.75),
                           dash_length=0.095, color="#677C93", stroke_width=2.25)
        present = heading("Present", TEXT, x=2.14, y=3.21, size=30)
        self.play(Create(guide), FadeIn(present), run_time=1.55)
        self.at("In 2019")
        date = heading("2019", INK["G"], x=-4.85)
        strips = gene_strips(-2.13, 1.28)
        self.play(FadeIn(date), LaggedStart(*(FadeIn(row, shift=LEFT * 0.7) for row in strips),
                                           lag_ratio=0.26), run_time=2.37)
        self.at("compared expressed genes")
        title = heading("Expressed genes", BLUE, x=-2.13, y=2.27, size=31)
        self.play(FadeIn(title), run_time=0.68)
        species = heading(">1,100 species", TEXT, x=-2.13, y=-1.45, size=32)
        self.at("from over", lead=0.28)
        self.play(FadeIn(species), LaggedStart(*(row.animate.shift(LEFT * 0.68) for row in strips),
                                              lag_ratio=0.22), run_time=1.54)
        self.at("Nuclear trees placed", lead=0.50)
        self.play(FadeOut(VGroup(title, species, date, strips)), run_time=0.48)
        self.play(Create(tree.stem), FadeIn(VGroup(*tree.nodes.values())),
                  LaggedStart(*(Create(p) for p in tree.edges.values()), lag_ratio=0.22), run_time=2.06)
        bryophytes = frozenset(PLANTS[:3])
        self.at("on one branch")
        shared = tree.highlight(bryophytes)
        self.play(Create(shared), run_time=1.05)
        self.at("A living moss")
        cousins = (*PLANTS[:3], "fern")
        routes = tuple(tree.highlight(key) for key in cousins)
        self.play(*(Create(p) for p in routes), tree.flash_nodes((tree.root,)), run_time=1.96)
        self.at("not their ancestor")
        self.play(trace_tree(tree, cousins, GOLD, width=13, lag_ratio=0), run_time=1.32)
        self.at("Trees map shared nodes")
        seals = [node(tree.pos[k], GOLD, radius=0.18) for k in (tree.root, bryophytes)]
        self.play(LaggedStart(*(GrowFromCenter(ring) for ring in seals), lag_ratio=0.55),
                  stage.animate.set_fill("#394637"), run_time=1.61)
        self.finish()


class S13End(EndCard):
    LINE = "Build trees from shared derived states; read relatedness at the nodes."


# ImageGen specimen plate and seeded human portrait, cropped into round WebP
# thumbnails and embedded so the film has no external artwork dependencies.
ILLUSTRATIONS = {
    'lamprey': (
        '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'
    ),
    'shark': (
        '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'
    ),
    'trout': (
        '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'
        'gQtlxwmeyGwf9QAA'
    ),
    'human': (
        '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'
        's48ZyRNc2PAbx44mmtRwAA=='
    ),
    'annelid': (
        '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'
        '4YaD2uKQOdxKDgZXRy44AAAA'
    ),
    'nematode': (
        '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'
    ),
    'arthropod': (
        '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'
    ),
    'velvet': (
        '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'
        'A9uUAAAA'
    ),
    'moss': (
        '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'
        'yrG8URoseF63LGptqPyBB4AA'
    ),
    'liverwort': (
        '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'
    ),
    'hornwort': (
        'UklGRsIKAABXRUJQVlA4WAoAAAAQAAAAbwAAbwAAQUxQSCMDAAABDrqybSuSnMysGoY/YLHJzCxXoU/oDxBLHpuKtjraEusT'
        'mCWTmdmWzGFIiFBBV2W+I7LOzfPuy4hw4Ehu29yRoU0YvZOXD7At5qOxc4rnnHf+XXdPUX00TnGUPGdINE8kuevKldUPvzhx'
        'umpmyDh8YWml94xkQIkikdx09f0v/dnMsJyhZsh4/9WbJokiBLiTftXqD1P7sTxN1ppLI2Oi/mK/epVndO98qCDPuu/bRrLT'
        'pWlhWoomyfuzyKLTAYm8fv3wJFNpaXKSGNavz1iou7OTvO7VRprNtJGQZNdl7OiMdfLM5yfTm1rjzEr6meSok+zuR46oLtU6'
        'k+nII0P7yYK8/edGpTphkoaebHeWY/pao43m0+5sJHqWWp3HGR+qojokKevbm0WeeOchleqYSR45tnacfGJqnt2bnLRW5r9j'
        'rUm1AqAlsW9h9uL295rTCoRR3J4Vy/v7zUkFQ9P7y1o+ZzioQVvqZjbtoZkvYWOuN6eawHiqWV/ihuN8YuLhmXO0sN+hUgEy'
        'yRa0Ij9wJFUhgsmGvFhoDvbJJIYZPjG3RXJrigqUUVwg5bxFsQ4VFuUbWl5s+72ummBJ86HIN4oPz04U6jRxg1DYnlNVHTKM'
        'p/bMn6HzxUkMOxh9rl858dCtn2cF36zDhw0s5sZKwZPzgvMpnQ4fUT6DggeO1BY+zI4M06kxH5xEhDAwkcwt/VxXCKANKbeM'
        'zssnjmFD5mTik4oYiOqZmNvmn4Xyo6E3m3vRg1z6iQ8poiDKmDx/TSUKknpz7vpDNQpMyclLKgqGZJ9xBWdcShrINUUcRDHj'
        'B0Ia0ZCNvsRC8nNOCIqDnVtiIZ17fsRC7O9qoELSXXejwf9/Ad6M8O4zePdRvOcE3nMQ7jmP9x6D954G+B6K954N9x0B+J2E'
        '9x2I950L9x2PV6fAq8PA1Znw6mhwdUK8OihcnRevjg1Xp8frQ8D1WfD6SHB9Mrg+IF6fE66PC9enhuvDw+kM8HQUcDoROB0M'
        'nM4HTscEp9OC06Gh6ezgdIRwOkk4HSiazhVOx4umU0bTYaPpzNF09H9H/xOA+x8EAQBWUDggeAcAANAeAJ0BKnAAcAA+aSyR'
        'RyQiIaEp1EvAgA0JQBixSqwL1Zp02fhDejHbOeYDzZvQX/jt8k9ADy7P2A+C/+/flHht3bL35+P4TOe8+44Qfh0mbuAoDu6h'
        '49GgB+e/Raz7v4J1Ywe5y8bZKUGdjKXyGfurL8QeCoKk2t476UTLOD1L1pgOv1c2Xnu5eBnx8lOiz4n6b9jIfcnFDaSeUXz8'
        'aY/r8ecSru5alQ+oT5gFDyCIpPVyvjQYLwUSIUkMggClpinuLpXYQtmqhaVMtasacooY5fMwPM2//SH5YNWMO52V9Mji/vEo'
        'a839AQZwBWnAoFi4e+T10rkiZ3dHnIONAAD+/W5MSxF3eMZaiKbI1IppqlD8fzAo5VJsHlmpv6pRSohLgh4Yqr1Kzku2EjYN'
        'H90IVN42r+K7XUcf9t4jdD7XwwF9GKpFSW/Q0nIwYEpawDHhQU8HnYVM7iZd7k7wBTSLERiqFk1cFTKlimsXF+xj2iM+zPkf'
        'kFCd0VInV3GdFxpU7+Cy/nyiRC7X8/AQReUpKOCVdwleEc8n0PwCq+DrTEviA1hNXIRmdTv+mjUnBGyeC2ZHTgmMNz0oeJNt'
        'HluUEnBnQvSwXM/2zcJXurZKrXDg7haFISatTHA0Nqv+mMqiWRbznxi3jGVsgX0iSoUhsQ/ZfsbXN/l2s1tgxKMzgzQo5tML'
        'Gw5dhsducA3mr+CY05lQGMIrBcVmfhr9MaiosJpR+i2Rq7tNLYfn1i5AUQunplp+xEM4tqxXTubG34yNlcH8Em6EEHX4RSOe'
        '2hEyRzvtAS3lrphRqRTOQxyoTt4ckpTtvbH8+i2r9P2Pux7t0J9Ank1FkAn182fmMy7YlmeWeVdzgeLa1SD9fkSs9o0PoY/o'
        'NGNY05CbWXjdmkfT/oetLc4AuFkTtg+uKFgovZmapPzEmyLhCXJctk2fcr7gFW3eFDXdZYsFsB1wCSyzvXwvIkIBS/eW+w/+'
        'z0mc1tLE2TqH1JGQt+P++k9kqsPxsrvVqe9SBugsxt+gg6qfJGPyejCnL/9TScM4IVmZA7g9ZjHr46DdklbMeHDbqMlwcbZl'
        'DjS82E/ssWtjjW1mnT78nP/oio+twoPAJdnBxrOMyD9/d4eve4Vf9I6Pu6lPrGuXEbb/4qWBU5Qq3Ln0OflYU4KmhI/JR+35'
        '09EKUlwG/KS5tAvT6aZx20hpOzyy1aZKSwlc8e46k1dnu/2icnbPjPid7fMEnCbt+bxlm5dJZ2aUdf1bIQ48kgjHePjrk8+W'
        'wBvLMwrENDHvb8SH6y/M+1UIWPjaUs8Sm83P/b0UjUOK19SbF+IjqanlaJhtcpxqqPgSNngxXH/JN8DdRj5DVRWyE3h2IaE8'
        '9o0zVzVkvtyD/+k5VtE7JmjxiekvFx8IaOgYlUjcw3vwlO19xu9Pq8oTc6HYCDpBHC20J3jlkLuL2Kb3Bwv9ejmECw5gJWj1'
        '2XHk0IhyQq/jnkcq/wuc+tiekjkYW8eCq+//KImEXZUlamjGfU5jBldyhcb+xGfxhIb2E7JZoYIsiewGSzSZiVPD4xVK9uIe'
        'hTWLV0ZHy3F2nlG+5uSI3eBzjj1itBIw2Pz/nz/BunOI1tslwcqgJwJ6+79cYPXoiy0bV7f3FnXzDdIjpUVkmCjOFSKg9b/8'
        'Y594srzj032QlYX68/Suk85N2GvFbMQc0hL8l242QZo+cNZrA2XHR2Wrz0N9FXmL0vMoImaA+7kdqnNbom1ymvM72eMGLne9'
        'QlRVsneiIqrp15GHC9UOWcxISzj62RB+xpvOGFUHPjaR0nEUytdzN/XImRugn8c+ePw4f0X78HqMF0v17I9QL/oh8VxKsAQo'
        'cRqR4Wuj/xDVvkVS7s0toJnzAPdV87jZBnYF3Pb7SREgtWHpVvqa1GWyNoQ7TO7IYI3Rdjwg8KpXCdvV7+bA5lwPO3DWCAHu'
        'UXX2QmPdAQndvBt0xXfM30gr883/yrol6+i0H76TZ2ubD0GZRAJUvtaC2eNSlBUs3aVrzNVlBHqu6IeuPCcnEeT5FDnwqHSe'
        'p3kEIE12SsarXtB3z2yv0pc3aheX2s/v7G+W+oFyO+H0uhER3FrP6bR0+bhmME7CsgqxsKtdSCEDPPHuD5Spy/8gI1BTo/71'
        'oeik365ypA51Gj0Ri817TzwFRVzuZzFyIHL4K8ze2mrP/tyoH7kN9/Fmqg0QzRbR18ahmVP9JWM7socJaB45uvnnfG/82Upn'
        'cJ8px4S3SCvMcfsbKzbl3f8NxazqFrtHGsQKERroBWOzd7aBv0hCLQszNLwR1iOueXUCyNCzTk8iJ1yT9K70aWx5FXD2AdQE'
        'XzF2JVn62RFZSRkqSj76lX/8hJwmxj7V32h3YBwanjxmvfTLVkD7T1mr+Do2/k/1PcnnVP3nYcIuXw8m9/TfFNSraRjDwd//'
        'SKk2SSHL6HERd41s2EFA1Z2juDWS//w6Fj97/4jn6I5BLmVMX/735FDZqB/TAxAVuD9wlDq1rVuQICVboXX9y1ca80j2MZGO'
        'fbvwMmzZAAtF4bEW85ueCg1IR7KJBWHaAAA='
    ),
    'fern': (
        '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'
        'XBARwAAA'
    ),
    'fin': (
        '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'
    ),
    'blood': (
        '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'
    ),
    'leaf': (
        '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'
        'YSzuqTX7teRReiR0rogAAA=='
    ),
    'fossil': (
        'UklGRjQMAABXRUJQVlA4WAoAAAAQAAAAbwAAbwAAQUxQSCMDAAABDrqybSuSnMysGoY/YLHJzCxXoU/oDxBLHpuKtjraEusT'
        'mCWTmdmWzGFIiFBBV2W+I7LOzfPuy4hw4Ehu29yRoU0YvZOXD7At5qOxc4rnnHf+XXdPUX00TnGUPGdINE8kuevKldUPvzhx'
        'umpmyDh8YWml94xkQIkikdx09f0v/dnMsJyhZsh4/9WbJokiBLiTftXqD1P7sTxN1ppLI2Oi/mK/epVndO98qCDPuu/bRrLT'
        'pWlhWoomyfuzyKLTAYm8fv3wJFNpaXKSGNavz1iou7OTvO7VRprNtJGQZNdl7OiMdfLM5yfTm1rjzEr6meSok+zuR46oLtU6'
        'k+nII0P7yYK8/edGpTphkoaebHeWY/pao43m0+5sJHqWWp3HGR+qojokKevbm0WeeOchleqYSR45tnacfGJqnt2bnLRW5r9j'
        'rUm1AqAlsW9h9uL295rTCoRR3J4Vy/v7zUkFQ9P7y1o+ZzioQVvqZjbtoZkvYWOuN6eawHiqWV/ihuN8YuLhmXO0sN+hUgEy'
        'yRa0Ij9wJFUhgsmGvFhoDvbJJIYZPjG3RXJrigqUUVwg5bxFsQ4VFuUbWl5s+72ummBJ86HIN4oPz04U6jRxg1DYnlNVHTKM'
        'p/bMn6HzxUkMOxh9rl858dCtn2cF36zDhw0s5sZKwZPzgvMpnQ4fUT6DggeO1BY+zI4M06kxH5xEhDAwkcwt/VxXCKANKbeM'
        'zssnjmFD5mTik4oYiOqZmNvmn4Xyo6E3m3vRg1z6iQ8poiDKmDx/TSUKknpz7vpDNQpMyclLKgqGZJ9xBWdcShrINUUcRDHj'
        'B0Ia0ZCNvsRC8nNOCIqDnVtiIZ17fsRC7O9qoELSXXejwf9/Ad6M8O4zePdRvOcE3nMQ7jmP9x6D954G+B6K954N9x0B+J2E'
        '9x2I950L9x2PV6fAq8PA1Znw6mhwdUK8OihcnRevjg1Xp8frQ8D1WfD6SHB9Mrg+IF6fE66PC9enhuvDw+kM8HQUcDoROB0M'
        'nM4HTscEp9OC06Gh6ezgdIRwOkk4HSiazhVOx4umU0bTYaPpzNF09H9H/xOA+x8EAQBWUDgg6ggAADAjAJ0BKnAAcAA+aSqQ'
        'RqQiIaEtttsggA0JYghwAW86brd9YqiR5cfi2l6INtx5i/2A9ZX0kf7f0gOon3kX+6YCrty+ID2tKlpn3weAFhP1leweYFAW'
        'Km1ADxcs9b117AvS/QhIMID8IlLgkgHdNmAo0RkFuimzmq26A+IPsTD++CpGAMSmZchE0LayKA6RC9yLqpHckOGXoZ6YIDHV'
        'kpFF46fO47uNcxd+8Z3IdaGR9OuuaiON8aUU9l23mVBebyAFeghZdgL+HiCU4jFqTsARn66KOt2W637HLZ2bLfz5BiyEOWab'
        'XVf8aPE4wrcB5aKRPiyRWpWgMPE6e1KZmH35rwo/VUHGKWypoY6Lh8dqD7YPQmu6411rh+q81B8ua1xwAP7f6ByWE6YLjZ8d'
        'ZmoLf7pTbSNkNQ7cabL6bjuYPXv2I5q3B60M6xoKV82FqKqI3RUO+fsQl9PEMuImV7lJ4awCYr5TfMkGJbfWTOxoGOJpciaq'
        'CO3PDS1npwF3Ldnt53j9l3Py6hPzRIpZFf/xenxKkUYs8V464AnQ8h25+GKF5qJmO0NEL1GCFOrTWmeQiDxI9FLKbzCryPnp'
        'tGO6z5JGQYqt3Ndq+J3qlxv4Y9bO96UO2plntaO0/L3qwds/DmpFGm2wzU+2gubG9OdS4w9lpzSTLL8onHhi39w3jd7yF74A'
        '2SEFG2SIybDy4pSGWeFrzpI3q7anJu48mYvUd2dBTABUY8ggUMeCFi99oTcXqYLSnnuKYNUU98Zw8HXNwqBmw00jQTiCUsrn'
        'h4LPtpgWdbeg9dZVLYHABEQVSnZ15nr22VggIkV0acNI8lXTtvGYLmo5o6NUfu/4rIx8C9HcrwgBJQVA7nGxkEesmnG+vKQ1'
        'H08zhPybN/OKRQXy1xFP5Kzkl1qF3isnFmOahyHH1i64bt+24kW7zB8v1qSecVZXj73jzQ56eg1AHmLO29cUFkod3Xloc4Zp'
        '7FKzTv9j2YHGaucgbFdPgp3uv5DY3AIPvTKdYp5cSJV6fAFOOcrabc+NVW8L5MSiW+uE2YWH/+ADtweUKesGWG8c+pdqCkP8'
        'XUaGHwjl/VK4G7/HIhCtLwIFiNt5K8xD4EMtLQM37UMpsVk7sT2z8JaFMzdZ8ez8E+ZqXzqHzYfl8mcpreMiNmOzmXbdM/Nv'
        'ckgNxnYLX1lSaenbRFM5q2v7kRzfKIsudifYr47DzEFP+kIk7bz0RgzfpXyG1PLuESfZn5O7AsVxVXYVeXhuEKk8D3eczv/R'
        'Rzx8smcRMzYIEFttjWC4+9YKg8XLAmNzE26jnhbcrKAXjlxSaLOxumut6JptOx7A5Ez1F38fKjaPx7eb5ay3uFX15N4VFd/9'
        'R3+LmkjMOZyD06NZ/bDQa+ITLQjL03JOxjOzOv32Fx48mYKLVNAZuKr1HoUoYTL0Q6KBaOJ/NFv9OYRT8rh87Zp4Ffgh2/3g'
        'wq2l+MjAXnijMLagvLQoE+eGYmC+tuFS/uDyFY7bSKmB4YNcIXJtrdX6UvEEufWDhU3++ygvb12Nm3BlDiCY41CPB2PQv/ip'
        '7tOPv51+e4bv0+TBOunJ5Iv2Z+SjwBHgFQolhIqqokEhlC290d3wQFHZ5F0zdC7guwD5y8Gt3JRD8YJjC4yVU0JK+wQqkm/1'
        'x9L2c6qGef/leVdGRUarEX8BkeneIyZ+71r/1POnCLbn4jC0cSf0KpUG6muT4qLMOKlDZeL8rWzmqUQyyCr9sNbxz3Sbj+Yb'
        'h2evDqOJCDNUsBRE6m/AmvD9MYdy83iHyngB18dflBz+ORCd+m8V0i1f1Xrw0r7KGLhebVXKOxsWw2W0sTpFk1EHoYutRsow'
        '2AQ5YldX3Ewq3yjadcEagf6VrDKmL6z7u15EkcQMadKUs5lxn4OEU2aDFRltdloI9gV03kjxZuy36mSpGTyWYmeqmgOkHRqc'
        'C0tQivyBeQlZ5PTWN43VepAyi/8g/YBvICozKVrWaYxUvroTQ7wo6dnSycRMNGmz44MBH+eW5Vy3u8mRQsBJh3H7PI74p9av'
        '7JdpEwILsoNE0nE8F0RK+NHV58AtjbG0yYyUDJ+PqxQl/Z4/UNhu0i3WgWR6iELGoNxklWzMK/9zrqZlO525aFVmO2aCcow+'
        'siy5o33yFI0yG5V3HEWKU0X6dubPwDu7hYWB4ya/mqHu0gBzlxfbEPg+sZwDftX2jy69a/fLh5pBcUrBs50OizEFNsesGLbp'
        'JJLYd5GNy5HgnKqdZDZ3o29+LFmD5QXFr31Syn5QWlvFEJ1nrydtrpEWGhxNYfOXhImBWgJ6HGhVl3E/i4dXIhtB+r4WoS/m'
        'cThj2SsD26VLDrPVerdwaIsnJczVHR9DZeMz9uzHGAQguMG84xMKPmSJ2qV9P0/jLp4fDUrsHJbfGXKN64SHf6SkxfaAUMge'
        'pgfBrsFRrGlznrmNQ/I0cHtqAtxJMMw9rriAfWWYqAHqmnyD/WJCtXv9VZY9X76FwC0dFXuSwZLxPBqsFOveTSGOWofx3AbM'
        'BpX2t0TmN6sxIMUeJaI4nfXAFfwUuNVCY4W/GHDegxz2ilQbxvhpIzGnY72Xw8Dz2xhL0/knPj7koshjwUhqR/LsMfV1XyTD'
        '+0CUPds/xHOU9KmEpJEeFad8I8gS69RxFVcoyANZ1o0n1H84RYvaLaUO3TmYDo58RkrX/5VgFhZuRxOGH3ct+fotrwpLqrSc'
        'jEDYh9LQHwnCaFtKrWl7iX10/3Z4yAORbfsvDynfMsWjRBFeia4BR/Ms2o58TPZMxkZLNEXDNJD86lB72jRz1BskWCNnghKq'
        'BEayoQhA9wTVOIQbJprCdsQVXpVnJLDwOvulzLexXZnux3T/V4qoYfcRvTAmKPjE7lgo+TmgiYHOkGXd+dRKdXHIc84C7wo+'
        'uswklXLJyd+CaUEGClixCcIJhiB9700PPtqQ6bRej1baPlDVCiHh9Eseh+TLwDA07+yNwxgKPFLgxK7oBhE8g7r8Ps2eMgHw'
        'CWu3s/n0SuGAkeyCMBYaHD5RbZSyczqh6ERzWrJ11LnLfAAA'
    ),
}
