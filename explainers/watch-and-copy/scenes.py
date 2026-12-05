"""Watch and Copy, a schematic tabletop demonstration.

COLOR MAP: red, blue, gold, green, purple and teal identify the six matching
blocks. Amber is the opaque divider. Cream is paper, white is sound and the
stopwatch. Gold, teal, green and orange identify attention, memory, building,
and wanting to try. The example checks use green and muted red.
"""
from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
AMBER = "#E0A75D"
ORANGE = "#F2995C"
CREAM = "#FBEDD3"
SURFACE = "#55443C"
MAT = "#342F35"
INK = "#28212A"
SKIN = "#E8AF86"
COLORS = (RED, BLUE, GOLD, GREEN, PURPLE, TEAL)
MODEL_X, CHILD_X = -4.12, 0.42
CLOCK_AT = (5.10, 1.82, 0)
WRONG = "#E8958C"

# Each entry gives the centre of one coloured block and whether it stands upright.
# The staging rows leave the front of the mat clear for the tower base.
LOOSE = ((-1.14, -.77, False), (0, -.66, True), (1.14, -.77, False),
         (-1.10, .30, False), (0, .91, False), (1.10, .30, False))
A = ((0, -1.55, False), (-.40, -.85, True), (.40, -.85, True),
     (.17, -.15, False), (.17, .25, False), (.17, .65, False))
B = ((-.66, -1.55, False), (.66, -1.55, False), (-.43, -.85, True),
     (.43, -.85, True), (0, -.15, False), (0, .25, False))
C = ((0, -1.55, False), (0, -.85, True), (-.89, -1.23, True),
     (.89, -1.23, True), (0, -.15, False), (0, .25, False))
D = ((-.59, -1.55, False), (.59, -1.55, False), (-.59, -1.15, False),
     (.59, -1.15, False), (0, -.75, False), (0, -.05, True))
E = ((0, -1.55, False), (-.85, -1.23, True), (.85, -1.23, True),
     (0, -1.15, False), (0, -.75, False), (0, -.35, False))
SAMPLE = (A[0], (-.40, -1.15, False), *A[2:])

def xy(x, y):
    return np.array([x, y, 0.0])


def panel(w, h, color, at=ORIGIN, radius=.12, **kwargs):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            fill_color=color, fill_opacity=1, **kwargs).move_to(at)


def slab(points, color):
    return Polygon(*(xy(x, y) for x, y in points), stroke_width=0,
                   fill_color=color, fill_opacity=1)


def shade(color, amount):
    return interpolate_color(ManimColor(color), ManimColor(INK), amount)


def block(index, upright=False, color=None):
    """A rounded front with a bevel projected up and to the right."""
    color = COLORS[index] if color is None else color
    w, h = (.43, 1.01) if upright else (1.11, .40)
    depth = xy(.11, .115)
    back = panel(w, h, shade(color, .34), depth, radius=.085, stroke_width=0)
    top = slab([(-w / 2 + .08, h / 2), (w / 2 - .06, h / 2),
                (w / 2 + .05, h / 2 + .116), (-w / 2 + .19, h / 2 + .116)],
               interpolate_color(ManimColor(color), ManimColor(CREAM), .31))
    face = panel(w, h, color, radius=.085, stroke_color=shade(color, .17), stroke_width=1.2)
    return VGroup(back, top, face)


def piece(index, spec, center, scale=1, color=None):
    x, y, upright = spec
    return block(index, upright, color).scale(scale).move_to(center + xy(x, y) * scale)


def pieces(layout, x, indices=range(6)):
    return VGroup(*(piece(i, layout[i], xy(x, 0)) for i in indices))


def tabletop(zones=True, tag=True):
    """The camera and the stations stay fixed whenever the table carries across a cut."""
    apron = slab([(-6.60, -2.63), (6.60, -2.63), (6.50, -3.03),
                  (-6.50, -3.03)], "#352A2C")
    top = slab([(-5.96, 2.60), (5.96, 2.60), (6.60, -2.63), (-6.60, -2.63)], SURFACE)
    rim = Line(xy(-6.51, -2.63), xy(6.51, -2.63), color="#94745C", stroke_width=3)
    back_rim = Line(xy(-5.93, 2.56), xy(5.93, 2.56), color="#786351", stroke_width=2)
    stage = VGroup(apron, top, rim, back_rim)
    if zones:
        for x in (MODEL_X, CHILD_X):
            mat = slab([(x - 1.67, 1.27), (x + 1.67, 1.27),
                        (x + 1.89, -1.99), (x - 1.89, -1.99)], MAT)
            rule = Line(xy(x - 1.76, -1.93), xy(x + 1.76, -1.93),
                        color="#6A5855", stroke_width=2.5)
            stage.add(mat, rule)
    if tag:
        stage.add(scope_tag(size=28, color=TEXT))
    return stage


def divider(closed=True, child_side=False):
    """The cardboard screen hides the model's tray in this cutaway view."""
    x = MODEL_X
    foot = slab([(x - 1.91, -1.68), (x + 1.93, -1.68),
                 (x + 2.06, -1.85), (x - 1.78, -1.85)], "#986540")
    side = slab([(x + 1.84, -1.67), (x + 2.02, -1.54),
                 (x + 2.02, 1.39), (x + 1.84, 1.27)], "#A66F43")
    face = panel(3.76, 2.97, AMBER, xy(x, -.18), radius=.065,
                 stroke_color="#B87F4C", stroke_width=1.5)
    fold = Line(xy(x - 1.64, -.99), xy(x - 1.64, .82),
                color="#BE8854", stroke_width=3.5)
    lip = Line(xy(x - 1.47, -.96), xy(x + 1.54, -.96),
               color="#C38D54", stroke_width=2.5)
    screen = VGroup(foot, side, face, fold, lip)
    if not closed:
        screen.stretch(.12, 0).move_to(xy(-1.84, -.18))
    elif child_side:
        screen.stretch(.90, 0).shift(RIGHT * (CHILD_X - MODEL_X))
    return screen.set_z_index(8)


def heading(text, color=TEXT):
    return T(text, 34, color, weight=BOLD).move_to(xy(-6.05, 3.25), aligned_edge=LEFT)


def station_label(text, x, color=TEXT, y=1.94):
    return T(text, 30, color, weight=BOLD).move_to(xy(x, y))


def badge(text, color, x, y):
    marker = boxed_label(text, color, size=29, pad=.19, fill_opacity=.18)
    marker.label.set_color(TEXT)
    return marker.move_to(xy(x, y))


def hand(at, cuff=BLUE, from_left=True, scale=1):
    """Side-on diagram of a hand with one finger reaching for the block."""
    sleeve = panel(.68, .37, cuff, xy(-.66, .03), radius=.10, stroke_width=0)
    palm = panel(.58, .40, SKIN, xy(-.14, 0), radius=.10, stroke_width=0)
    finger = panel(.51, .15, SKIN, xy(.28, -.045), radius=.07, stroke_width=0)
    thumb = panel(.28, .15, SKIN, xy(.02, -.215), radius=.07, stroke_width=0).rotate(-.48)
    g = VGroup(sleeve, palm, finger, thumb)
    if not from_left:
        g.flip(UP)
    return g.scale(scale).move_to(at).set_z_index(12)


def sound(at, count=3):
    return VGroup(*(Arc(radius=.21 + .20 * i, start_angle=-.90, angle=1.8,
                        arc_center=at, color=TEXT, stroke_width=4)
                    for i in range(count))).set_z_index(14)


def eye(color=GOLD, width=1.2):
    left, right = LEFT * width / 2, RIGHT * width / 2
    outline = VGroup(ArcBetweenPoints(left, right, angle=-1.30),
                     ArcBetweenPoints(right, left, angle=-1.30)).set_stroke(color, 4)
    pupil = Dot(radius=width * .125, color=color)
    return VGroup(outline, pupil)


def watching_eyes():
    eyes = VGroup(eye(width=.60), eye(width=.60)).arrange(RIGHT, buff=.11)
    for outline, pupil in eyes:
        pupil.shift(LEFT * .08 + UP * .045)
    return eyes.move_to(xy(CHILD_X, -2.28))


def timer_face(tracker=None, at=CLOCK_AT, radius=.56):
    """A stopwatch with the sweep and hand driven by the same elapsed fraction."""
    at = np.array(at)
    rim = Circle(radius=radius, stroke_color=TEXT, stroke_width=3.5,
                 fill_color=MAT, fill_opacity=1).move_to(at)
    crown = panel(.34 * radius, .16 * radius, TEXT, at + UP * (radius + .055),
                  radius=.035, stroke_width=0)
    marks = VGroup()
    for i in range(12):
        direction = rotate_vector(UP, -i * TAU / 12)
        marks.add(Line(at + direction * radius * .76, at + direction * radius * .89,
                       color=GREY, stroke_width=2.2))
    face = VGroup(crown, rim, marks)
    def needle():
        angle = 0 if tracker is None else tracker.get_value() * TAU
        return Line(at, at + rotate_vector(UP, -angle) * radius * .70,
                    color=TEXT, stroke_width=3.5)
    if tracker is None:
        face.add(needle())
    else:
        def sweep():
            return Arc(radius=radius * .95, start_angle=PI / 2,
                       angle=-max(.001, tracker.get_value() * TAU), arc_center=at,
                       stroke_color=GOLD, stroke_width=5.0)
        face.add(always_redraw(sweep), always_redraw(needle))
    return face.add(Dot(at, radius=.052, color=TEXT))


def sheet(active=None, unknown=True):
    """The observation sheet has a fixed grid and never displays example results."""
    center = 4.50
    left, right = 2.54, 6.44
    columns = (2.99, 4.48, 6.00)
    board = panel(4.30, 3.90, "#262933", xy(center, -.68), radius=.16,
                  stroke_color="#827361", stroke_width=2).set_z_index(1)
    labels = VGroup(*(T(s, 24, CREAM, weight=BOLD).move_to(xy(x, .81))
                      for s, x in zip(("Round", "Matches", "Build\ntime"), columns)))
    rule = Line(xy(left, .33), xy(right, .33), color="#827361", stroke_width=2)
    rows = Ledger([(str(i), "?" if unknown else " ", TEXT) for i in range(1, 6)],
                  top_left=(columns[0], .08), row_h=.46, key_w=1.49, width=3.33, size=28)
    highlights = []
    for i, row in enumerate(rows.rows):
        y = .08 - i * .46
        row[0].move_to(xy(columns[0], y))
        row[1].move_to(xy(columns[1], y))
        if unknown:
            row.add(T("?", 28, TEXT).move_to(xy(columns[2], y)))
        row.add(Line(xy(left, y - .225), xy(right, y - .225),
                     color="#49444B", stroke_width=1.5))
        highlights.append(panel(right - left, .35, "#514638", xy(center, y),
                                radius=.07, stroke_width=0).set_z_index(2))
    note = T("Note", 28, CREAM, weight=BOLD).move_to(xy(3.18, -2.28))
    write_line = Line(xy(3.78, -2.40), xy(right, -2.40), color="#827361", stroke_width=2)
    details = VGroup(labels, rule, *rows.rows, note, write_line).set_z_index(3)
    for i, highlight in enumerate(highlights):
        highlight.set_fill(opacity=float(i == active))
    return VGroup(board, VGroup(*highlights), details), highlights


def place_pieces(scene, blocks, layout, x, seconds, from_left=True, cuff=BLUE):
    """Show each block travelling with the hand to its landing spot."""
    if not blocks:
        return
    for i, mob in blocks:
        dest = piece(i, layout[i], xy(x, 0))
        delta = LEFT if from_left else RIGHT
        grip = hand(mob.get_center() + delta * .57 + UP * .10, cuff,
                    from_left, scale=.73)
        grip_target = dest.get_center() + delta * .57 + UP * .10
        lift = UP * .40
        pace = seconds / len(blocks)
        scene.add(grip)
        scene.play(mob.animate.shift(lift), grip.animate.shift(lift), run_time=pace * .22)
        scene.play(Transform(mob, dest), grip.animate.move_to(grip_target), run_time=pace * .61)
        scene.play(FadeOut(grip, shift=delta * .18), run_time=pace * .17)


def knit_icon():
    left = Ellipse(width=.76, height=.34, color=CREAM, stroke_width=6)
    left.rotate(-.43).shift(LEFT * .32 + UP * .11)
    right = left.copy().flip(UP).shift(RIGHT * .64)
    tails = VGroup(ArcBetweenPoints(xy(-.05, .03), xy(-.40, -.52), angle=-.9),
                   ArcBetweenPoints(xy(.05, .03), xy(.45, -.48), angle=.9))
    return VGroup(left, right, tails.set_stroke(CREAM, 6), Dot(radius=.11, color=CREAM))


def paper_plane():
    shape = slab([(-.67, .09), (.79, .51), (.27, -.56), (-.04, -.13)], CREAM)
    fold = slab([(-.13, -.09), (.79, .51), (-.04, -.13), (-.15, -.39)], "#C9AC85")
    return VGroup(shape, fold)


def outline_piece(mob, color):
    return SurroundingRectangle(mob, buff=.08, corner_radius=.15, color=color,
                                stroke_width=3.5).set_z_index(11)


DESIGNS = (A, B, C, D)
QUESTION = "Same tower: clearer or blurred?"
CARD_X = (-3.00, -.78, 1.44, 3.66)
UPPER_SKETCH_Y, LOWER_SKETCH_Y = 1.22, -.62
OPTIONS_AT = -1.98


def sketch(layout, at, label=None, wide=False):
    w = 2.00 if wide else 1.78
    paper = panel(w, 1.62, CREAM, radius=.11, stroke_width=0)
    drawing = VGroup()
    if layout is not None:
        offset = xy(0, .39 if label else .16)
        drawing.add(*(piece(i, spec, offset, .32 if label else .37, "#514653")
                      for i, spec in enumerate(layout)))
    g = VGroup(paper, drawing)
    if label:
        g.add(T(label, 28, INK, weight=BOLD).move_to(DOWN * .55))
    return g.move_to(at)


def sketch_rows():
    upper = VGroup(*(sketch(A, xy(x, UPPER_SKETCH_Y)) for x in CARD_X))
    lower = VGroup(*(sketch(layout, xy(x, LOWER_SKETCH_Y), letter)
                     for x, layout, letter in zip(CARD_X, DESIGNS, "ABCD")))
    return upper, lower


def predict_card():
    card = question_card(QUESTION, ["○  Clearer", "○  Blurred"], y=3.22,
                         color=CREAM, size=36, chip_size=30)
    for option in card.chips:
        option[0].stretch_to_fit_width(2.84)
    card.chips.arrange(RIGHT, buff=.39).move_to(xy(.22, OPTIONS_AT))
    return card


def sketch_labels():
    return VGroup(T("Same\ntower", 29, CREAM).move_to(xy(-5.10, UPPER_SKETCH_Y)),
                  T("Fresh\ndesigns", 29, CREAM).move_to(xy(-5.10, LOWER_SKETCH_Y)))


def predict_world():
    return VGroup(tabletop(zones=False), *sketch_rows(), sketch_labels())


def focus_icon():
    return eye(width=1.34)


def memory_icon():
    bubble = RoundedRectangle(width=1.28, height=.95, corner_radius=.44,
                             color=TEAL, stroke_width=3.8)
    thought = VGroup(bubble, Circle(radius=.09, color=TEAL, stroke_width=2.4).move_to(xy(-.46, -.50)),
                     Dot(xy(-.64, -.65), radius=.052, color=TEAL))
    recalled = VGroup(*(piece(i, spec, UP * .30, .30, TEAL) for i, spec in enumerate(E)))
    return VGroup(thought, recalled)


def build_icon():
    reach = hand(xy(-.29, .22), cuff=GREEN, scale=.69)
    b = block(3).scale(.61).move_to(xy(.22, -.28))
    return VGroup(reach, b).set_z_index(12)


def try_icon():
    star = Star(n=5, outer_radius=.43, inner_radius=.21, color=ORANGE,
                fill_color=ORANGE, fill_opacity=.86, stroke_width=2)
    tip = Arrow(xy(-.59, -.31), xy(.60, -.31), buff=0, color=ORANGE,
                stroke_width=4, max_tip_length_to_length_ratio=.21)
    return VGroup(star.shift(UP * .18), tip)


def learning_parts():
    """Keep the four parts in the same places when the closing scene recalls them."""
    icons = (focus_icon(), memory_icon(), build_icon(), try_icon())
    specs = (("1. Attention", GOLD, -4.95, .73, -.10), ("2. Memory", TEAL, -3.20, .73, -.10),
             ("3. Build it", GREEN, -4.95, -.84, -1.62), ("4. Want to try", ORANGE, -3.20, -.84, -1.62))
    groups = []
    for icon, (name, color, x, icon_y, label_y) in zip(icons, specs):
        icon.scale(.85).move_to(xy(x, icon_y))
        label = T(name, 24, color, font="Avenir Next Condensed", weight=MEDIUM).move_to(xy(x, label_y))
        groups.append(VGroup(icon, label))
    return groups




def build(scene, blocks, layout, x, seconds, indices=range(6)):
    """Move pieces from their loose positions to the illustrated design."""
    scene.play(
        LaggedStart(*(Transform(blocks[i], piece(i, layout[i], xy(x, 0)), path_arc=.28)
                      for i in indices), lag_ratio=.46),
        run_time=seconds,
    )


def reset_sets(scene, model, child, seconds):
    scene.play(*(Transform(b, piece(i, LOOSE[i], xy(x, 0)))
                 for blocks, x in ((model, MODEL_X), (child, CHILD_X))
                 for i, b in enumerate(blocks)), run_time=seconds)


def round_labels(n, method, letter=None):
    title = heading(f"Round {n}  ·  {method}")
    design = station_label(f"Design {letter}", MODEL_X, CREAM) if letter else None
    return title, design


def illuminate(scene, row):
    scene.play(row.animate.set_fill(opacity=1), run_time=.35)


class S00Hook(SpokenScene):
    def construct(self):
        model = pieces(A, MODEL_X)
        model[5].become(piece(5, LOOSE[5], xy(MODEL_X, 0)))
        child = pieces(LOOSE, CHILD_X)
        screen = divider()
        query = T("?", 65, CREAM).move_to(xy(4.22, -.47))
        self.add(tabletop(), model, child, screen, query)
        self.at("Can watching")
        self.play(Transform(screen, divider(False)), run_time=.83)
        self.at("spoken clues")
        waves = sound(xy(-2.55, .62), count=4)
        self.play(Transform(screen, divider()), run_time=.32)
        self.play(LaggedStart(*(Create(w) for w in waves), lag_ratio=.33), run_time=.46)
        self.play(waves.animate.shift(RIGHT * 1.05), run_time=.42)
        self.at("copying a six")
        self.play(FadeOut(waves), Transform(screen, divider(False)), run_time=.39)
        place_pieces(self, [(5, model[5])], A, MODEL_X, 1.27, from_left=False)
        self.play(Transform(screen, divider()), FadeOut(query), run_time=.47)

        self.at("tie a shoe", lead=.42)
        shoe = knit_icon().move_to(xy(4.75, .54))
        self.play(Create(shoe), run_time=.91)
        self.at("fold a paper", lead=.45)
        plane = paper_plane().move_to(xy(4.74, -.83))
        self.play(DrawBorderThenFill(plane), run_time=.87)
        self.at("by watching")
        self.play(FadeOut(shoe, target_position=child[2].get_center()),
                  FadeOut(plane, target_position=child[5].get_center()), run_time=1.20)

        self.at("Two matching")
        self.play(Transform(screen, divider(False)), run_time=.57)
        self.play(Indicate(model, color=CREAM, scale_factor=1),
                  Indicate(child, color=CREAM, scale_factor=1), run_time=.91)
        self.at("a divider")
        self.play(Transform(screen, divider()), run_time=.78)
        self.at("a timer")
        self.play(FadeIn(timer_face(), shift=LEFT * .69), run_time=1.12)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Watch and Copy"
    TITLE = "Watch and Copy: How Watching Teaches Steps"

    def construct(self):
        title = T(self.TITLE, 43, CREAM, font=TITLE_FONT)
        fit(title, max_w=11.45)
        backing = panel(title.width + .53, .92, "#28232B", xy(0, 3.20), radius=.17,
                        stroke_color=AMBER, stroke_width=2)
        title.move_to(backing)
        progress = ValueTracker(0)
        self.add(tabletop(), pieces(A, MODEL_X), pieces(LOOSE, CHILD_X), divider(),
                 timer_face(progress), backing, title)
        self.play(progress.animate.set_value(.12), rate_func=linear, run_time=self.narration_s)


class S02Terms(SpokenScene):
    def construct(self):
        model, child = pieces(LOOSE, MODEL_X), pieces(LOOSE, CHILD_X)
        screen, clock, eyes = divider(), timer_face(), watching_eyes()
        self.add(tabletop(), model, child, screen, clock)
        self.at("Learning an action")
        self.play(Transform(screen, divider(False)), FadeOut(clock), FadeIn(eyes), run_time=.52)
        place_pieces(self, list(enumerate(model[:2])), A, MODEL_X, 2.15, from_left=False)
        self.at("observational learning")
        term = heading("Observational learning")
        self.play(FadeIn(term), run_time=.58)

        self.at("a model")
        definition = badge("Model: person showing steps", TEAL, -2.75, 1.91)
        self.play(FadeIn(definition), run_time=.55)
        self.at("person showing the action")
        self.play(Indicate(model[1], color=CREAM, scale_factor=1), run_time=.93)
        self.at("a coach showing")
        pivot = xy(3.72, -1.33)
        grip = panel(1.35, .25, "#BD9374", radius=.10, stroke_width=0)
        barrel = panel(1.78, .45, CREAM, RIGHT * 1.10, radius=.21, stroke_width=0)
        bat = VGroup(grip, barrel).shift(pivot).rotate(1.25, about_point=pivot)
        swing = Arc(radius=2.04, start_angle=1.25, angle=-1.24, arc_center=pivot,
                    color=ORANGE, stroke_width=7)
        self.play(FadeIn(bat, shift=UP * .42), run_time=.36)
        self.play(Rotate(bat, angle=-1.25, about_point=pivot),
                  Create(swing),
                  run_time=1.60)

        self.at("In live builds")
        role = badge("Model", TEAL, MODEL_X, 1.91)
        self.play(FadeOut(VGroup(bat, swing)), swap(definition, role, .69), run_time=.69)
        self.at("you act as the")
        self.play(Indicate(role.box, color=CREAM, scale_factor=1), run_time=.63)
        self.at("switch roles")
        path = ArcBetweenPoints(role.get_center(), xy(CHILD_X, 1.91), angle=-.43)
        arrow = CurvedArrow(xy(-3.11, 1.60), xy(-.88, 1.60), angle=.45,
                            color=TEAL, stroke_width=3).set_z_index(10)
        self.play(Create(arrow), run_time=.22)
        self.play(MoveAlongPath(role, path), run_time=.64)
        self.play(FadeOut(arrow), MoveAlongPath(role, path.copy().reverse_points()), run_time=.37)
        self.finish()


class S03Scoring(SpokenScene):
    def construct(self):
        model, child = pieces(A, MODEL_X), pieces(LOOSE, CHILD_X)
        progress = ValueTracker(0)
        clock = timer_face(progress)
        screen = divider()
        self.add(tabletop(), model, screen)
        self.at("Place one matching")
        self.play(LaggedStart(*(FadeIn(b, shift=UP * .30) for b in child), lag_ratio=.28),
                  run_time=2.55)
        self.at("standing divider")
        self.play(Indicate(screen, color=CREAM, scale_factor=1), run_time=1.13)
        self.at("Start the timer")
        self.play(FadeIn(clock), run_time=.44)
        reach = hand(child[0].get_center() + RIGHT * 1.27, cuff=GOLD, from_left=False, scale=.75)
        self.play(FadeIn(reach, shift=LEFT * .12), run_time=.42)
        self.at("touches the first")
        self.play(reach.animate.shift(LEFT * .70), run_time=.33)
        self.play(FadeOut(reach),
                  LaggedStart(*(Transform(b, piece(i, SAMPLE[i], xy(CHILD_X, 0)), path_arc=.22)
                                for i, b in enumerate(child)), lag_ratio=.39),
                  progress.animate(rate_func=linear).set_value(.74), run_time=2.62)
        self.at("finishes", lead=0)
        self.play(Transform(screen, divider(False), path_arc=-.38), run_time=1.16)
        self.at("Count how many")
        red = VGroup(outline_piece(model[0], GREEN), outline_piece(child[0], GREEN))
        result = T("✓  Spot + position match", 31, GREEN, weight=BOLD).move_to(xy(-1.82, 1.99))
        self.play(Create(red), run_time=.94)
        self.at("both spot and")
        self.play(FadeIn(result), run_time=.58)
        self.at("flat or upright")
        blue = VGroup(outline_piece(model[1], WRONG), outline_piece(child[1], WRONG))
        wrong = T("×  Wrong position", 31, WRONG, weight=BOLD).move_to(result)
        self.play(FadeOut(red), Create(blue), swap(result, wrong, 1.12), run_time=1.12)
        self.at("Record the count")
        record, _ = sheet(unknown=False)
        self.play(FadeOut(VGroup(blue, wrong, clock)), FadeIn(record, shift=LEFT * .22), run_time=.54)
        labels = [*record[2][0][1:], record[2][-2]]
        self.play(LaggedStart(*(Indicate(label, color=GOLD, scale_factor=1) for label in labels),
                              lag_ratio=.83), run_time=1.78)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        upper, lower = sketch_rows()
        same, fresh = sketch_labels()
        slots = VGroup(*(panel(1.78, 1.62, "#37323A", xy(x, UPPER_SKETCH_Y), radius=.11,
                               stroke_color="#B9A283", stroke_width=2) for x in CARD_X))
        self.add(tabletop(zones=False))
        self.at("first four rounds")
        self.play(LaggedStart(*(FadeIn(slot, shift=DOWN * .28) for slot in slots), lag_ratio=.36),
                  run_time=1.35)
        self.at("gets the steps")
        spoken_card = panel(3.01, 1.81, CREAM, xy(-1.64, -.67), stroke_width=0)
        cues = sound(ORIGIN, count=4).scale(1.18).move_to(spoken_card).set_color(MAT)
        self.play(FadeIn(spoken_card, shift=DOWN * .26), run_time=.52)
        self.play(LaggedStart(*(Create(w) for w in cues), lag_ratio=.49), run_time=.64)
        self.at("when they copy")
        timer_card = panel(3.01, 1.81, CREAM, xy(2.60, -.67), stroke_width=0)
        clock = timer_face(at=xy(2.60, -.73), radius=.65)
        self.play(FadeIn(VGroup(timer_card, clock), shift=DOWN * .32), run_time=1.02)
        self.at("same tower every")
        self.play(FadeOut(VGroup(timer_card, clock, spoken_card, cues)),
                  LaggedStart(*(FadeIn(card, shift=UP * .15) for card in upper), lag_ratio=.52),
                  run_time=1.61)
        self.remove(slots)
        self.play(FadeIn(same), run_time=.41)
        self.at("four fresh designs")
        self.play(LaggedStart(*(FadeIn(card, shift=DOWN * .23) for card in lower), lag_ratio=.42),
                  run_time=1.74)
        self.play(FadeIn(fresh), run_time=.45)
        self.at("Would that make")
        question = predict_card()
        self.play(FadeIn(question.question), run_time=.70)
        self.at("comparison clearer")
        self.play(FadeIn(question.chips[0]), run_time=.55)
        self.at("blur it")
        self.play(FadeIn(question.chips[1], shift=LEFT * 1.15), run_time=1.47, rate_func=linear)
        self.finish()


class S05PredictPause(PredictPause):
    SECONDS = 4.5

    def construct(self):
        self.add(predict_world(), predict_card())
        self.wait(self.SECONDS)


class S06Reveal(SpokenScene):
    def construct(self):
        cards, answer = predict_world(), predict_card()
        self.at("It could blur", lead=0)
        answer.chips[1][0].set_stroke(AMBER, width=3).set_fill(AMBER, opacity=1)
        answer.chips[1][1].set_color(INK)
        self.add(cards, answer)
        self.at("one repeated tower")
        self.play(Indicate(cards[1][0], color=AMBER, scale_factor=1), run_time=.67)
        self.play(FadeOut(VGroup(answer, *cards[1:])), run_time=.43)
        self.remove(cards[0])
        self.add(tabletop())
        model = pieces(A, MODEL_X)
        self.play(FadeIn(model), run_time=.42)
        self.at("build from memory")
        ghost = pieces(A, MODEL_X).set_opacity(.43)
        self.add(ghost)
        self.play(ghost.animate.shift(RIGHT * (CHILD_X - MODEL_X)), run_time=1.92)
        self.play(FadeOut(ghost), FadeOut(model), run_time=.56)
        self.at("Sketch four hidden")
        plans = VGroup(*(sketch(layout, xy(x, .08), f"Design {letter}", wide=True)
                         for x, layout, letter in zip((-4.68, -2.35, -.02, 2.31), DESIGNS, "ABCD")))
        self.play(LaggedStart(*(FadeIn(plan, shift=UP * .21) for plan in plans),
                              lag_ratio=.40), run_time=1.72)
        screen = divider()
        self.play(LaggedStart(*(FadeOut(plan[2]) for plan in plans), lag_ratio=.25),
                  run_time=.36)
        self.play(FadeOut(VGroup(*(VGroup(*plan[:2]) for plan in plans)),
                          target_position=xy(MODEL_X, -.32)), run_time=.48)
        self.play(FadeIn(screen, shift=UP * .22), run_time=.52)
        self.at("Because layout and")
        record, rows = sheet()
        self.play(FadeIn(record, shift=LEFT * .25), run_time=.58)
        self.play(LaggedStart(*(row.animate(rate_func=there_and_back).set_fill(opacity=1)
                                for row in rows), lag_ratio=.52), run_time=2.21)
        self.at("notice patterns")
        self.play(FadeIn(heading("Patterns, not proof")), run_time=.59)
        self.play(Circumscribe(record, color=GOLD, fade_out=True, buff=.10), run_time=1.91)
        self.finish()


class S07GuidingIdea(SpokenScene):
    def construct(self):
        record, rows = sheet()
        screen = divider()
        child = pieces(LOOSE, CHILD_X)
        self.add(tabletop(), screen, record)
        self.at("patterns on your")
        self.play(LaggedStart(*(row.animate(rate_func=there_and_back).set_fill(opacity=1)
                                for row in rows), lag_ratio=.41), run_time=1.71)
        self.at("Observational learning")
        self.play(FadeOut(screen, shift=UP * .28),
                  FadeIn(child, shift=DOWN * .26), run_time=.80)
        self.play(FadeIn(heading("Four parts of learning")), run_time=.61)

        parts = learning_parts()
        for cue, part in zip(("steady attention", "memory", "building by hand", "wanting to try"), parts):
            self.at(cue)
            self.play(FadeIn(part[0], shift=UP * .12), run_time=.35)
            self.play(FadeIn(part[1]), run_time=.33)

        self.at("watches each placement")
        focus = Circle(radius=.30, color=GOLD, stroke_width=4).move_to(parts[0][0])
        first, second = (piece(i, A[i], xy(CHILD_X, 0)) for i in (0, 1))
        self.play(Transform(focus, outline_piece(child[0], GOLD)), run_time=.38)
        self.play(Transform(child[0], first), Transform(focus, outline_piece(first, GOLD)), run_time=.63)
        self.play(Transform(focus, outline_piece(child[1], GOLD)), run_time=.31)
        self.play(Transform(child[1], second), Transform(focus, outline_piece(second, GOLD)), run_time=.54)

        self.at("remembers the order")
        thought = parts[1][0]
        self.play(FadeOut(focus), FadeOut(thought[1]), run_time=.25)
        thought.remove(thought[1])
        center = thought[0][0].get_center() + UP * .255
        replay = [piece(i, A[i], center, .255, TEAL) for i in (0, 1)]
        for image in replay:
            self.play(FadeIn(image, shift=DOWN * .12), run_time=.55)
        self.add(thought.add(*replay))
        self.at("rounds offer clues")
        self.play(LaggedStart(*(row.animate(rate_func=there_and_back).set_fill(opacity=1)
                                for row in rows), lag_ratio=.33), run_time=1.40)
        self.play(LaggedStart(*(Indicate(part[0], color=color, scale_factor=1)
                                for part, color in zip(parts, (GOLD, TEAL, GREEN, ORANGE))),
                              lag_ratio=.21), run_time=1.30)
        self.finish()


class S08RoundsOneToThree(SpokenScene):
    def construct(self):
        model, child = pieces(LOOSE, MODEL_X), pieces(LOOSE, CHILD_X)
        screen = divider()
        record, rows = sheet()
        title, design = round_labels(1, "Spoken clues", "A")
        self.add(tabletop(), model, child, screen, record)
        self.at("round one")
        self.play(FadeIn(title), FadeIn(design), run_time=.63)
        self.at("name each move")
        for batch in (range(3), range(3, 6)):
            waves = sound(xy(-2.46, .34), count=3)
            self.play(LaggedStart(*(Transform(model[i], piece(i, A[i], xy(MODEL_X, 0)))
                                    for i in batch), lag_ratio=.35),
                      Succession(FadeIn(waves, shift=RIGHT * .52),
                                 FadeOut(waves, shift=RIGHT * .70)),
                      run_time=1.34)
        self.at("let your child build")
        build(self, child, A, CHILD_X, 1.57)
        illuminate(self, rows[0])

        self.at("round two")
        title2, design2 = round_labels(2, "Watch quietly", "B")
        self.play(swap(title, title2, .51), swap(design, design2, .51),
                  rows[0].animate.set_fill(opacity=0), run_time=.51)
        reset_sets(self, model, child, .30)
        self.at("build silently", lead=.47)
        eyes = watching_eyes()
        self.play(Transform(screen, divider(False)), FadeIn(eyes), run_time=.31)
        build(self, model, B, MODEL_X, 1.26)
        self.at("hide the tower")
        self.play(Transform(screen, divider()), FadeOut(eyes), run_time=.54)
        self.at("child copy right")
        build(self, child, B, CHILD_X, 1.64)
        illuminate(self, rows[1])

        self.at("round three")
        title3, design3 = round_labels(3, "Watch and count", "C")
        self.play(swap(title2, title3, .52), swap(design2, design3, .52),
                  rows[1].animate.set_fill(opacity=0), run_time=.52)
        reset_sets(self, model, child, .48)
        self.at("splits focus")
        attention = badge("1. Attention", GOLD, CHILD_X, 2.08)
        eyes = watching_eyes()
        self.play(Transform(screen, divider(False)), FadeIn(attention), FadeIn(eyes), run_time=.52)
        self.at("watching and counting")
        numbers = [M(str(i), 31, CREAM).move_to(xy(x, 1.52))
                   for i, x in enumerate((-.73, .02, .77, 1.52), start=1)]
        self.play(LaggedStart(*(Transform(model[i], piece(i, C[i], xy(MODEL_X, 0)), path_arc=.28)
                                for i in range(6)), lag_ratio=.46),
                  LaggedStart(*(FadeIn(n, shift=UP * .20) for n in numbers), lag_ratio=.49),
                  Indicate(attention.box, color=GOLD, scale_factor=1),
                  run_time=1.26)
        self.at("from one upward")
        self.play(Transform(screen, divider()), FadeOut(VGroup(*numbers, attention, eyes)), run_time=.38)
        build(self, child, C, CHILD_X, .64, indices=(0,))
        illuminate(self, rows[2])
        self.finish()


class S09RoundsFourFive(SpokenScene):
    def construct(self):
        model, child = pieces(C, MODEL_X), pieces(LOOSE, CHILD_X)
        child[0].become(piece(0, C[0], xy(CHILD_X, 0)))
        screen = divider()
        record, rows = sheet(active=2)
        title, design = round_labels(3, "Watch and count", "C")
        self.add(tabletop(), model, child, screen, record, title, design)
        self.at("round four")
        title4, design4 = round_labels(4, "Watch, then wait", "D")
        self.play(swap(title, title4, .59), swap(design, design4, .59),
                  rows[2].animate.set_fill(opacity=0), run_time=.59)
        reset_sets(self, model, child, .64)
        self.at("watches quietly", lead=.46)
        eyes = watching_eyes()
        self.play(Transform(screen, divider(False)), FadeIn(eyes), run_time=.43)
        build(self, model, D, MODEL_X, 1.42)

        self.at("then waits")
        progress = ValueTracker(0)
        clock = timer_face(progress, at=xy(3.30, 1.94), radius=.42)
        delay = T("30 s wait", 30, CREAM, weight=BOLD).move_to(xy(4.76, 1.94))
        self.play(Transform(screen, divider()), FadeOut(eyes), FadeIn(clock), run_time=.42)
        self.play(FadeIn(delay), progress.animate(rate_func=linear).set_value(.12), run_time=.29)
        self.play(progress.animate.set_value(1), rate_func=linear, run_time=1.10)
        self.at("before building")
        self.play(FadeOut(VGroup(clock, delay)), run_time=.30)
        build(self, child, D, CHILD_X, 1.39)
        illuminate(self, rows[3])

        self.at("round five")
        title5, _ = round_labels(5, "Switch roles")
        role = badge("Model", TEAL, MODEL_X, 1.94)
        self.play(swap(title4, title5, .47), swap(design4, role, .47),
                  rows[3].animate.set_fill(opacity=0), run_time=.47)
        reset_sets(self, model, child, .52)
        self.at("switch roles")
        path = ArcBetweenPoints(role.get_center(), xy(CHILD_X, 1.94), angle=.43)
        child_screen = divider(child_side=True)
        self.play(MoveAlongPath(role, path), Transform(screen, child_screen), run_time=1.15)
        self.at("becomes the model")
        plan = sketch(E, xy(CHILD_X, -.20)).set_z_index(10)
        self.play(FadeIn(plan, shift=UP * .25), run_time=.73)
        self.play(FadeOut(plan), Transform(screen, divider(False)), run_time=.56)
        self.at("a reason to try")
        effort = badge("4. Want to try", ORANGE, 4.35, 2.10)
        self.play(FadeIn(effort), run_time=.38)
        build(self, child, E, CHILD_X, 1.91)
        self.at("clear steps help")
        self.play(Transform(screen, child_screen), run_time=.43)
        build(self, model, E, MODEL_X, 1.27)
        illuminate(self, rows[4])
        self.finish()


def speed_mark(text, x):
    line = T(text, 31, CREAM, weight=BOLD).move_to(xy(x, 1.94))
    return line


class S10AdjustAndSafety(SpokenScene):
    def construct(self):
        model, child = pieces(LOOSE, MODEL_X), pieces(LOOSE, CHILD_X)
        self.add(tabletop(), model, child)
        self.at("Ages 5 to 7")
        extras = [model[4], model[5], child[4], child[5]]
        self.play(LaggedStart(*(FadeOut(b, shift=UP * .55) for b in extras),
                              lag_ratio=.39), run_time=1.68)
        title = heading("4 blocks per set  ·  Ages 5–7")
        self.at("4 blocks per set")
        self.play(FadeIn(title), run_time=.50)
        self.play(Indicate(model[:4], color=CREAM, scale_factor=1),
                  Indicate(child[:4], color=CREAM, scale_factor=1), run_time=1.19)

        self.at("ages 8 to 10")
        older = heading("Round 5  ·  Ages 8–10")
        self.play(swap(title, older, .70),
                  LaggedStart(*(FadeIn(b, shift=DOWN * .36) for b in extras), lag_ratio=.23),
                  run_time=.70)
        slow = speed_mark("Slow build", CHILD_X)
        screen = divider(False)
        child_screen = divider(child_side=True)
        self.at("copy a slow", lead=.91)
        self.play(FadeIn(slow), run_time=.18)
        build(self, child, D, CHILD_X, 1.18)
        self.add(screen)
        self.play(Transform(screen, child_screen), run_time=.26)
        build(self, model, D, MODEL_X, .53)

        self.at("a fresh fast", lead=0)
        fast = speed_mark("Fresh, fast build", CHILD_X)
        self.play(swap(slow, fast, .29), Transform(screen, divider(False)), run_time=.29)
        reset_sets(self, model, child, .33)
        build(self, child, B, CHILD_X, .64)
        self.play(Transform(screen, child_screen), run_time=.28)
        build(self, model, B, MODEL_X, .53)

        self.at("Keep large smooth")
        self.play(FadeOut(VGroup(older, fast, screen)), run_time=.30)
        reset_sets(self, model, child, .69)
        safe = heading("Large, smooth blocks")
        self.play(FadeIn(safe), run_time=.37)
        edges = [outline_piece(b, CREAM) for b in child]
        self.play(LaggedStart(*(Create(edge) for edge in edges), lag_ratio=.19), run_time=.66)
        self.at("small pieces away")
        small = VGroup(*(block(i).scale(.26).move_to(xy(4.02 + .39 * i, -.67)) for i in range(3)))
        caution = T("Small pieces\nout of reach", 30, CREAM, weight=BOLD).move_to(xy(4.38, -1.46))
        self.play(FadeOut(VGroup(*edges)), FadeIn(small), run_time=.38)
        self.play(FadeIn(caution), small.animate.shift(UP * 2.60), run_time=1.72)
        self.finish()


def magnifier():
    glass = Circle(radius=.29, color=CREAM, stroke_width=4.3)
    grip = Line(xy(.21, -.21), xy(.43, -.43), color=CREAM, stroke_width=6.2)
    return VGroup(glass, grip)


class S11Closing(SpokenScene):
    def construct(self):
        table = tabletop()
        tower = pieces(E, CHILD_X)
        hidden = pieces(E, MODEL_X)
        screen = divider()
        record, rows = sheet()
        self.add(table, hidden, tower, screen, record)
        self.at("every count on")
        clue = magnifier().move_to(xy(2.00, 1.91))
        self.play(Create(clue), run_time=.71)
        self.at("as a clue")
        label = T("Clues, not grades", 29, CREAM, weight=BOLD).move_to(xy(4.08, 1.92))
        self.play(FadeIn(label), run_time=.47)
        self.play(LaggedStart(*(row.animate(rate_func=there_and_back).set_fill(opacity=1)
                                for row in rows), lag_ratio=.32), run_time=1.28)

        self.at("Compare counts and times")
        self.play(FadeOut(VGroup(clue, label)), run_time=.39)
        columns = [panel(width, 2.90, "#6C542D", xy(record[2][0][i].get_x(), -.37),
                         radius=.10, stroke_width=0).set_fill(opacity=.64).set_z_index(2)
                   for i, width in ((1, 1.43), (2, 1.15))]
        self.play(FadeIn(columns[0]), run_time=.46)
        self.play(FadeIn(columns[1]), run_time=.46)
        self.at("to see what helped")
        self.play(LaggedStart(*(row.animate(rate_func=there_and_back).set_fill(opacity=1)
                                for row in rows), lag_ratio=.40), run_time=1.66)

        self.at("Watching turns into")
        parts = learning_parts()
        self.remove(hidden)
        self.play(FadeOut(VGroup(*columns, screen, record)), run_time=.72)
        for cue, part in zip(("when focus", "memory", "hands", "effort work together"), parts):
            self.at(cue, lead=.28)
            self.play(FadeIn(part), run_time=.39)
        halo = RoundedRectangle(width=tower.width + .40, height=tower.height + .43,
                                corner_radius=.28, stroke_width=3, color=GOLD).move_to(tower)
        self.play(Create(halo), FadeToColor(table[1], "#42353A"), run_time=.82)
        self.finish()


class S12End(EndCard):
    LINE = "Learning by watching depends on attention, memory, building, and trying."
