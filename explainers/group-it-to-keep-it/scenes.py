"""A tabletop demonstration of familiar groups, recall cues, and chunking."""

from bp_parts import (
    EndCard, Ledger, NarratedScene, SpokenScene, TitleCard, boxed_label, caption, countdown,
    fit_text, question_card, scope_tag, swap,
)
from bp_style import BLUE, GOLD, GREEN, TEAL, TEXT, TITLE_FONT, M, T
from manim import (
    Arc, ArcBetweenPoints, BOLD, Circle, Create, Difference, DOWN, Dot, DR, Ellipse, FadeIn,
    FadeOut, GrowFromCenter, GrowFromEdge, Indicate, LaggedStart, LEFT, Line, ORIGIN, PI,
    Polygon, Rectangle, ReplacementTransform, RIGHT, RoundedRectangle,
    Sector, Star, Transform, UP, VGroup, VMobject, Write, always_redraw, linear,
    smooth, squish_rate_func,
)
import numpy as np


# Color map from the original film: amber for scattered items, teal for working
# memory, blue/green/purple for categories, gold for stored knowledge and links,
# coral for test design, and warm slate for the tabletop.
TABLE = "#29272E"
RIM = "#C5CBD1"
PAN = "#555761"
PAPER = "#F5F0E5"
CREAM = "#F0DFB8"
AMBER = "#F4B665"
PURPLE = "#A888E0"
CORAL = "#FC6255"
TEAL_TEXT = "#A2E9E9"
PAPER_AMBER = "#805015"
PAPER_GOLD = "#795B18"
MEMORY_INK = "#263C42"
TRAY_AT = (-2.63, -0.14, 0)
MEMORY_AT = (4.10, -0.39, 0)
TRAY_W, TRAY_H = 7.46, 5.78
CATEGORIES = ("Kitchen", "Art and desk", "Getting dressed")
GROUP_COLORS = (BLUE, GREEN, PURPLE)
MIXED = (
    "flashlight", "tennis ball", "hairbrush", "flowerpot",
    "cards", "sunglasses case", "sponge", "remote",
    "washcloth", "shell", "alarm clock", "yarn",
)
GROUPED = (
    "spoon", "cup", "napkin", "whisk",
    "crayon", "paintbrush", "ruler", "notebook",
    "sock", "mitten", "cap", "scarf",
)
MIXED_POSITIONS = (
    (-2.48, 1.30, -0.32), (-0.85, 1.34, 0.11), (0.84, 1.32, 0.44), (2.59, 1.28, -0.16),
    (-2.65, 0.04, 0.26), (-0.68, 0.00, -0.49), (0.87, -0.16, 0.30), (2.41, -0.13, -0.45),
    (-2.35, -1.51, -0.23), (-0.86, -1.39, 0.37), (0.83, -1.68, -0.18), (2.46, -1.44, 0.25),
)


def label(text, x, y, size=30, color=TEXT, **kwargs):
    return T(text, size, color, **kwargs).move_to([x, y, 0])


def panel(width, height, at, fill, edge=None, radius=0.2):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2.8 if edge else 0,
    ).move_to(at)


def tabletop(scene):
    scene.camera.background_color = TABLE
    scene.add(scope_tag(size=28, color=TEXT))


def sheet(at=TRAY_AT, width=TRAY_W, height=TRAY_H):
    """The same rimmed baking sheet appears in the wide and comparison views."""
    at = np.array(at)
    shadow = panel(width, height, at + DR * 0.075, "#1C1B21", radius=0.26)
    edge = panel(width, height, at, RIM, radius=0.26)
    well = panel(width - 0.31, height - 0.31, at, PAN, edge="#89919C")
    return VGroup(shadow, edge, well).set_z_index(-2)


def towel(reveal=0):
    """One cloth over the tray; the free edge rolls toward the back as it lifts."""
    x, y, _ = TRAY_AT
    top = y + 2.61
    bottom = top - (5.19 - reveal * 4.92)
    left, right = x - 3.49, x + 3.49
    corners = [
        [left, top - 0.05, 0], [left + 0.34, top + 0.03, 0],
        [x + 1.76, top + 0.02, 0], [right, top - 0.03, 0],
        [right + 0.02, bottom + 0.09, 0], [right - 0.44, bottom + 0.07, 0],
        [x + 1.48, bottom - 0.02, 0], [x - 0.55, bottom + 0.04, 0],
        [left + 0.35, bottom + 0.03, 0], [left - 0.02, bottom + 0.11, 0],
        [left, top - 0.05, 0],
    ]
    cloth = Polygon(*corners, stroke_color="#BBA37B", stroke_width=2, fill_color=CREAM, fill_opacity=1)
    seams = VGroup(*[
        Line([left + 0.22, bottom + offset, 0], [right - 0.19, bottom + offset, 0],
             color="#AB795D", stroke_width=width).set_opacity(0.72)
        for offset, width in ((0.13, 2.4), (0.19, 1.15))
    ])
    return VGroup(cloth, seams).set_z_index(2)


def question_mark():
    return label("?", TRAY_AT[0], 0.16, 144, TABLE, font=TITLE_FONT, weight=BOLD).set_z_index(3)


def memory_frame(named=False):
    frame = panel(4.08, 3.72, MEMORY_AT, MEMORY_INK, edge=TEAL, radius=0.29)
    frame.set_stroke(TEAL, width=4.0)
    name = label("working memory", MEMORY_AT[0], 0.98, 32, TEAL_TEXT, weight=BOLD).set_z_index(1)
    return VGroup(frame, name) if named else VGroup(frame)


def icon(name, color, size=0.75, at=ORIGIN, tilt=0.0):
    """Top-down household silhouettes with a small number of identifying marks."""
    def box(w, h, x=0, y=0, ink=color, rounding=0.08):
        return panel(w, h, [x, y, 0], ink, radius=rounding)

    def oval(w, h, x=0, y=0, ink=color):
        return Ellipse(width=w, height=h, color=ink, stroke_width=0, fill_opacity=1).move_to([x, y, 0])

    def poly(*points):
        return Polygon(*[[x, y, 0] for x, y in points], color=color, stroke_width=0, fill_opacity=1)

    def detail(x0, y0, x1, y1):
        return Line([x0, y0, 0], [x1, y1, 0], color=TABLE, stroke_width=1.7)

    if name == "flashlight":
        parts = (box(0.34, 0.93), box(0.63, 0.28, y=0.39), oval(0.13, 0.17, y=0.08, ink=TABLE))
    elif name == "tennis ball":
        parts = (oval(0.87, 0.87), ArcBetweenPoints([-0.32, 0.27, 0], [0.30, -0.30, 0], angle=1.55,
                                                   color=TABLE, stroke_width=2))
    elif name == "hairbrush":
        parts = (box(0.22, 0.58, y=-0.27), oval(0.62, 0.66, y=0.22),
                 *(oval(0.055, 0.055, x, y, TABLE) for x in (-0.15, 0, 0.15) for y in (0.10, 0.26, 0.40)))
    elif name == "flowerpot":
        parts = (poly((-0.39, 0.34), (0.39, 0.34), (0.25, -0.43), (-0.25, -0.43)),
                 box(0.94, 0.15, y=0.37), detail(-0.34, 0.25, 0.34, 0.25))
    elif name == "cards":
        parts = (box(0.58, 0.80, x=-0.14).rotate(0.26), box(0.57, 0.79, x=0.13, ink=TABLE),
                 box(0.48, 0.71, x=0.14), poly((0.14, 0.19), (0.28, 0), (0.14, -0.19), (0, 0)).set_color(TABLE))
    elif name == "sunglasses case":
        parts = (box(1.0, 0.51, rounding=0.24), detail(-0.39, -0.06, 0.39, -0.06))
    elif name == "sponge":
        parts = (box(0.91, 0.56, rounding=0.13),
                 *(oval(0.08, 0.061, x, y, TABLE) for x, y in ((-0.28, 0.06), (-0.14, -0.12), (0.21, -0.05), (0.10, 0.14), (0.31, 0.12))))
    elif name == "remote":
        parts = (box(0.39, 0.98, rounding=0.12), oval(0.13, 0.13, y=0.27, ink=TABLE),
                 *(oval(0.055, 0.055, x, y, TABLE) for x in (-0.082, 0.082) for y in (0.04, -0.11, -0.26)))
    elif name == "washcloth":
        parts = (box(0.96, 0.55, rounding=0.16),
                 ArcBetweenPoints([0.29, 0.19, 0], [0.26, -0.14, 0], angle=3.9, color=TABLE, stroke_width=1.9),
                 detail(-0.39, -0.14, 0.13, -0.14))
    elif name == "shell":
        parts = (poly((0, -0.38), (-0.4, -0.02), (-0.49, 0.18), (-0.38, 0.33), (-0.19, 0.43), (0.02, 0.46),
                      (0.26, 0.41), (0.43, 0.28), (0.47, 0.13), (0.34, -0.04)),
                 *(detail(0, -0.27, x, y) for x, y in ((-0.31, 0.21), (-0.15, 0.32), (0.08, 0.34), (0.29, 0.24))))
    elif name == "alarm clock":
        parts = (oval(0.75, 0.75), oval(0.31, 0.20, -0.30, 0.34), oval(0.31, 0.20, 0.30, 0.34),
                 box(0.13, 0.20, -0.22, -0.32), box(0.13, 0.20, 0.22, -0.32),
                 detail(0, 0, 0, 0.21), detail(0, 0, 0.16, -0.12))
    elif name == "yarn":
        parts = (oval(0.83, 0.78), detail(-0.29, 0.19, 0.28, -0.14), detail(-0.21, 0.28, 0.34, -0.04),
                 detail(-0.35, 0.08, 0.22, -0.24),
                 ArcBetweenPoints([0.27, -0.24, 0], [0.54, -0.41, 0], angle=1.4, color=color, stroke_width=3.2))
    elif name == "spoon":
        parts = (box(0.18, 0.63, y=-0.25), oval(0.43, 0.53, y=0.29))
    elif name == "cup":
        handle = oval(0.41, 0.40, x=0.29)
        parts = (handle, oval(0.20, 0.22, x=0.32, ink=TABLE),
                 poly((-0.38, 0.36), (0.28, 0.36), (0.19, -0.40), (-0.29, -0.40)),
                 oval(0.65, 0.16, -0.05, 0.36), oval(0.48, 0.07, -0.05, 0.37, TABLE))
    elif name == "napkin":
        parts = (box(0.74, 0.70, rounding=0.055), detail(-0.23, 0.22, 0.23, -0.22),
                 detail(0.22, 0.10, 0.22, -0.22))
    elif name == "whisk":
        loops = VGroup(*[Ellipse(width=w, height=0.58, color=color, stroke_width=2.3).move_to([0, 0.25, 0])
                         for w in (0.47, 0.26, 0.09)])
        parts = (box(0.15, 0.61, y=-0.25), loops)
    elif name == "crayon":
        parts = (box(0.29, 0.69, y=-0.12), poly((-0.14, 0.20), (0.14, 0.20), (0, 0.48)),
                 detail(-0.13, 0.11, 0.13, 0.11), detail(-0.13, -0.35, 0.13, -0.35))
    elif name == "paintbrush":
        parts = (box(0.15, 0.68, y=-0.18), oval(0.30, 0.39, y=0.33), detail(-0.11, 0.21, 0.11, 0.21))
    elif name == "ruler":
        parts = (box(0.34, 1.0, rounding=0.03),
                 *(detail(-0.13, y, 0.03 if i % 2 == 0 else -0.02, y)
                   for i, y in enumerate((-0.34, -0.21, -0.08, 0.05, 0.18, 0.31))))
    elif name == "notebook":
        parts = (box(0.67, 0.84), detail(-0.20, -0.35, -0.20, 0.35),
                 detail(-0.03, 0.17, 0.20, 0.17), detail(-0.03, 0.06, 0.20, 0.06))
    elif name == "sock":
        parts = (box(0.35, 0.72, x=-0.11, y=0.14), box(0.63, 0.29, x=0.033, y=-0.23, rounding=0.14),
                 detail(-0.26, 0.34, 0.04, 0.34))
    elif name == "mitten":
        parts = (oval(0.50, 0.68, x=0.06, y=0.14), oval(0.22, 0.40, x=-0.19, y=0.06).rotate(0.38),
                 box(0.38, 0.29, x=0.04, y=-0.26), detail(-0.12, -0.28, 0.20, -0.28))
    elif name == "cap":
        parts = (oval(0.76, 0.53, x=-0.09, y=0.07), box(0.99, 0.17, x=0.05, y=-0.13),
                 ArcBetweenPoints([-0.07, 0.30, 0], [0.11, -0.04, 0], angle=-0.85, color=TABLE, stroke_width=1.6))
    elif name == "scarf":
        parts = (box(0.27, 0.84, x=-0.16, y=-0.05), box(0.27, 0.61, x=0.16, y=0.04),
                 box(0.58, 0.25, y=0.30), detail(-0.17, -0.45, -0.17, -0.31), detail(0.16, -0.25, 0.16, -0.14))
    else:
        raise ValueError(f"Unknown household object: {name}")
    silhouette = VGroup(*parts)
    silhouette.scale(size / max(silhouette.width, silhouette.height)).rotate(tilt).move_to(at)
    return silhouette


def paper_strip():
    backing = panel(TRAY_W, 4.94, TRAY_AT, PAPER, radius=0.15)
    shadow = panel(TRAY_W, 4.94, np.array(TRAY_AT) + DR * 0.08, "#19191E", radius=0.15)
    return VGroup(shadow, backing).set_z_index(-2)


def bracket(left, right, y):
    return VMobject(color=PAPER_GOLD, stroke_width=3.8).set_points_as_corners(
        [[left, y - 0.19, 0], [left, y, 0], [right, y, 0], [right, y - 0.19, 0]],
    )


def shape_token(kind, hue, at, size=0.73):
    if kind == 0:
        shape = Circle(radius=0.5, color=hue, stroke_width=0, fill_opacity=1)
    elif kind == 1:
        shape = Star(outer_radius=0.52, inner_radius=0.25, color=hue, stroke_width=0, fill_opacity=1)
    else:
        shape = VMobject(color=hue, stroke_width=0, fill_opacity=1)
        shape.start_new_path([0, -0.46, 0])
        shape.add_cubic_bezier_curve_to([-0.79, 0.06, 0], [-0.49, 0.67, 0], [0, 0.29, 0])
        shape.add_cubic_bezier_curve_to([0.49, 0.67, 0], [0.79, 0.06, 0], [0, -0.46, 0])
        shape.close_path()
    return shape.scale_to_fit_height(size).move_to(at)


def mixed_items(names=MIXED, at=TRAY_AT, compact=False, color=AMBER):
    """The same scatter layout at the two tabletop viewing scales."""
    x, y, _ = at
    sx, sy, size = (0.81, 0.86, 0.73) if compact else (1, 1, 1.02)
    return VGroup(*[
        icon(name, color, size, [x + dx * sx, y + dy * sy, 0], tilt)
        for name, (dx, dy, tilt) in zip(names, MIXED_POSITIONS)
    ])


def category(index, names, at=TRAY_AT, compact=False, focus=False):
    """A group backing, its four silhouettes, and its label at the wide scale."""
    x, y, _ = at
    color = GROUP_COLORS[index]
    ink = ("#344D58", "#3C5146", "#484157")[index]
    if focus:
        width, height = 6.74, 4.64
        positions = [(-1.58, 0.54), (1.58, 0.54), (-1.58, -1.14), (1.58, -1.14)]
        size = 1.35
    else:
        y += (1.26 - 1.26 * index) if compact else (1.61 - 1.61 * index)
        width, height = (5.52, 1.07) if compact else (6.74, 1.30)
        xs = (-1.95, -0.65, 0.65, 1.95) if compact else (-0.49, 0.59, 1.67, 2.75)
        positions = [(dx, 0) for dx in xs]
        size = 0.75 if compact else 0.91
    backing = panel(width, height, [x, y, 0], ink, edge=color, radius=0.17)
    items = VGroup(*[
        icon(name, color, size, [x + dx, y + dy, 0], tilt=-0.10)
        for name, (dx, dy) in zip(names, positions)
    ])
    picture = VGroup(backing, items)
    if not compact:
        heading = CATEGORIES[index] if focus else ("Kitchen", "Art and\ndesk", "Getting\ndressed")[index]
        picture.add(label(heading, x if focus else x - 2.02, y + 1.69 if focus else y,
                          42 if focus else 30, color, weight=BOLD, line_spacing=0.9))
    return picture


def grouped_items(names=GROUPED, at=TRAY_AT, compact=False):
    return VGroup(*[category(i, names[i * 4:i * 4 + 4], at, compact) for i in range(3)])


def kitchen_focus():
    focus = category(0, GROUPED[:4], focus=True)
    focus[0].set_z_index(-1)
    return focus


def stored_knowledge():
    cloud = boxed_label("stored knowledge", GOLD, size=31, pad=0.34, corner_radius=0.46)
    cloud.box.set_fill("#493C2B", opacity=1)
    return cloud.move_to([4.10, 2.53, 0])


def knowledge_link():
    return ArcBetweenPoints([1.91, 2.50, 0], [0.76, 1.37, 0], angle=0.84,
                            color=GOLD, stroke_width=5)


def viewing_timer(seconds, at, narrow=False):
    words = T("20 seconds\nhands off" if narrow else "20 seconds, hands off",
              31, GOLD, weight=BOLD, line_spacing=0.9)
    face = Circle(radius=0.43, color="#493C2B", fill_opacity=1, stroke_width=0)
    VGroup(face, words).arrange(RIGHT, buff=0.28).move_to(at)
    # A clock face gives the hands-off timing cue enough area to read at draft size.
    ring, run = countdown(seconds, center=face.get_center(), radius=0.37, color=GOLD)
    sweep = always_redraw(lambda: Sector(
        radius=0.29, start_angle=PI / 2, angle=max(run.mobject.get_value(), 0.001) * 2 * PI,
        arc_center=face.get_center(), color=GOLD, fill_opacity=1, stroke_width=0,
    ))
    return VGroup(face, sweep, ring, words), run


def count_field():
    field = label("remembered count", 4.10, -0.25, 30, TEAL_TEXT)
    blank = Line([3.27, -0.90, 0], [4.93, -0.90, 0], color=TEAL_TEXT, stroke_width=3)
    return VGroup(field, blank)


PHONE_DIGITS = "2025550146"


def phone_row(y, spaced=False):
    x = TRAY_AT[0]
    offsets = (-2.86, -2.32, -1.78, -0.81, -0.27, 0.27, 1.24, 1.78, 2.32, 2.86)
    if not spaced:
        offsets = np.linspace(-2.85, 2.85, 10)
    return VGroup(*[M(digit, 45, PAPER_AMBER, weight=BOLD).move_to([x + dx, y, 0])
                    for digit, dx in zip(PHONE_DIGITS, offsets)])


def phone_brackets(row, y):
    return VGroup(*[bracket(row[a].get_left()[0] - 0.15, row[b].get_right()[0] + 0.15, y)
                    for a, b in ((0, 2), (3, 5), (6, 9))])


def chunking_label():
    term = boxed_label("chunking", PAPER_GOLD, size=43, pad=0.25, min_size=28)
    term.box.set_fill("#E6D6AC", opacity=1)
    return term.move_to([-2.63, 1.62, 0])


def grouped_phone_backing():
    return panel(6.54, 1.14, [-2.63, 0.36, 0], "#E9DBB9", radius=0.13).set_z_index(-1)


def separate_digits_label():
    return label("10 separate digits", -2.63, -1.67, 32, PAPER_AMBER)


def shape_triples(at=TRAY_AT, mini=False):
    x, y, _ = at
    offsets = (-2.72, -1.77, -0.82, 0.82, 1.77, 2.72) if not mini else (-0.57, 0, 0.57)
    return VGroup(*[shape_token(i % 3, GOLD if mini else PAPER_AMBER, [x + dx, y, 0],
                                size=0.43 if mini else 0.80) for i, dx in enumerate(offsets)])


def pattern_backings(shapes, revealed):
    ink = "#DCC088" if revealed else "#EBDBB9"
    return VGroup(*[panel(3.18, 1.53, triple[1], ink, radius=0.25).set_z_index(-1)
                    for triple in (shapes[:3], shapes[3:])])


COMPARE_LEFT = (-3.27, 0.27, 0)
COMPARE_RIGHT = (3.27, 0.27, 0)
FIRST_SET_GROUPS = (2, 8, 6, 5, 0, 7, 10, 4, 1, 3, 9, 11)
SECOND_SET_SCATTER = (5, 2, 8, 11, 0, 10, 6, 3, 9, 4, 1, 7)


def compare_trays():
    trays = VGroup(sheet(COMPARE_LEFT, 6.20, 4.33), sheet(COMPARE_RIGHT, 6.20, 4.33))
    scattered = mixed_items(at=COMPARE_LEFT, compact=True)
    groups = grouped_items(at=COMPARE_RIGHT, compact=True)
    return trays, scattered, groups


def regrouped_trays():
    first = grouped_items(tuple(MIXED[i] for i in FIRST_SET_GROUPS), COMPARE_LEFT, compact=True)
    # The positional change, as well as the missing category backings, shows the scatter.
    x, y, _ = COMPARE_RIGHT
    scatter_positions = [(x + dx * 0.81, y + dy * 0.86, 0) for dx, dy, _ in MIXED_POSITIONS]
    second = VGroup(*[icon(GROUPED[i], GROUP_COLORS[i // 4], 0.73, p, tilt)
                       for i, p, (_, _, tilt) in zip(SECOND_SET_SCATTER, scatter_positions, MIXED_POSITIONS)])
    return first, second


def recall_bars(lengths=(2.36, 4.52)):
    """Neutral schematic bars, stacked on a common left baseline."""
    x0 = -2.29
    baseline = Line([x0, -3.42, 0], [x0, -2.18, 0], color=TEXT, stroke_width=3)
    bars = VGroup(*[
        Rectangle(width=length, height=0.34, stroke_width=0, fill_color=TEXT, fill_opacity=1)
        .move_to([x0 + length / 2, y, 0]) for length, y in zip(lengths, (-2.56, -3.05))
    ])
    return VGroup(baseline, bars)


def predict_card():
    q = question_card("Does one try prove it?", ("Yes", "Not yet"), y=3.12,
                      left=-5.73, size=39, chip_size=30)
    q.chips.arrange(RIGHT, buff=0.43).move_to([3.43, 3.12, 0])
    for choice in q.chips:
        choice[0].set_fill(TABLE, opacity=1)
    q.plate = panel(12.30, 1.0, [0, 3.12, 0], "#675443", radius=0.18)
    q.add_to_back(q.plate)
    return q


def prediction_world():
    return *compare_trays(), recall_bars(), predict_card()


def caution(text):
    tag = boxed_label(text, CORAL, size=33, pad=0.26)
    tag.box.set_fill("#482E36", opacity=1)
    return tag.move_to([0, 3.12, 0])


def design_result():
    return caption("demonstration, not proof", 38, CORAL, y=3.17).set_x(0)


def outcomes():
    """Two possible patterns on the chart, with tray identities shown only here."""
    paper = panel(5.22, 4.28, [4.01, -0.08, 0], PAPER, radius=0.19).set_z_index(-1)
    ledger = Ledger(
        [("Scattered", "", PAPER_AMBER), ("Grouped", "", "#227076")],
        top_left=(1.64, 0.82), key_w=2.02, width=4.45, row_h=1.48, size=30,
    )
    # The chart records relative counts without asserting any measured scores.
    scale = Line([3.72, -1.14, 0], [3.72, 1.30, 0], color=PAN, stroke_width=2.5)
    bars = VGroup(*[
        Rectangle(width=w, height=0.40, stroke_width=0, fill_color=col, fill_opacity=1)
        .move_to([3.72 + w / 2, y, 0])
        for w, col, y in ((2.23, PAPER_AMBER, 0.82), (0.76, "#227076", -0.66))
    ])
    return paper, ledger, scale, bars


def seat(name, y, color):
    token = Circle(radius=0.40, color=color, stroke_width=3.2, fill_opacity=0.14)
    person = VGroup(Dot(UP * 0.11, radius=0.085, color=color),
                    Arc(radius=0.17, start_angle=0, angle=PI, color=color, stroke_width=3).shift(DOWN * 0.18))
    return VGroup(token, person, label(name, 1.58, 0, 32, color)).move_to([3.93, y, 0])


class S00Hook(SpokenScene):
    def construct(self):
        tabletop(self)
        cloth, mark, items = towel(), question_mark(), mixed_items()
        self.add(sheet(), memory_frame(), items, cloth)
        self.at("Can sorting")
        self.play(Write(mark), run_time=1.35)
        self.at("under here")
        self.play(Transform(cloth, towel(0.16)), run_time=2.05)
        self.at("hide under")
        self.play(Transform(cloth, towel()), run_time=1.37)

        self.at("Seeing a tray")
        self.play(FadeOut(mark), run_time=0.26)
        self.play(Transform(cloth, towel(1)), run_time=0.99)
        count = label("12 mixed items", -2.63, 3.30, 35, AMBER, weight=BOLD)
        self.at("sight feels", lead=0.06)
        self.play(FadeIn(count), run_time=0.56)
        self.at("Once the towel")
        self.play(Transform(cloth, towel()), FadeOut(count), run_time=1.24)
        self.at("holding every separate")
        echoes = VGroup(*[items[i].copy().set_z_index(3) for i in (2, 7, 10)])
        self.add(echoes)
        self.play(LaggedStart(*[FadeOut(ghost, shift=RIGHT * 1.12 + UP * 0.32)
                                for ghost in echoes], lag_ratio=0.34), run_time=1.95)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Group It to Keep It"
    TITLE = "Group It to Keep It: How Grouping Helps"

    def construct(self):
        tabletop(self)
        self.add(sheet(), towel(), memory_frame())
        title = fit_text(self.TITLE, max_w=11.5, size=46, min_size=38,
                         font=TITLE_FONT, max_lines=2).move_to([0, 0.39, 0])
        overlay = panel(12.35, 1.68, [0, 0.39, 0], "#302A31", edge=GOLD, radius=0.23)
        # The title belongs to the tabletop and clears before the lesson resumes.
        overlay.set_z_index(4)
        title.set_z_index(5)
        self.play(FadeIn(overlay), run_time=0.32)
        self.play(FadeIn(title), run_time=0.44)
        self.wait(0.82)
        self.play(FadeOut(title), FadeOut(overlay), run_time=0.42)


class S02WorkingMemory(SpokenScene):
    def construct(self):
        tabletop(self)
        cloth = towel()
        memory = memory_frame()
        name = memory_frame(named=True)[1]
        self.add(sheet(), cloth, memory)
        self.at("a small holding")
        self.play(memory[0].animate.set_stroke(TEAL_TEXT, width=6).set_fill("#2C4C53"), run_time=1.38)
        self.at("working memory")
        self.play(FadeIn(name), memory[0].animate.set_stroke(TEAL, width=4).set_fill(MEMORY_INK), run_time=0.82)

        grocery = boxed_label("grocery list", TEAL_TEXT, size=35, pad=0.27).move_to([4.10, -0.24, 0])
        house = boxed_label("house number", TEAL_TEXT, size=35, pad=0.27).move_to(grocery)
        self.at("short grocery list")
        self.play(FadeIn(grocery, shift=UP * 0.25), run_time=0.48)
        self.at("house number")
        self.play(swap(grocery, house, run_time=0.78))
        ready = label("keeps details ready", 4.10, -1.30, 30, TEAL_TEXT)
        self.at("keeps details ready")
        self.play(FadeIn(ready), house[0].animate.set_fill("#356067", opacity=1), run_time=0.80)
        self.at("while you use")
        self.play(FadeOut(house), FadeOut(ready), run_time=0.90)

        self.at("Twelve scattered objects")
        heap = mixed_items(compact=True).scale(0.72).move_to([-1.73, -0.9, 0]).set_z_index(3)
        self.play(FadeIn(heap), run_time=0.34)
        self.play(heap.animate.move_to([4.10, -0.72, 0]),
                  memory[0].animate.set_stroke(TEAL_TEXT, width=6), run_time=1.27)
        self.play(FadeOut(heap), memory[0].animate.set_stroke(TEAL, width=4), run_time=0.78)
        self.finish()


class S03GroupedTray(SpokenScene):
    def construct(self):
        tabletop(self)
        memory, cloth = memory_frame(named=True), towel()
        zones = grouped_items()
        self.add(sheet(), cloth, memory)
        self.at("Now picture")
        self.play(Transform(cloth, towel(1)), run_time=1.75)
        self.at("three familiar groups")
        self.play(LaggedStart(*[FadeIn(zone[0]) for zone in zones], lag_ratio=0.40), run_time=1.55)
        for phrase, zone in zip(("kitchen", "art and desk", "getting dressed"), zones):
            self.at(phrase, lead=0.49)
            self.play(FadeIn(zone[1], shift=UP * 0.12), run_time=0.36)
            self.play(FadeIn(zone[2]), run_time=0.31)
        self.at("Guess first", lead=1.05)
        self.play(*[FadeOut(zone[2]) for zone in zones], run_time=0.25)
        self.play(Transform(cloth, towel()), run_time=0.84)

        self.at("first", lead=0.0)
        mark = question_mark()
        self.play(Write(mark), run_time=0.82)
        self.at("20 seconds")
        timer, run = viewing_timer(1.58, (4.08, 2.52, 0), narrow=True)
        self.play(FadeOut(mark), run_time=0.24)
        self.play(Transform(cloth, towel(1)), FadeIn(timer), run_time=0.70)
        self.play(run, LaggedStart(*[FadeIn(zone[2]) for zone in zones],
                                    lag_ratio=0.21, run_time=0.65))
        self.play(*[FadeOut(zone[2]) for zone in zones], run_time=0.25)
        self.at("Cover the tray", lead=0.0)
        self.play(Transform(cloth, towel()), FadeOut(timer), run_time=1.07)
        self.at("count what you")
        self.play(FadeIn(count_field()), run_time=0.69)
        self.finish()


class S04CategoryHints(SpokenScene):
    def construct(self):
        tabletop(self)
        memory, cloth, field = memory_frame(named=True), towel(), count_field()
        zones = grouped_items()
        self.add(sheet(), *[VGroup(zone[0], zone[1]) for zone in zones], cloth, memory, field)
        self.at("Then how can")
        self.play(Transform(cloth, towel(1)), FadeOut(field), run_time=1.05)
        self.at("sorting help", lead=0.0)
        self.play(FadeOut(zones[1][0]), FadeOut(zones[1][1]),
                  FadeOut(zones[2][0]), FadeOut(zones[2][1]), run_time=0.72)
        focus = kitchen_focus()
        zones[0][0].set_z_index(-1)
        self.at("Familiar groups link")
        self.play(Transform(zones[0][0], focus[0]), Transform(zones[0][1], focus[1]), run_time=1.60)
        self.play(FadeIn(focus[2]), run_time=0.43)
        cloud = stored_knowledge()
        self.at("things you already")
        self.play(FadeIn(cloud.box), run_time=0.62)
        self.at("stored knowledge")
        self.play(FadeIn(cloud.label), run_time=0.57)

        link = knowledge_link()
        self.at("Thinking of Kitchen")
        self.play(Create(link), zones[0][0].animate.set_fill("#282E38"),
                  zones[0][1].animate.fade(0.75), run_time=0.90)
        self.at("gives you a hint", lead=0.0)
        hint = label("hint", 1.50, 3.08, 29, GOLD)
        self.play(FadeIn(hint), run_time=0.50)
        previous = None
        for word, item, recalled in zip(("spoon", "cup", "napkin", "whisk"), zones[0][1], focus[1]):
            self.at(word, lead=0.14)
            glow = panel(2.06, 1.48, item, "#416379", radius=0.23).set_z_index(-0.2)
            actions = [FadeIn(glow), Transform(item, recalled)]
            if previous is not None:
                actions.append(FadeOut(previous))
            self.play(*actions, run_time=0.48)
            previous = glow
        self.at("The way you sort")
        self.play(FadeOut(hint), FadeOut(previous), zones[0][0].animate.set_fill("#385968", opacity=1)
                  .set_stroke(BLUE, width=4.5), run_time=1.27)
        self.finish()


class S05ChunkingIntro(SpokenScene):
    def construct(self):
        tabletop(self)
        tray, focus, cloth = sheet(), kitchen_focus(), towel(1)
        focus[0].set_fill("#385968", opacity=1).set_stroke(BLUE, width=4.5)
        self.add(tray, focus, cloth, memory_frame(named=True), stored_knowledge(), knowledge_link())
        self.at("Familiar patterns")
        self.play(FadeOut(cloth), run_time=0.63)
        self.at("can also help")
        self.play(FadeOut(focus[2]), run_time=0.47)
        self.at("grouping separate pieces")
        self.play(FadeOut(focus[:2]), run_time=1.30)
        self.at("into fewer parts")
        paper = paper_strip()
        self.play(ReplacementTransform(tray, paper), run_time=1.83)
        self.at("called chunking", lead=0.63)
        term = chunking_label()
        self.play(FadeIn(term), run_time=1.10)

        self.at("a phone number", lead=0.55)
        row = phone_row(0.12)
        self.play(Write(row), run_time=0.97)
        self.at("short parts")
        spaced = phone_row(0.12, spaced=True)
        self.play(Transform(row, spaced), run_time=0.70)
        self.play(LaggedStart(*[Create(brace) for brace in phone_brackets(spaced, 0.80)],
                              lag_ratio=0.32), run_time=0.91)
        self.at("Fewer parts are")
        emphasis = grouped_phone_backing()
        self.play(FadeIn(emphasis), run_time=0.71)
        self.at("10 separate digits", lead=0.44)
        separate = phone_row(-0.91)
        self.play(Write(separate), run_time=0.85)
        note = separate_digits_label()
        self.play(FadeIn(note), run_time=0.52)
        self.finish()


class S06WordsAndShapes(SpokenScene):
    def construct(self):
        tabletop(self)
        paper, memory = paper_strip(), memory_frame(named=True)
        self.add(paper, memory)
        row = phone_row(0.12, spaced=True)
        example = VGroup(row, phone_brackets(row, 0.80), phone_row(-0.91),
                         chunking_label(), separate_digits_label(), grouped_phone_backing(),
                         stored_knowledge(), knowledge_link())
        self.add(example)
        self.at("on paper strips")
        self.play(FadeOut(example), run_time=0.91)
        self.at("letters or shapes")
        preview = shape_token(1, PAPER_AMBER, TRAY_AT, size=1.70)
        self.play(GrowFromCenter(preview), run_time=0.82)
        self.at("For readers")
        self.play(FadeOut(preview), run_time=0.68)
        letters = VGroup(*[
            label(letter, -2.63 + dx, -0.25, 93, PAPER_AMBER, weight=BOLD)
            for letter, dx in zip("CAT", (-1.46, 0, 1.46))
        ])
        self.at("three letters", lead=0.38)
        self.play(LaggedStart(*[FadeIn(letter) for letter in letters], lag_ratio=0.19), run_time=0.68)
        for word, letter in zip(("letters c", "a and t", "t into"), letters):
            self.at(word, lead=0.04)
            self.play(Indicate(letter, color=PAPER_GOLD, scale_factor=1.12), run_time=0.40)
        self.at("one familiar word")
        brace = bracket(letters.get_left()[0] - 0.25, letters.get_right()[0] + 0.25, 0.78)
        self.play(Create(brace), run_time=0.75)
        familiar = label("1 familiar word", -2.63, 1.38, 41, PAPER_GOLD, weight=BOLD)
        self.at("word cat")
        self.play(FadeIn(familiar), run_time=0.60)

        self.at("can try shapes")
        self.play(FadeOut(letters), FadeOut(brace), FadeOut(familiar), run_time=0.42)
        self.at("try shapes", lead=0.04)
        shapes = shape_triples()
        self.play(LaggedStart(*[GrowFromCenter(shape) for shape in shapes], lag_ratio=0.22), run_time=1.62)
        self.at("Repeating shapes")
        highlights = pattern_backings(shapes, revealed=False)
        self.play(FadeIn(highlights), run_time=0.54)
        for i, phrase in enumerate(("circle", "star", "heart")):
            self.at(phrase, lead=0.23)
            self.play(*[Indicate(shapes[j], color=PAPER_GOLD, scale_factor=1.09) for j in (i, i + 3)],
                      run_time=0.30)
        self.at("make a pattern", lead=0.0)
        self.play(LaggedStart(*[back.animate.set_fill("#DCC088", opacity=1) for back in highlights],
                              lag_ratio=0.58), run_time=1.16)
        self.finish()


class S07PredictQuestion(SpokenScene):
    def construct(self):
        tabletop(self)
        trays, scattered, groups, bars, question = prediction_world()
        paper, shapes, memory = paper_strip(), shape_triples(), memory_frame(named=True)
        highlights = pattern_backings(shapes, revealed=True)
        self.add(paper, highlights, shapes, memory)
        self.at("running both tray")
        self.play(FadeOut(VGroup(highlights, shapes)), FadeOut(memory), run_time=0.54)
        self.play(ReplacementTransform(paper, trays[0]), FadeIn(trays[1]), run_time=0.89)
        self.play(FadeIn(scattered), FadeIn(groups), run_time=0.79)

        self.at("20 seconds")
        timer, run = viewing_timer(2.65, (0, -2.79, 0))
        self.play(FadeIn(timer), run_time=0.43)
        self.play(run)

        self.at("you remember more")
        self.play(FadeOut(timer), Create(bars[0]), run_time=0.37)
        self.play(LaggedStart(*[GrowFromEdge(bar, LEFT) for bar in bars[1]],
                              lag_ratio=0.46), run_time=1.46)
        self.at("Does that single")
        question.plate.set_fill("#383035")
        self.play(FadeIn(question.plate), run_time=0.57)
        self.play(FadeIn(question.question), run_time=0.86)
        self.at("grouping cause the")
        self.play(FadeIn(question.chips[0]), run_time=0.68)
        self.at("the difference", lead=0.0)
        self.play(FadeIn(question.chips[1]), question.plate.animate.set_fill("#675443"),
                  run_time=1.53, rate_func=linear)
        self.finish()


class S08PredictPause(NarratedScene):
    def construct(self):
        tabletop(self)
        self.add(*prediction_world())
        self.wait(4.5)


class S09PredictReveal(SpokenScene):
    def construct(self):
        tabletop(self)
        trays, mixed, groups, bars, question = prediction_world()
        self.add(trays, mixed, groups, bars, question)
        self.at("Not by itself")
        answer = question.chips[1]
        self.play(answer[0].animate.set_fill(CORAL, opacity=1).set_stroke(CORAL, width=4),
                  answer[1].animate.set_color(TABLE),
                  question.plate.animate.set_fill("#342738"), run_time=0.32, rate_func=linear)
        self.at("Even with steady")
        self.play(FadeOut(question), run_time=0.65)

        different, order = caution("different objects"), caution("round order")
        self.at("the objects changed")
        self.play(FadeIn(different), trays[0][2].animate.set_fill("#67554B"),
                  trays[1][2].animate.set_fill("#575468"), run_time=0.91)
        self.at("trace second")
        self.play(swap(different, order, run_time=0.89),
                  trays[0][2].animate.set_fill(PAN), trays[1][1].animate.set_fill("#DED5EB"), run_time=0.90)
        self.at("stand out more")
        self.play(FadeOut(order), Indicate(mixed[1], color="#FFF0C9", scale_factor=1.25), run_time=0.82)
        moon = Difference(Circle(radius=0.48), Circle(radius=0.43).shift(UP * 0.22 + RIGHT * 0.17),
                          color=CORAL, fill_opacity=1, stroke_width=0).move_to([4.97, 3.13, 0])
        self.at("tiredness may")
        self.play(FadeIn(moon), trays[1][2].animate.set_fill("#474454"), run_time=0.93)

        self.at("change what comes")
        self.play(Transform(bars, recall_bars((3.36, 3.36))), run_time=1.44)
        self.at("Memory varies across")
        self.play(Transform(bars, recall_bars((4.58, 2.12))), FadeOut(moon),
                  trays[1][1].animate.set_fill(RIM), trays[1][2].animate.set_fill(PAN), run_time=1.44)
        self.play(Transform(bars, recall_bars((2.93, 3.91))), run_time=1.34)
        self.at("a demonstration")
        self.play(FadeIn(design_result()), run_time=0.78)
        self.finish()


class S10TablePlay(SpokenScene):
    def construct(self):
        tabletop(self)
        trays, mixed, groups = compare_trays()
        bars, result = recall_bars((2.93, 3.91)), design_result()
        self.add(trays, mixed, groups, bars, result)
        useful = caption("useful data", 38, GOLD, y=3.17).set_x(0)
        self.at("A tie")
        self.play(swap(result, useful, run_time=0.93), Transform(bars, recall_bars((3.35, 3.35))), run_time=0.90)
        self.at("a higher count")
        self.play(FadeOut(mixed), FadeOut(groups), run_time=0.48)
        tray, cloth = sheet(), towel()
        paper, ledger, scale, chart_bars = outcomes()
        # The bars pass below the left rim before the baking sheet expands.
        self.play(ReplacementTransform(trays[0], tray, rate_func=squish_rate_func(smooth, 0.40, 1)),
                  ReplacementTransform(trays[1], paper),
                  Transform(bars, VGroup(scale, chart_bars), path_arc=1.30), run_time=0.93)
        self.play(FadeIn(cloth), run_time=1.02)
        self.play(ledger.reveal(0), ledger.reveal(1), run_time=0.68)

        self.at("Treat the chart")
        record = caption("science record", 38, GOLD, y=3.17).set_x(0)
        self.play(swap(useful, record, run_time=0.80))
        self.at("never a quiz")
        self.play(paper.animate.set_fill("#FFFAEE"), run_time=0.86)
        self.at("Swap roles")
        self.play(FadeOut(paper), FadeOut(ledger.everything()), FadeOut(bars),
                  FadeOut(record), run_time=0.40)
        child, adult = seat("child", 1.10, BLUE), seat("grown-up", -1.02, GREEN)
        self.play(FadeIn(child), FadeIn(adult), run_time=0.39)
        self.play(Transform(child, seat("child", -1.02, BLUE), path_arc=-1.1),
                  Transform(adult, seat("grown-up", 1.10, GREEN), path_arc=-1.1), run_time=0.89)
        self.at("miss items")
        echoes = [icon(name, AMBER, 0.65, [x, 0.04, 0])
                  for name, x in zip(("flashlight", "tennis ball", "shell"), (2.90, 4.10, 5.30))]
        self.play(FadeIn(VGroup(*echoes)), run_time=0.53)
        self.play(FadeOut(echoes[-1], shift=RIGHT * 0.34), run_time=0.54)

        self.at("Another day")
        new_trays, original_first, original_second = compare_trays()
        first, second = regrouped_trays()
        self.play(FadeOut(child), FadeOut(adult), FadeOut(cloth), FadeOut(VGroup(*echoes[:-1])),
                  ReplacementTransform(tray, new_trays[0]), FadeIn(new_trays[1]), run_time=0.67)
        tag = caption("swap sets and order", 38, CORAL, y=3.17).set_x(0)
        self.add(original_first, original_second)
        new_first_items = [obj for zone in first for obj in zone[1]]
        self.at("group the first")
        self.play(FadeIn(tag), *[FadeIn(zone[0].set_z_index(-1)) for zone in first],
                  *[Transform(original_first[i], target)
                    for i, target in zip(FIRST_SET_GROUPS, new_first_items)], run_time=1.05)
        self.at("scatter the second")
        second_items = [obj for zone in original_second for obj in zone[1]]
        self.play(*[FadeOut(zone[0]) for zone in original_second],
                  *[Transform(second_items[i], target) for i, target in zip(SECOND_SET_SCATTER, second)],
                  run_time=1.22)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        tabletop(self)
        tray, zones = sheet(), grouped_items()
        memory, cloud, link = memory_frame(named=True), stored_knowledge(), knowledge_link()
        self.add(tray, memory)
        self.at("when you sort", lead=0.38)
        self.play(LaggedStart(*[FadeIn(zone) for zone in zones], lag_ratio=0.62), run_time=1.62)
        self.at("patterns your brain")
        self.play(FadeIn(cloud), Create(link), run_time=0.91)
        self.play(memory[0].animate.set_fill("#344C48"), run_time=1.14)
        examples = (
            icon("spoon", BLUE, 0.85, [3.20, -0.56, 0], -0.70),
            label("CAT", 4.70, -0.56, 36, GOLD, weight=BOLD),
            shape_triples([4.10, -1.47, 0], mini=True),
        )
        for phrase, example in zip(("Groups of objects", "familiar words", "repeating shapes"), examples):
            self.at(phrase)
            self.play(FadeIn(example, shift=RIGHT * 0.44), run_time=0.72)
        self.at("can help you remember")
        self.play(memory[0].animate.set_fill("#355359").set_stroke(TEAL_TEXT, width=6), run_time=1.16)
        self.at("predict first")
        self.play(FadeOut(VGroup(*[zone[2] for zone in zones])), run_time=0.26)
        cloth, mark = towel(1), question_mark()
        self.add(cloth)
        self.play(FadeOut(link), FadeOut(VGroup(*examples)), Transform(cloth, towel()), run_time=0.48)
        self.play(FadeIn(mark), run_time=0.34)
        self.at("lift the towel")
        self.play(FadeOut(mark), run_time=0.24)
        self.play(Transform(cloth, towel(0.39)), run_time=0.85)
        self.at("see what comes")
        self.play(Transform(cloth, towel(0.60)), run_time=1.02)
        self.finish()


class S12End(EndCard):
    LINE = "Familiar patterns can help you remember more."
