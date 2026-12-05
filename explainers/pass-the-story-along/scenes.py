"""The same tabletop carries the story from listening through the retelling game.

BLUE: sound and retrieval cues. GOLD: stored pieces. TEAL: everyday knowledge.
GREEN: exact marks. CORAL: changed marks. GREY: cover, frame, and recorder.
"""
from bp_parts import *
from bp_style import EndCard

CORAL = RED
WOOD = "#583F32"
WOOD_DARK = "#392B26"
SLATE = "#303846"
PAPER = "#302C2E"
SEAM = "#786552"
PIECE_W = 2.05
PIECE_Y = -0.12
ASSEMBLED_SCALE = 1.27
PARK_FILLS = ("#92713A", "#3E7575", "#3E7575")
STORY_POS = np.array([-4.12, -0.38, 0])
NOTES_POS = np.array([2.05, -0.46, 0])
ROUND_X = (NOTES_POS[0] - 2.43, NOTES_POS[0], NOTES_POS[0] + 2.43)
QUESTION = "No hints: zero retrieval cues?"


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, pos, edge=GREY, face=PAPER, radius=0.17, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=edge,
        stroke_width=stroke, fill_color=face, fill_opacity=1,
    ).move_to(pos)


def table():
    frame = plate(12.87, 6.22, point(0, 0.03), GREY, SLATE, 0.28, 3.5)
    surface = plate(12.47, 5.83, point(0, 0.04), SEAM, WOOD, 0.23)
    return VGroup(frame, surface).set_z_index(-3)


def schematic():
    return scope_tag(size=28, color=TEXT).set_y(-3.48)


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color, weight=SEMIBOLD).move_to(point(x, y))


def outline(points, color, width=4, fill=None):
    shape = VMobject(stroke_color=color, stroke_width=width)
    shape.set_points_as_corners([point(x, y) for x, y in points])
    if fill is not None:
        shape.set_fill(fill, 1)
    return shape


def story_paper():
    return plate(3.46, 3.70, STORY_POS, GREY, PAPER)


def closed_cover():
    x, y, _ = STORY_POS
    page_corner = plate(3.55, 3.97, point(x + 0.06, y + 0.03), GREY, PAPER)
    front = Polygon(
        point(x - 1.79, y - 1.88), point(x + 1.60, y - 1.88),
        point(x + 1.60, y + 1.00), point(x + 0.72, y + 1.88),
        point(x - 1.79, y + 1.88),
        stroke_color=GREY, stroke_width=3, fill_color=SLATE, fill_opacity=1,
    )
    fold = Polygon(
        point(x + 0.72, y + 1.88), point(x + 0.72, y + 1.00),
        point(x + 1.60, y + 1.00), stroke_color=GREY, stroke_width=2,
        fill_color="#485261", fill_opacity=1,
    )
    return VGroup(page_corner, front, fold)


def empty_tray(x, y):
    wells = VGroup(*[
        plate(1.95, 1.42, point(x + dx, y), SEAM, WOOD_DARK, 0.15)
        for dx in (-2.05, 0, 2.05)
    ])
    return wells.set_z_index(-1)


def piece(color, x, y, joints=(True, True)):
    """Matching tabs and slots let the same tiles fit into any retelling."""
    w, h = PIECE_W / 2, 0.95
    left, right = joints
    tile = VMobject(stroke_color=color, stroke_width=3.2, fill_color=interpolate_color(ManimColor(WOOD_DARK), ManimColor(color), 0.32), fill_opacity=1)
    tile.start_new_path(point(-w, -h))
    tile.add_line_to(point(w, -h))
    if right:
        tile.add_line_to(point(w, -0.28))
        tile.add_cubic_bezier_curve_to(point(w + 0.40, -0.33), point(w + 0.40, 0.24), point(w, 0.26))
    tile.add_line_to(point(w, h))
    tile.add_line_to(point(-w, h))
    if left:
        tile.add_line_to(point(-w, 0.26))
        tile.add_cubic_bezier_curve_to(point(-w + 0.40, 0.24), point(-w + 0.40, -0.33), point(-w, -0.28))
    tile.add_line_to(point(-w, -h))
    return tile.shift(point(x, y))


def slide_icon():
    slide = outline([(-0.72, -0.44), (-0.50, 0.48), (-0.22, 0.48), (0.35, -0.30), (0.68, -0.30)], GOLD)
    rails = VGroup(*[
        Line(point(-0.65 + k * 0.055, -0.28 + k * 0.23), point(-0.40 + k * 0.04, -0.28 + k * 0.23), color=GOLD, stroke_width=3)
        for k in range(3)
    ])
    return VGroup(slide, rails, Line(point(-0.40, -0.44), point(-0.22, 0.48), color=GOLD, stroke_width=3))


def tree_icon():
    leaves = Circle(radius=0.39, stroke_color=TEAL, stroke_width=4, fill_opacity=0.23, fill_color=TEAL).shift(UP * 0.20)
    trunk = Line(point(0, -0.55), point(0, -0.19), color=TEAL, stroke_width=5)
    return VGroup(leaves, trunk)


def bench_icon():
    return VGroup(
        outline([(-0.54, 0.31), (0.54, 0.31), (0.54, 0.03), (-0.54, 0.03), (-0.54, 0.31)], TEAL),
        outline([(-0.64, -0.13), (0.64, -0.13)], TEAL, 5),
        outline([(-0.43, 0.03), (-0.43, -0.48)], TEAL),
        outline([(0.43, 0.03), (0.43, -0.48)], TEAL),
    )


JOINTS = ((False, True), (True, True), (True, False))


def story_strip(colors=(GOLD, TEAL, TEAL), x=0, y=PIECE_Y, scale=1):
    strip = VGroup(*[
        piece(color, x + step * PIECE_W, y, joints)
        for step, color, joints in zip((-1, 0, 1), colors, JOINTS)
    ])
    return strip.scale(scale, about_point=point(x, y))


def park_strip():
    tiles = story_strip(scale=ASSEMBLED_SCALE)
    for tile, fill in zip(tiles, PARK_FILLS):
        tile.set_fill(fill)
    return tiles


def park_icons():
    return VGroup(*[
        icon().scale(ASSEMBLED_SCALE, about_point=ORIGIN).shift(point(x * ASSEMBLED_SCALE, PIECE_Y))
        for icon, x in zip((slide_icon, tree_icon, bench_icon), (-PIECE_W, 0, PIECE_W))
    ])


def sound_wave(x, y, width=2.3, amp=0.54, band=0.32, strength=0.40):
    # A windowed sine marks the sound packet. Its envelope carries the sound across the table.
    def displacement(u):
        return amp * np.sin(6 * PI * u) * np.sin(PI * u)

    def edge(u, side):
        return (width * (u - 0.5), displacement(u) + side * band * np.sin(PI * u))

    u = np.linspace(0, 1, 90)
    envelope = outline([edge(t, 1) for t in u] + [edge(t, -1) for t in u[::-1]], BLUE, 0)
    envelope.set_fill(BLUE, strength)
    trace = ParametricFunction(
        lambda t: point(width * (t - 0.5), displacement(t)),
        t_range=(0, 1, 0.017), stroke_width=8, color=BLUE,
    )
    return VGroup(envelope, trace).move_to(point(x, y))


def recorder(x, y, scale=1):
    shell = plate(1.94, 1.21, ORIGIN, GREY, SLATE, 0.14, 2.7)
    window = plate(1.50, 0.64, UP * 0.15, GREY, BG, 0.09, 1.8)

    def reel(dx):
        ring = Circle(radius=0.22, color=GREY, stroke_width=2.4)
        spoke = Sector(radius=0.18, angle=PI * 0.68, fill_color=TEXT, fill_opacity=0.8, stroke_width=0)
        return VGroup(ring, spoke).shift(point(dx, 0.15))

    reels = VGroup(reel(-0.42), reel(0.42))
    keys = VGroup(*[Line(LEFT * 0.09, RIGHT * 0.09, color=GREY, stroke_width=3) for _ in range(3)])
    keys.arrange(RIGHT, buff=0.13).shift(DOWN * 0.36)
    body = VGroup(shell, window, reels, keys).scale(scale).move_to(point(x, y))
    body.reels = reels
    return body


def strike(target, color=CORAL):
    return Line(target.get_corner(DL) + point(0.04, 0.06),
                target.get_corner(UR) - point(0.04, 0.06), color=color, stroke_width=6)


def head():
    return outline([
        (-2.50, -2.15), (-2.45, -0.63), (-3.03, -0.36), (-3.03, -0.16),
        (-2.62, 0.41), (-2.52, 1.27), (-2.11, 1.94), (-1.43, 2.37),
        (-0.20, 2.48), (1.04, 2.33), (2.17, 1.65), (2.73, 0.63),
        (2.71, -0.56), (2.22, -1.40), (2.22, -2.15), (-2.50, -2.15),
    ], GREY, 4, SLATE).set_z_index(-2)


def clock(x, y, r=0.58):
    ring = Circle(radius=r, color=GREY, stroke_width=3.8, fill_color=SLATE, fill_opacity=1).move_to(point(x, y))
    ticks = VGroup(*[
        Line(point(x, y) + (r - 0.13) * rotate_vector(UP, angle),
             point(x, y) + (r - 0.05) * rotate_vector(UP, angle), color=TEXT, stroke_width=2.5)
        for angle in (0, PI / 2, PI, 3 * PI / 2)
    ])
    hand = Line(point(x, y), point(x, y + r * 0.63), color=TEXT, stroke_width=4)
    return VGroup(ring, ticks, hand), hand


def beacon():
    return VGroup(*[
        Circle(radius=r, stroke_color=BLUE, stroke_width=4, fill_color=fill, fill_opacity=1).move_to(point(-3.66, 0))
        for r, fill in ((1.18, "#254757"), (0.72, "#32667F"), (0.27, BLUE))
    ])


def backpack():
    strap = ArcBetweenPoints(point(-4.10, 0.89), point(-3.22, 0.89), angle=-PI, color=BLUE, stroke_width=4)
    mount = plate(0.34, 0.29, point(-3.82, 1.72), BLUE, "#254757", 0.06, 2.5)
    hook = VMobject(stroke_color=BLUE, stroke_width=6)
    hook.start_new_path(mount.get_center())
    hook.add_cubic_bezier_curve_to(point(-3.82, 1.45), point(-3.83, 1.32), point(-3.66, 1.32))
    hook.add_cubic_bezier_curve_to(point(-3.53, 1.32), point(-3.50, 1.40), point(-3.50, 1.49))
    bag = plate(1.95, 2.08, point(-3.66, -0.08), BLUE, "#254757", 0.48, 4)
    pocket = plate(1.40, 0.64, point(-3.66, -0.52), BLUE, "#315B6C", 0.17, 3)
    zip_line = Line(point(-4.16, -0.39), point(-3.16, -0.39), color=BLUE, stroke_width=2.5)
    return VGroup(mount, strap, hook, bag, pocket, zip_line)


def book():
    tile = piece(GOLD, 1.42, 0, (False, False))
    icon = plate(0.94, 1.20, point(1.42, 0), GOLD, WOOD_DARK, 0.08, 3.4)
    spine = Line(point(1.16, -0.49), point(1.16, 0.49), color=GOLD, stroke_width=3)
    pages = Line(point(1.30, -0.33), point(1.77, -0.33), color=GOLD, stroke_width=2.8)
    return VGroup(tile, icon, spine, pages)


def hidden_title(text="hidden story"):
    return label(text, STORY_POS[0], 2.12, TEXT, 30)


def opening_picture():
    tray = empty_tray(1.93, -1.87)
    return closed_cover(), tray, recorder(-0.97, 0.35, 0.72)


def opening_piece():
    return piece(GOLD, 1.93, -1.87, (True, True)).scale(0.61)


def stored_at_left():
    return piece(GOLD, -3.80, PIECE_Y, JOINTS[0])


def notes_sheet(rounds=3):
    """The columns share fixed positions during retelling, checking, and prediction."""
    x, y, _ = NOTES_POS
    width = 7.35 if rounds == 3 else 4.92
    page = plate(width, 3.66, point(x - (7.35 - width) / 2, y), GREY, PAPER)
    dividers = VGroup(*[
        Line(point(dx, y - 1.65), point(dx, y + 1.65), color=GREY, stroke_width=2)
        for dx in (x - 1.215, x + 1.215)[:rounds - 1]
    ])
    heads = VGroup(*[
        label(name, dx, 0.76, TEXT, 28).align_to(point(dx, 1.07), UP)
        for dx, name in zip(ROUND_X, ("Round 1\nNow", "Round 2\nAfter break", "Round 3\nPassed\nalong")[:rounds])
    ])
    return page, dividers, heads


def totals_dividers(dividers):
    for line in dividers:
        line.put_start_and_end_on(point(line.get_x(), -0.20), line.get_end())
    return dividers


def note_lines(index):
    x = ROUND_X[index]
    return VGroup(*[
        Line(point(x - 0.73, y), point(x - 0.73 + length, y), color=GREY, stroke_width=3)
        for y, length in ((-0.31, 1.42), (-0.66, 1.04), (-1.01, 1.31))
    ])


def write_lines(lines, seconds):
    return LaggedStart(*[Create(line) for line in lines], lag_ratio=0.38, run_time=seconds)


def round_highlight(index):
    return plate(2.28, 3.41, point(ROUND_X[index], NOTES_POS[1]), "#ADB7C2", "#343842", 0.14, 2.3)


def checklist():
    x, y, _ = STORY_POS
    page = story_paper()
    heading = hidden_title("eight-item checklist")
    rows = VGroup(*[
        Line(point(x - 1.32, y + 1.12 - 0.32 * k),
             point(x + 1.32, y + 1.12 - 0.32 * k), color=GREY, stroke_width=2.4)
        for k in range(8)
    ])
    return page, heading, rows


def totals_strip():
    return VGroup(label("Totals", NOTES_POS[0], -0.52, TEXT, 32), *[
        plate(1.60, 0.55, point(x, -1.12), GREY, SLATE, 0.11, 2)
        for x in ROUND_X
    ])


def no_hints():
    speech = plate(1.93, 1.04, point(-4.17, -0.06), GREY, "#4B586E", 0.22, 3.6)
    tail = outline([(-4.53, -0.58), (-4.85, -0.85), (-4.86, -0.58)], GREY, 3.5)
    icon = VGroup(speech, tail)
    return icon, strike(icon, TEXT).set_stroke(width=8), label("no story hints", -4.17, -1.35)


def faded_tiles():
    return VGroup(*[
        piece(GOLD, x, 1.96, joints).scale(0.48).set_opacity(0.50)
        for x, joints in ((3.48, JOINTS[0]), (4.79, JOINTS[2]))
    ])


def predict_card():
    card = question_card(QUESTION, ("Yes", "No"), y=2.49, size=40, chip_size=34)
    card.question.set_x(-1.36)
    banner = plate(8.04, 0.85, point(-1.36, 2.49), GOLD, "#31282C")
    markers = VGroup()
    x = 4.69
    for choice, y in zip(card.chips, (0.36, -0.91)):
        choice[0].stretch_to_fit_width(1.89).stretch_to_fit_height(0.85).move_to(point(x, y))
        choice[0].set_fill("#497080", 1)
        choice[1].move_to(point(x + 0.21, y))
        markers.add(Circle(radius=0.13, color=TEXT, stroke_width=3).move_to(point(x - 0.54, y)))
    return banner, card, markers


def predict_world():
    page, dividers, heads = notes_sheet(2)
    return closed_cover(), VGroup(page, dividers, heads), faded_tiles(), VGroup(*no_hints())


def backpack_example():
    bag, remembered = backpack(), book()
    bag_label = place_label(T("backpack on hook", 32, BLUE, weight=SEMIBOLD), bag, dirs=(DOWN,), buff=0.36)
    book_label = place_label(T("remembered book", 32, GOLD, weight=SEMIBOLD), remembered, dirs=(DOWN,), buff=0.36)
    return bag, remembered, bag_label, book_label


class S00Hook(SpokenScene):
    def construct(self):
        cover, tray, deck = opening_picture()
        hidden = hidden_title()
        question = label("?", 1.93, 1.84, GOLD, 155)
        self.add(table(), schematic(), cover, tray, deck, question, hidden)

        self.at("does every detail")
        wave = sound_wave(-0.66, -0.16, width=2.90, amp=0.56, band=0.35, strength=0.80)
        self.play(Create(wave), run_time=0.54)
        self.play(wave.animate.shift(RIGHT * 5.04), rate_func=linear, run_time=2.47)
        self.play(FadeOut(wave), run_time=0.48)

        self.at("a story you just heard")
        wave = sound_wave(-0.68, -0.13, width=3.00, amp=0.59, band=0.34, strength=0.85)
        self.play(FadeIn(wave), run_time=0.40)
        self.play(wave.animate.shift(RIGHT * 4.98), rate_func=linear, run_time=2.22)
        self.play(FadeOut(wave), run_time=0.45)

        self.at("watch closely")
        self.play(deck.animate.shift(RIGHT * 0.95).scale(1.58), run_time=1.22)
        self.at("what feels like a replay")
        self.play(*[Rotate(reel, -PI * 1.75, rate_func=linear) for reel in deck.reels], run_time=1.18)
        self.at("may actually be")
        tile = opening_piece()
        self.play(FadeOut(question), FadeOut(deck), run_time=0.40)
        self.play(FadeIn(tile, shift=DOWN * 1.08), run_time=1.44)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Pass the Story Along: How Memory Rebuilds"
    LESSON = "Pass the Story Along"

    def construct(self):
        cover, tray, _ = opening_picture()
        title = T(self.TITLE.replace(": ", ":\n"), 45, font=TITLE_FONT, line_spacing=0.95)
        title.move_to(point(1.90, 1.48))
        wave = sound_wave(-0.34, -0.30, width=1.8, amp=0.20, band=0.16)
        self.add(table(), schematic(), cover, hidden_title(), tray, opening_piece(), title, wave)
        self.play(wave.animate.shift(RIGHT * 5.18), rate_func=linear, run_time=self.narration_s)


class S02PiecesNotTape(SpokenScene):
    def construct(self):
        self.add(table(), schematic())
        profile = head().flip(UP, about_point=ORIGIN)
        ear_pos = point(-0.25, -0.05)
        ear = Arc(radius=0.28, start_angle=-0.765 * PI, angle=1.53 * PI,
                  arc_center=ear_pos, color=BLUE, stroke_width=5)
        brain = plate(2.55, 1.22, point(0.37, 1.32), BLUE, "#254757", 0.43)
        self.at("to see why")
        self.play(DrawBorderThenFill(profile), run_time=1.78)
        self.at("your child listens")
        wave = sound_wave(-4.80, ear_pos[1], width=2.43, amp=0.64, band=0.42, strength=0.72)
        self.play(Create(wave), Create(ear), run_time=0.68)
        self.play(wave.animate.shift(RIGHT * (ear.get_left()[0] - wave.get_right()[0])),
                  rate_func=linear, run_time=1.10)

        self.at("sound signals travel")
        signals = label("sound signals", -4.59, 1.59, BLUE)
        self.play(DrawBorderThenFill(brain), FadeIn(signals), run_time=0.46)
        signal_path = ArcBetweenPoints(ear_pos, point(-0.43, 1.29), angle=-0.65)
        signal = Dot(signal_path.get_start(), radius=0.13, color=BLUE)
        self.play(FadeOut(wave), MoveAlongPath(signal, signal_path), rate_func=linear, run_time=0.91)
        brain_label = label("brain", 0.49, 1.32, BLUE, 29)
        self.play(FadeIn(brain_label), run_time=0.43)

        self.at("where some pieces")
        tiles = story_strip((GOLD, GOLD, GOLD), y=-0.98, scale=0.65)
        for tile, shift in zip(tiles, (LEFT * 0.20, ORIGIN, RIGHT * 0.20)):
            tile.shift(shift)
        self.play(FadeOut(signal), FadeOut(ear),
                  LaggedStart(*[FadeIn(tile, shift=DOWN * 0.36) for tile in tiles], lag_ratio=0.46), run_time=1.32)
        stored = label("stored pieces", 0, 0.36, GOLD)
        self.play(FadeOut(signals), FadeIn(stored), run_time=0.63)

        self.at("easy to picture")
        deck = recorder(4.23, 0.67, 1.28)
        self.play(FadeIn(deck, shift=LEFT * 0.71), run_time=1.43)
        self.at("voice recorder")
        self.play(deck.animate.move_to(point(4.49, 0.64)).scale(1.19), run_time=0.93)
        self.at("replaying exact words")
        self.play(*[Rotate(reel, -2.0 * PI, rate_func=linear) for reel in deck.reels], run_time=2.15)

        self.at("instead the brain")
        cross = strike(deck)
        self.play(Create(cross), run_time=0.55)
        self.play(FadeOut(profile), FadeOut(brain), FadeOut(brain_label), run_time=0.40)
        self.at("keeps pieces")
        self.play(Transform(tiles[0], stored_at_left()), FadeOut(tiles[1:]),
                  stored.animate.move_to(point(-3.76, 1.60)), run_time=1.23)
        self.at("not a recording")
        self.play(FadeOut(deck), FadeOut(cross), run_time=0.65)
        self.finish()


class S03Reconstruction(SpokenScene):
    def construct(self):
        parts = story_strip()
        own = stored_at_left()
        own_label = label("stored pieces", -3.76, 1.60, GOLD)
        common_label = label("everyday knowledge", 3.23, 1.60, TEAL)
        tray = plate(5.33, 2.42, point(3.22, PIECE_Y), SEAM, WOOD_DARK).set_z_index(-1)
        common = VGroup(parts[1].copy().shift(RIGHT * 2.05), parts[2].copy().shift(RIGHT * 2.34))
        self.add(table(), schematic(), own, own_label)

        self.at("to retell that story")
        self.play(FadeIn(tray), run_time=0.76)
        self.at("the mind can join")
        self.play(FadeIn(common, shift=LEFT * 0.72), run_time=1.42)
        self.at("everyday ideas")
        self.play(FadeIn(common_label), run_time=0.55)
        self.at("you already know")
        self.play(FadeOut(own_label), FadeOut(common_label), FadeOut(tray), run_time=0.46)
        assembled = story_strip(scale=ASSEMBLED_SCALE)
        self.play(Transform(own, assembled[0]),
                  *[Transform(src, target) for src, target in zip(common, assembled[1:])], run_time=1.47)

        self.at("called reconstruction")
        rebuilding = label("reconstruction", 0, 1.79, TEXT, 42)
        self.play(FadeIn(rebuilding), run_time=0.60)
        self.at("describing a park trip")
        park = label("park trip example", 0, 1.79, TEXT, 42)
        self.play(swap(rebuilding, park), run_time=0.83)
        icons = park_icons()
        self.at("the slide you climbed")
        self.play(Create(icons[0]), own.animate.set_fill(PARK_FILLS[0]), run_time=1.16)
        self.at("what parks usually")
        park_details = [
            AnimationGroup(Create(icon), tile.animate.set_fill(fill))
            for icon, tile, fill in zip(icons[1:], common, PARK_FILLS[1:])
        ]
        self.play(LaggedStart(*park_details, lag_ratio=0.55), run_time=1.70)
        self.finish()


class S04TableGame(SpokenScene):
    def construct(self):
        park = VGroup(park_strip(), park_icons(),
                      label("park trip example", 0, 1.79, TEXT, 42))
        paper, dividers, heads = notes_sheet()
        story = story_paper()
        cover = closed_cover()
        hidden = hidden_title("hidden story and\nchecklist")
        self.add(table(), schematic(), park)

        self.at("this table game")
        self.play(FadeOut(park), run_time=0.58)
        self.play(FadeIn(paper, shift=UP * 0.58), run_time=1.24)
        self.play(FadeIn(story, shift=UP * 0.50), run_time=1.05)
        self.at("something you can watch")
        self.play(Create(dividers), run_time=1.67)

        self.at("hide the story")
        self.play(FadeIn(cover, shift=DOWN * 0.29), run_time=0.55)
        self.remove(story)
        self.play(FadeIn(hidden), run_time=0.54)
        self.at("read the story once")
        wave = sound_wave(-2.00, 1.96, width=1.68, amp=0.28, band=0.19)
        self.play(Create(wave), run_time=0.38)
        self.play(wave.animate.shift(RIGHT * 7.05), rate_func=linear, run_time=1.63)
        self.play(FadeOut(wave), run_time=0.39)

        self.at("write down your child's")
        first = round_highlight(0)
        self.play(FadeIn(first), FadeIn(heads[0]), run_time=0.53)
        self.at("retellings now")
        self.play(write_lines(note_lines(0), 1.04))
        self.at("after a five")
        timer, hand = clock(ROUND_X[1], 1.96, r=0.43)
        minutes = label("5 min", 3.24, 1.96, TEXT, 30)
        self.play(FadeIn(timer), FadeIn(minutes), run_time=0.38)
        self.play(Rotate(hand, -TAU, about_point=timer[0].get_center(), rate_func=linear), run_time=0.68)
        self.at("drawing break")
        second = round_highlight(1)
        self.play(first.animate.set_fill(PAPER).set_stroke(opacity=0), FadeIn(second), FadeIn(heads[1]), run_time=0.50)
        self.remove(first)
        self.play(write_lines(note_lines(1), 0.84))

        self.at("write what a first")
        third = round_highlight(2)
        self.play(FadeOut(second), FadeOut(timer), FadeOut(minutes), FadeIn(third), FadeIn(heads[2]), run_time=0.40)
        x = ROUND_X[2]
        child = label("child", x, -0.32, TEXT, 29)
        listener = T("new listener", 24, TEXT).move_to(point(x, -1.05))
        adult = label("you", x, -1.80, TEXT, 29)
        pass_on = VGroup(*[
            Arrow(a.get_bottom() + DOWN * 0.07, b.get_top() + UP * 0.07,
                  buff=0, color=BLUE, stroke_width=5, tip_length=0.14, max_tip_length_to_length_ratio=0.46)
            for a, b in ((child, listener), (listener, adult))
        ])
        self.play(FadeIn(child), run_time=0.29)
        self.at("listener retells")
        self.play(Create(pass_on[0]), FadeIn(listener), run_time=0.36)
        self.at("retells to you")
        self.play(Create(pass_on[1]), FadeIn(adult), run_time=0.50)
        self.at("from your child", lead=0)
        last_notes = note_lines(2)
        self.play(FadeOut(VGroup(child, listener, adult, pass_on)), run_time=0.35)
        self.play(write_lines(last_notes, 0.55))
        self.play(FadeOut(third), run_time=0.33)
        self.finish()


class S05ChecklistAndTime(SpokenScene):
    def construct(self):
        cover = closed_cover()
        hidden = hidden_title("hidden story and\nchecklist")
        paper, dividers, heads = notes_sheet()
        notes = VGroup(paper, dividers, heads, *[note_lines(i) for i in range(3)])
        left = VGroup(cover, hidden)
        self.add(table(), schematic(), left, notes)

        self.at("remembering puts")
        parts = story_strip()
        from_left = parts[0].copy().shift(LEFT * 1.70)
        from_right = VGroup(parts[1].copy().shift(RIGHT * 1.95 + UP * 0.48),
                            parts[2].copy().shift(RIGHT * 2.13))
        self.play(FadeOut(left), FadeOut(notes), run_time=0.62)
        self.play(FadeIn(from_left, shift=RIGHT * 0.77), run_time=0.96)
        self.at("from stored pieces")
        assembled = story_strip(scale=ASSEMBLED_SCALE)
        self.play(Transform(from_left, assembled[0]), run_time=0.75)
        self.at("and everyday knowledge")
        self.play(FadeIn(from_right, shift=LEFT * 0.54), run_time=0.65)
        self.play(*[Transform(src, target) for src, target in zip(from_right, assembled[1:])], run_time=1.02)
        self.at("replaying a recording")
        deck = recorder(5.10, PIECE_Y, 0.87)
        cross = strike(deck)
        self.play(FadeIn(deck), run_time=0.53)
        self.play(Create(cross), run_time=0.54)

        self.at("after the last round")
        self.play(FadeOut(VGroup(from_left, from_right, deck, cross)), run_time=0.47)
        self.play(FadeIn(left), FadeIn(notes), run_time=0.50)
        self.at("uncover and check")
        page, heading, rows = checklist()
        self.add(page, rows)
        self.bring_to_front(left)
        self.play(FadeOut(cover, shift=UP * 0.57 + LEFT * 0.24), run_time=0.75)
        self.play(swap(hidden, heading, 0.47))

        self.at("against each round's notes")
        scans = [
            round_highlight(i).set_fill(opacity=0).set_stroke("#E1D2BA", width=3.5)
            for i in range(3)
        ]
        for scan in scans:
            self.play(FadeIn(scan), run_time=0.31)
            self.play(FadeOut(scan), run_time=0.25)

        self.at("mark each item exact")
        self.play(FadeOut(VGroup(dividers, heads, *notes[3:])), run_time=0.28)
        entries = (("K: exact", GREEN), ("P: partly missing", TEXT),
                   ("C: changed", CORAL), ("L: entirely missing", "#B7C1CF"))
        badges = VGroup(*[
            boxed_label(text, color, size=30, box=(3.03, 0.66), pad=0.12, min_size=28, fill_opacity=0.20)
            .move_to(point(x, y))
            for (text, color), (x, y) in zip(entries, ((0.32, 0.08), (3.78, 0.08), (0.32, -1.12), (3.78, -1.12)))
        ])
        self.play(FadeIn(badges[0]), run_time=0.45)
        self.at("partly missing")
        self.play(FadeIn(badges[1]), run_time=0.49)
        self.at("changed in any part")
        self.play(FadeIn(badges[2]), run_time=0.46)
        self.at("entirely missing")
        self.play(FadeIn(badges[3]), run_time=0.55)

        self.at("count each kind")
        totals = totals_strip()
        self.play(FadeOut(badges), run_time=0.17)
        self.play(FadeIn(totals_dividers(dividers)), FadeIn(heads), run_time=0.20)
        self.play(FadeIn(totals[0]), LaggedStart(*[DrawBorderThenFill(s) for s in totals[1:]], lag_ratio=0.46),
                  run_time=0.70)
        self.finish()


class S05bTime(SpokenScene):
    def construct(self):
        page, heading, rows = checklist()
        paper, dividers, heads = notes_sheet()
        totals = totals_strip()
        self.add(table(), schematic(), page, heading, rows, paper, totals_dividers(dividers), heads, totals)

        self.at("time can play")
        self.wait(0.80)
        self.play(FadeOut(VGroup(heading, rows, paper, dividers, heads, totals)), run_time=0.42)
        loop = Arc(radius=1.88, start_angle=PI * 0.67, angle=TAU * 0.88,
                   arc_center=point(-1.66, -0.14), color=GOLD, stroke_width=5).add_tip(tip_length=0.25)
        self.play(ReplacementTransform(page, loop), run_time=0.65)
        self.at("change across rounds")
        timer, hand = clock(3.31, -0.04, r=1.14)
        title = label("time and retelling", 0.0, 2.46, TEXT, 40)
        self.play(Create(timer), run_time=0.73)
        self.play(FadeIn(title), Rotate(hand, -PI * 0.85, about_point=timer[0].get_center()),
                  run_time=1.18)

        self.at("earlier retellings")
        path_a = Arc(radius=0.98, start_angle=PI * 0.85, angle=PI * 0.83, arc_center=point(-1.66, -0.12))
        path_b = Arc(radius=0.98, start_angle=-PI * 0.15, angle=PI * 0.83, arc_center=point(-1.66, -0.12))
        a = piece(GOLD, 0, 0, JOINTS[0]).scale(0.55).move_to(path_a.get_start())
        b = piece(GOLD, 0, 0, JOINTS[2]).scale(0.55).move_to(path_b.get_start())
        self.play(FadeIn(a), FadeIn(b), run_time=0.40)
        self.play(MoveAlongPath(a, path_a), MoveAlongPath(b, path_b), rate_func=linear, run_time=1.54)
        self.at("strengthen some pieces")
        self.play(a.animate.set_fill("#9A762D").set_stroke(GOLD, 6), run_time=0.91)
        self.at("shift others")
        self.play(b.animate.shift(RIGHT * 0.34).set_fill("#75443A").set_stroke(CORAL, 4.2), run_time=1.05)
        self.finish()


class S06RetrievalCue(SpokenScene):
    def construct(self):
        dim = faded_tiles()
        tray = empty_tray(1.42, -0.63)
        field = beacon()
        self.add(table(), schematic(), dim, tray)

        self.at("what helps pull")
        self.play(LaggedStart(*[DrawBorderThenFill(ring) for ring in field], lag_ratio=0.53), run_time=2.57)
        self.at("a word detail")
        signal = sound_wave(-1.94, 0.36, width=2.50, amp=0.69, band=0.47, strength=0.88)
        self.play(Create(signal), run_time=0.75)
        self.play(signal.animate.shift(RIGHT * 3.05), rate_func=linear, run_time=1.61)
        self.at("bring a memory back")
        lit = piece(GOLD, 1.42, -0.55, JOINTS[0]).scale(0.71)
        self.play(FadeOut(signal), ReplacementTransform(dim[0], lit), run_time=1.43)
        self.at("retrieval cue")
        cue = place_label(T("retrieval cue", 34, BLUE, weight=SEMIBOLD), field, dirs=(UP,), buff=0.36)
        self.play(FadeIn(cue), run_time=0.65)

        self.at("seeing a friend's")
        bag, remembered, bag_label, book_label = backpack_example()
        self.play(FadeOut(VGroup(cue, lit, tray, dim[1])), run_time=0.35)
        self.play(ReplacementTransform(field, bag), run_time=1.22)
        self.at("hook is an everyday")
        self.play(FadeIn(bag_label), run_time=0.68)

        self.at("that familiar sight")
        signal = sound_wave(-1.99, 0.02, width=1.23, amp=0.52)
        self.play(Create(signal), run_time=0.45)
        self.play(signal.animate.shift(RIGHT * 2.20), rate_func=linear, run_time=1.32)
        self.play(FadeOut(signal), FadeIn(remembered), run_time=0.54)
        self.at("the book tucked inside")
        self.play(FadeIn(book_label), run_time=0.68)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        example = VGroup(*backpack_example())
        cover, notes, dim, badge = predict_world()
        banner, card, markers = predict_card()
        self.add(table(), schematic(), example)

        self.at("now look back")
        self.play(FadeOut(example), run_time=0.54)
        self.play(FadeIn(cover), run_time=0.57)
        self.at("during the first two")
        self.play(FadeIn(notes, shift=UP * 0.36), FadeIn(dim), run_time=1.36)

        self.at("you give no hints")
        self.play(DrawBorderThenFill(badge[0][0]), Create(badge[0][1]), run_time=0.66)
        self.play(Create(badge[1]), run_time=0.79)
        self.at("color or place")
        self.play(FadeIn(badge[2]), run_time=0.64)

        self.at("does giving no story")
        self.play(FadeIn(banner), run_time=0.54)
        self.play(FadeIn(card.question), run_time=0.64)
        self.at("retrieval cues are", lead=-0.23)
        entry = UP * 0.51 + RIGHT * 0.20
        self.play(FadeIn(card.chips, shift=entry), FadeIn(markers, shift=entry),
                  rate_func=linear, run_time=2.74)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        banner, card, markers = predict_card()
        self.add(table(), schematic(), *predict_world(), banner, card, markers)
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


def room_recall_piece():
    return piece(GOLD, 1.68, PIECE_Y, JOINTS[2])


def companion_strip():
    return VGroup(*[
        boxed_label(word, TEXT, size=30, box=(1.91, 0.66), min_size=28, pad=0.12).move_to(point(x, -1.99))
        for word, x in (("hearing", -0.59), ("attention", 1.66), ("language", 3.91))
    ])


class S09Reveal(SpokenScene):
    def construct(self):
        cover, notes, dim, badge = predict_world()
        banner, card, markers = predict_card()
        tabletop = table()
        self.add(tabletop, schematic(), cover, notes, dim, badge, banner, card, markers)

        self.at("no")
        card.chips[1][0].set_stroke(BLUE, 4).set_fill(BLUE, 1)
        card.chips[1][1].set_color(BG)
        self.play(markers[1].animate.set_fill(BG, 1).set_stroke(BG, 3), run_time=0.45)
        self.at("even without detail")
        self.play(FadeOut(VGroup(banner, card, markers)), run_time=0.55)
        self.play(FadeOut(notes), FadeOut(badge), run_time=0.65)

        self.at("the room and")
        frame_cue = tabletop[0].copy().set_stroke(BLUE, width=5).set_fill(opacity=0).set_z_index(-2)
        room = label("room", 0, 2.55, BLUE)
        self.play(Create(frame_cue), run_time=0.51)
        self.play(FadeIn(room), run_time=0.34)
        self.at("prompt to retell")
        prompt_ring = Circle(radius=0.48, color=BLUE, stroke_width=5).move_to(point(-0.70, 0.38))
        prompt = label("retell prompt", -0.70, 1.50, BLUE)
        self.play(Create(prompt_ring), run_time=0.46)
        self.play(FadeIn(prompt), run_time=0.36)
        self.at("act as retrieval cues")
        room_wave = sound_wave(-0.60, -2.40, width=1.74, amp=0.25, band=0.13)
        prompt_wave = sound_wave(0.15, 0.36, width=1.50, amp=0.47)
        self.play(Create(room_wave), Create(prompt_wave), run_time=0.50)
        self.play(room_wave.animate.shift(RIGHT * 2.25 + UP * 1.53), prompt_wave.animate.shift(RIGHT * 1.50),
                  rate_func=linear, run_time=1.46)
        self.at("invite stored pieces")
        recall = room_recall_piece()
        self.play(FadeOut(room_wave), FadeOut(prompt_wave), ReplacementTransform(dim[0], recall), run_time=1.86)

        self.at("a quiet room and")
        self.play(FadeOut(VGroup(room, prompt, frame_cue, prompt_ring)), run_time=0.55)
        voice = sound_wave(-1.56, 0.38, width=1.20, amp=0.48)
        self.play(Create(voice), run_time=0.37)
        self.play(voice.animate.shift(RIGHT * 1.76), rate_func=linear, run_time=1.38)
        self.play(FadeOut(voice), run_time=0.32)
        strip = companion_strip()
        self.at("though hearing")
        self.play(FadeIn(strip[0]), run_time=0.49)
        self.at("attention and language")
        self.play(FadeIn(strip[1]), run_time=0.53)
        self.at("language all work")
        self.play(FadeIn(strip[2]), run_time=0.63)
        self.at("work alongside memory")
        self.play(recall.animate.set_fill("#957333").set_stroke(GOLD, 4.4), run_time=1.20)
        self.finish()


class S10Return(SpokenScene):
    def construct(self):
        cover = closed_cover()
        recap = VGroup(room_recall_piece().set_fill("#957333").set_stroke(GOLD, 4.4),
                       faded_tiles()[1], companion_strip())
        self.add(table(), schematic(), cover, recap)
        game = boxed_label("observation game", GOLD, size=38, pad=0.22).move_to(point(-3.39, 2.27))
        stamp = boxed_label("test", TEXT, size=43, box=(3.42, 1.03), fill_opacity=0.27).move_to(point(2.05, 2.27))
        stamp[1].shift(RIGHT * 0.36)
        cancel_symbol = Cross(Square(side_length=0.50).move_to(point(1.18, 2.27)),
                              stroke_color=CORAL, stroke_width=7)

        self.at("that is why")
        self.play(FadeOut(recap[2]), run_time=0.60)
        self.at("an observation game")
        self.play(FadeIn(game), run_time=0.43)
        self.at("not a test")
        self.play(FadeIn(stamp), run_time=0.24)
        self.play(Create(cancel_symbol), run_time=0.27)
        self.at("or skill", lead=0)
        self.play(FadeOut(stamp), FadeOut(cancel_symbol), run_time=0.45)

        workspaces = TwoPanel("Child", "Adult", top=1.38, bottom=-2.47, width=11.67, gap=0.51,
                              colors=("#C1CAD6", "#C1CAD6"), size=35)
        workspaces.left_frame.stretch_to_fit_width(4.86).stretch_to_fit_height(3.55)
        for frame in (workspaces.left_frame, workspaces.right_frame):
            frame.set_fill(WOOD_DARK, 1)
        self.at("checklist counts")
        self.play(FadeOut(cover), FadeIn(workspaces.left_frame, shift=UP * 0.32), run_time=0.76)
        self.play(FadeOut(recap[:2]), FadeIn(workspaces.right_frame, shift=UP * 0.32), run_time=0.81)

        child_x, adult_x = [workspaces.area(side)[0][0] for side in ("left", "right")]
        child = story_strip((GOLD, TEAL, GOLD), child_x, -0.86, 0.59)
        adult = story_strip((GOLD, GOLD, TEAL), adult_x, -0.86, 0.70)
        patterns = (child, adult)
        offsets = ((LEFT * 0.35, UP * 0.30, RIGHT * 0.32),
                   (LEFT * 0.36, UP * 0.27, RIGHT * 0.36))
        self.at("from person to person")
        for pattern, steps in zip(patterns, offsets):
            for tile, step in zip(pattern, steps):
                tile.shift(step)
        self.play(LaggedStart(FadeIn(child, shift=UP * 0.33), FadeIn(adult, shift=UP * 0.33),
                              lag_ratio=0.42), run_time=1.31)
        self.at("shifting details")
        self.play(child[2].animate.shift(DOWN * 0.29),
                  adult[1].animate.shift(DOWN * 0.36), run_time=1.52)
        self.at("for children and adults")
        self.play(FadeIn(workspaces.left_head), FadeIn(workspaces.right_head), run_time=0.68)
        self.at("a retelling can weave")
        self.play(FadeOut(game), run_time=0.42)
        self.at("stored pieces and")
        self.play(child[2].animate.shift(UP * 0.29),
                  adult[0].animate.shift(RIGHT * 0.36), adult[1].animate.shift(UP * 0.09), run_time=1.34)
        self.at("everyday ideas together")
        self.play(child[1].animate.shift(DOWN * 0.30), run_time=0.43)
        self.play(child[0].animate.shift(RIGHT * 0.35), child[2].animate.shift(LEFT * 0.32),
                  adult[2].animate.shift(LEFT * 0.36), run_time=0.74)
        self.at("playing back a fixed")
        deck = recorder(4.23, 2.26, 0.77)
        self.play(FadeIn(deck), run_time=0.40)
        cross = strike(deck)
        self.play(Create(cross), run_time=0.40)
        self.play(FadeOut(deck), FadeOut(cross), run_time=0.53)
        self.finish()


class S11End(EndCard):
    LINE = "Memory rebuilds stories from stored pieces and everyday knowledge."
