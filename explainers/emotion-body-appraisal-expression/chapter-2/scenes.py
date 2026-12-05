"""Reading Faces, Testing Smiles — the hallway and the facial-feedback studies."""

from bp_parts import *

# Colour map: GOLD/amber = arousal, BLUE = appraisal/context, TEAL = visible
# expression, VIOLET = reported experience, SLATE = hallway and study props.
# No arousal measurement is shown in this chapter.
VIOLET = "#A888E0"
SLATE = "#53677F"
STEEL = "#394C63"
WALL = "#243248"
SHADOW = "#192435"
PAPER = "#26364C"
EDGE = "#8296AF"
SKIN = "#BA775C"
SKIN_LIGHT = "#E4A382"
SKIN_SHADOW = "#925540"
INK = "#33283A"
HAIR = "#292638"
SHIRT = "#3D526C"
FACE_AT = (-2.75, 0.27, 0)
MATCHED_STORY_AT = (0.66, -0.22, 0)
QUESTION = "What changes\nyour guess?"
LESSON_TITLE = "Emotion: Body, Appraisal and Expression"


def rect(w, h, at, fill, edge=None, weight=2):
    return Rectangle(width=w, height=h, fill_color=fill, fill_opacity=1,
                     stroke_color=edge or fill, stroke_width=weight if edge else 0).move_to(at)


def rounded(w, h, at, fill=BG, edge=None, radius=0.16):
    return RoundedRectangle(width=w, height=h, corner_radius=radius, fill_color=fill,
                            fill_opacity=1, stroke_color=edge or fill,
                            stroke_width=2.4 if edge else 0).move_to(at)


def ellipse(w, h, at, fill, edge=None, weight=2):
    return Ellipse(width=w, height=h, fill_color=fill, fill_opacity=1,
                   stroke_color=edge or fill, stroke_width=weight if edge else 0).move_to(at)


def path(start, curves, fill=None, stroke=INK, weight=3):
    """Draw a contour from cubic segments specified in local picture coordinates."""
    def point(xy):
        return np.array([*xy, 0.0])

    shape = VMobject(fill_color=fill or BG, fill_opacity=float(fill is not None),
                     stroke_color=stroke, stroke_width=weight)
    shape.start_new_path(point(start))
    for curve in curves:
        shape.add_cubic_bezier_curve_to(*(point(p) for p in curve))
    if fill:
        shape.close_path()
    return shape


def face(expression="neutral", at=FACE_AT, scale=1.0, skin=SKIN, hair=HAIR,
         shirt=SHIRT, gaze=0.0, hair_part=1):
    """The same portrait rig for the teammate, posed photo and study participant."""
    shoulders = path((-2.47, -3.28), [
        ((-2.38, -2.68), (-1.73, -2.20), (-0.88, -2.05)),
        ((-0.42, -2.02), (0.42, -2.02), (0.88, -2.05)),
        ((1.73, -2.20), (2.38, -2.68), (2.47, -3.28)),
    ], shirt, SHADOW, 3)
    neck = rounded(1.56, 1.42, (0, -1.95, 0), SKIN_SHADOW, radius=0.36)
    collar = path((-1.02, -2.29), [
        ((-0.55, -2.83), (0.53, -2.83), (1.02, -2.29)),
    ], stroke=EDGE, weight=3)
    ears = VGroup(*(ellipse(0.58, 1.05, (s * 1.82, -0.02, 0), skin, SKIN_SHADOW, 3)
                    for s in (-1, 1)))
    head = path((0, 2.93), [
        ((-1.47, 2.93), (-1.96, 1.99), (-1.89, 0.66)),
        ((-1.87, -0.80), (-1.53, -1.85), (-0.74, -2.19)),
        ((-0.28, -2.45), (0.28, -2.45), (0.74, -2.19)),
        ((1.53, -1.85), (1.87, -0.80), (1.89, 0.66)),
        ((1.96, 1.99), (1.47, 2.93), (0, 2.93)),
    ], skin, INK, 3.5)
    hair_shape = path((-1.88, 0.82), [
        ((-2.14, 1.65), (-1.80, 2.73), (-1.02, 2.93)),
        ((-0.49, 3.33), (0.66, 3.29), (1.39, 2.89)),
        ((1.97, 2.47), (2.11, 1.66), (1.85, 0.84)),
        ((1.69, 1.61), (1.32, 2.12), (0.77, 2.31)),
        ((0.05, 1.79), (-0.79, 1.87), (-1.44, 1.63)),
        ((-1.69, 1.35), (-1.76, 1.06), (-1.88, 0.82)),
    ], hair, INK, 3)
    if hair_part < 0:
        hair_shape.stretch(-1, 0, about_point=ORIGIN)
    hair_line = path((-1.33, 2.45), [
        ((-0.80, 2.91), (0.42, 3.09), (1.20, 2.62)),
    ], stroke="#5C5165", weight=3)
    nose = path((0.11, 0.61), [
        ((0.03, 0.30), (-0.22, -0.20), (-0.23, -0.34)),
        ((-0.21, -0.52), (0.13, -0.55), (0.31, -0.43)),
    ], stroke=SKIN_SHADOW, weight=4)
    chin = path((-0.36, -1.65), [
        ((-0.12, -1.74), (0.15, -1.74), (0.38, -1.64)),
    ], stroke=SKIN_SHADOW, weight=3)

    smiling = expression in ("smile", "teeth")
    frowning = expression == "brow"
    brows, eyes, cheeks = VGroup(), VGroup(), VGroup()
    for side in (-1, 1):
        eyebrow = path((0.41, 0.96 if frowning else 1.12), [
            ((0.64, 1.17 if frowning else 1.43), (1.04, 1.34), (1.34, 1.12)),
        ], weight=7)
        eyebrow.stretch(side, 0, about_point=ORIGIN)
        brows.add(eyebrow)
        eye_y = 0.62 if smiling else 0.57
        eye_white = ellipse(0.79, 0.30 if smiling else 0.42,
                            (0.89 * side, eye_y, 0), "#F9E0CB", INK, 2.5)
        iris = ellipse(0.22, 0.25, (0.90 * side + gaze * 0.13, eye_y, 0), INK)
        catchlight = Dot(iris.get_center() + np.array([0.04, 0.051, 0]),
                         radius=0.030, color=TEXT)
        eyes.add(VGroup(eye_white, iris, catchlight))
        cheek = ellipse(0.79, 0.29 if smiling else 0.21,
                        (1.22 * side, -0.02 if smiling else -0.23, 0), SKIN_LIGHT)
        cheek.rotate(-side * 0.19)
        cheeks.add(cheek)

    corner, top, bottom, width, teeth_opacity = {
        "smile": (-0.78, -1.04, -1.47, 0.93, 1),
        "teeth": (-0.81, -1.06, -1.45, 0.87, 1),
        "neutral": (-1.10, -1.09, -1.20, 0.57, 0),
        "brow": (-1.10, -0.99, -1.20, 0.56, 0),
        "lips": (-1.16, -0.99, -1.34, 0.35, 0),
        "animated": (-1.05, -0.80, -1.55, 0.69, 0),
    }[expression]
    mouth_shape = path((-width, corner), [
        ((-width * 0.62, top), (width * 0.62, top), (width, corner)),
        ((width * 0.77, bottom), (-width * 0.77, bottom), (-width, corner)),
    ], INK, INK, 3)
    teeth = path((-width * 0.81, corner - 0.08), [
        ((-width * 0.55, top - 0.045), (width * 0.55, top - 0.045), (width * 0.81, corner - 0.08)),
        ((width * 0.54, -1.25), (-width * 0.54, -1.25), (-width * 0.81, corner - 0.08)),
    ], "#F9E0CB", "#F9E0CB", 0).set_opacity(teeth_opacity)
    mouth = VGroup(mouth_shape, teeth)
    portrait = VGroup(shoulders, neck, collar, ears, head, cheeks, nose, chin,
                      eyes, brows, mouth, hair_shape, hair_line)
    portrait.scale(scale, about_point=ORIGIN).shift(at)
    portrait.mouth, portrait.brows, portrait.eyes, portrait.cheeks = mouth, brows, eyes, cheeks
    return portrait


def acting(portrait, expression, **pose):
    """Change the expressive features in place, leaving the head and framing fixed."""
    target = face(expression, **pose)
    return AnimationGroup(Transform(portrait.mouth, target.mouth),
                          Transform(portrait.cheeks, target.cheeks),
                          Transform(portrait.eyes, target.eyes),
                          Transform(portrait.brows, target.brows))


def cheek_trace(at=FACE_AT, scale=1.0, composed=False):
    y = -0.30 if composed else -0.16
    marks = VGroup()
    for s in (-1, 1):
        mark = path((0.96, y - 0.37), [
            ((1.15, y - 0.29), (1.42, y - 0.10), (1.52, y + 0.14)),
        ], stroke=TEAL, weight=7)
        marks.add(mark.stretch(s, 0, about_point=ORIGIN))
    return marks.scale(scale, about_point=ORIGIN).shift(at)


def brow_trace():
    return VGroup(*(path((0.45, 1.19), [
        ((0.72, 1.43), (1.02, 1.51), (1.28, 1.34)),
    ], stroke=TEAL, weight=6).stretch(s, 0, about_point=ORIGIN).shift(FACE_AT) for s in (-1, 1)))


def hallway():
    """Fixed steel hallway, drawn behind all portraits and both contextual reveals."""
    wall = rect(13.5, 7.46, (0, 0, 0), WALL)
    floor = Polygon([-6.75, -3.73, 0], [-6.75, -2.72, 0], [6.75, -2.72, 0],
                    [6.75, -3.73, 0], color=SHADOW, stroke_width=0, fill_opacity=1)
    ceiling = rect(13.5, 0.14, (0, 3.53, 0), SLATE)
    lockers = VGroup()
    for x in (-5.76, -3.86, -1.96, -0.06):
        slab = rect(1.82, 5.91, (x, 0.35, 0), STEEL)
        vents = VGroup(*(rect(0.73, 0.044, (x, 2.65 - 0.13 * i, 0), SHADOW)
                         for i in range(3)))
        handle = rounded(0.14, 0.49, (x + 0.63, 0.34, 0), EDGE, radius=0.055)
        lockers.add(VGroup(slab, vents, handle))
    return VGroup(wall, floor, ceiling, lockers)


def locker_door(opened=1.0):
    hinge = np.array([3.38, 0, 0])
    free_x = 5.06 + 0.80 * opened
    skew = 0.34 * opened
    leaf = Polygon(hinge + UP * 2.73, [free_x, 2.73 - skew, 0],
                   [free_x, -2.48 + skew, 0], hinge + DOWN * 2.48,
                   color=EDGE, stroke_width=3, fill_color=SLATE, fill_opacity=1)
    reflect = Polygon([3.67, 2.22, 0], [free_x - 0.28, 2.16 - skew, 0],
                      [free_x - 0.28, 1.21 - skew, 0], [3.67, 1.21, 0],
                      color=SHADOW, stroke_width=2, fill_color="#637B97", fill_opacity=1)
    sheen = Line([3.81, 1.35, 0], [free_x - 0.41, 1.85 - skew, 0],
                 stroke_width=2.4, color="#93A9BC")
    pull = rounded(0.13, 0.53, (free_x - 0.32, 0.02, 0), SHADOW, radius=0.05)
    return VGroup(leaf, reflect, sheen, pull)


def locker(opened=1.0):
    bay = rect(2.18, 5.25, (2.29, 0.12, 0), SHADOW, EDGE, 3)
    back = rect(1.72, 4.76, (2.26, 0.12, 0), "#2D3C52")
    shelf = rect(1.94, 0.13, (2.28, -1.20, 0), SLATE)
    door = locker_door(opened)
    group = VGroup(bay, back, shelf, door)
    group.door = door
    return group


def clue(w, h, at):
    return RoundedRectangle(width=w, height=h, corner_radius=0.21, stroke_color=BLUE,
                            stroke_width=4.5, fill_opacity=0).move_to(at)


def brow_inset(wide=False):
    return clue(4.57 if wide else 3.45, 2.14 if wide else 1.60, (-2.75, 1.15, 0))


def crop_shade(w, h, at):
    """Dim the part of the hallway outside the current clue inset."""
    x, y, _ = at
    left, right = x - w / 2, x + w / 2
    bottom, top = y - h / 2, y + h / 2
    bounds = [(-6.75, left, -3.73, 3.73), (right, 6.75, -3.73, 3.73),
              (left, right, top, 3.73), (left, right, -3.73, bottom)]
    return VGroup(*(rect(r - l, t - b, ((l + r) / 2, (b + t) / 2, 0), BG)
                    .set_fill(opacity=0.40) for l, r, b, t in bounds))


def brow_shade(wide=False):
    return crop_shade(4.57 if wide else 3.45, 2.14 if wide else 1.60, (-2.75, 1.15, 0))


def prediction():
    card = question_card(QUESTION, color=BLUE, y=0, size=47, max_w=4.72)
    card.question.move_to((3.2, 0.0, 0))
    return rounded(5.32, 2.37, (3.2, 0, 0), BG), card


def framed_hallway(expression, opened=1.0):
    return hallway(), locker(opened), face(expression)


def worksheet():
    page = rounded(2.25, 2.88, (0, 0, 0), "#D8D2C7", "#9AAAC0", 0.08)
    lines = VGroup(*(Line([-0.75, y, 0], [0.62 - 0.22 * (i % 2), y, 0],
                          color=STEEL, stroke_width=3)
                     for i, y in enumerate((0.53, 0.16, -0.22, -0.60, -0.98))))
    heading = rect(0.90, 0.13, (-0.29, 0.94, 0), STEEL)
    return VGroup(page, lines, heading).rotate(-0.12).move_to((2.64, -0.52, 0))


def window():
    frame = rect(4.70, 4.55, (3.32, 0.3, 0), STEEL, EDGE, 3)
    glass = rect(4.27, 4.11, (3.32, 0.3, 0), "#7697B0")
    sun = Dot((4.47, 1.43, 0), radius=0.52, color="#F6DFAB")
    light = Polygon([1.28, -1.73, 0], [4.65, 2.34, 0], [5.44, 2.34, 0],
                    [5.44, 0.87, 0], [3.17, -1.73, 0],
                    stroke_width=0, fill_color="#F6DFAB", fill_opacity=0.25)
    mullions = VGroup(rect(0.11, 4.11, (3.32, 0.30, 0), STEEL),
                      rect(4.27, 0.10, (3.32, 0.04, 0), STEEL))
    return VGroup(frame, glass, sun, light, mullions)


def portrait_photo(expression, at, scale, model=False):
    photo = rounded(4.25, 5.18, (0, 0, 0), PAPER, EDGE)
    pose = dict(skin="#94614F", hair="#252738", shirt="#615674", hair_part=-1) if model else {}
    subject = face(expression, at=(0, 0.1, 0), scale=0.69, **pose)
    return VGroup(photo, subject).scale(scale).move_to(at)


def story_card(at):
    card = rounded(2.86, 3.45, at, STEEL, EDGE, 0.14)
    border = rounded(2.55, 3.12, at, STEEL, SLATE, 0.1)
    story = T("A friend\narrives", 32).move_to(card)
    return VGroup(card, border, story)


def ceremony(opened=True):
    """Same doorway and lectern positions in the display-rules and group scenes."""
    frame = rect(5.31, 6.13, (3.38, 0.15, 0), EDGE)
    stage = rect(4.99, 1.02, (3.38, -2.23, 0), "#3D4D66")
    back = rect(4.99, 4.79, (3.38, 0.65, 0), "#3D506A")
    carpet = Polygon([1.5, -2.72, 0], [5.35, -2.72, 0], [4.43, -1.73, 0],
                     [2.46, -1.73, 0], fill_color="#686480", fill_opacity=1, stroke_width=0)
    lectern = VGroup(
        Polygon([2.98, -1.75, 0], [4.41, -1.75, 0], [4.57, 0.45, 0], [2.82, 0.45, 0],
                fill_color=STEEL, fill_opacity=1, color=EDGE, stroke_width=2.5),
        rect(2.16, 0.27, (3.70, 0.49, 0), SLATE, EDGE),
        Line([3.79, 0.63, 0], [3.88, 1.10, 0], color=TEXT, stroke_width=3),
        Dot([3.87, 1.10, 0], color=TEXT, radius=0.056),
    )
    door = ceremony_leaf(opened)
    group = VGroup(frame, back, stage, carpet, lectern, door)
    group.door = door
    return group


def ceremony_leaf(opened):
    edge_x = 5.19 if opened else 0.81
    inset_x = edge_x + (5.99 - edge_x) * 0.42
    leaf = Polygon([5.99, 3.18, 0], [edge_x, 2.85 if opened else 3.18, 0],
                   [edge_x, -2.58, 0], [5.99, -2.90, 0],
                   fill_color=SLATE, fill_opacity=1, stroke_color=EDGE, stroke_width=2.5)
    handle = rounded(0.12, 0.40, (inset_x, -0.32, 0), SHADOW, radius=0.05)
    return VGroup(leaf, handle)


def clipboard():
    base = rounded(12.49, 6.40, (0, -0.02, 0), STEEL, radius=0.27)
    page = rounded(11.82, 5.80, (0, -0.08, 0), PAPER, radius=0.18)
    clamp = rounded(2.94, 0.52, (0, 2.97, 0), SLATE, EDGE, 0.12)
    hinge = rounded(1.30, 0.17, (0, 3.12, 0), SHADOW, radius=0.07)
    return VGroup(base, page, clamp, hinge)


def clipboard_page():
    """A blank page turning on the fixed clipboard."""
    return rounded(11.80, 5.76, (0, -0.08, 0), STEEL, EDGE, 0.17)


def study_portrait(expression="neutral"):
    return face(expression, at=FACE_AT)


def pen(at=(-2.57, -0.90, 0), angle=0):
    barrel = rounded(2.76, 0.21, (0, 0, 0), "#779AB7", SHADOW, 0.08)
    grip = rect(0.48, 0.21, (0.92, 0, 0), "#4F687F")
    cap = rounded(0.47, 0.24, (-1.15, 0, 0), "#A4B9CC", SHADOW, 0.06)
    tip = Polygon([1.32, -0.10, 0], [1.60, 0, 0], [1.32, 0.10, 0],
                  fill_color=TEXT, fill_opacity=1, color=SHADOW, stroke_width=1.5)
    return VGroup(barrel, grip, cap, tip).rotate(angle, about_point=ORIGIN).shift(at)


def cartoon():
    """One unrated cartoon stimulus, illustrated as a duck in oversized boots."""
    card = rounded(4.20, 3.29, (3.21, 0.0, 0), "#CCD7E3", EDGE)
    duck_body = ellipse(1.67, 0.91, (3.06, -0.20, 0), "#F4D895", INK, 3)
    head = ellipse(0.83, 0.84, (3.70, 0.49, 0), "#F4D895", INK, 3)
    bill = ellipse(0.54, 0.22, (4.10, 0.36, 0), "#C6825F", INK, 2)
    eye = Dot((3.84, 0.58, 0), radius=0.055, color=INK)
    wing = path((2.57, -0.16), [
        ((2.82, -0.38), (3.15, -0.39), (3.38, -0.13)),
    ], stroke=INK, weight=3)
    boots = VGroup(*(path((x, -0.57), [
        ((x + 0.07, -0.72), (x - 0.19, -0.94), (x + 0.20, -1.04)),
        ((x + 0.82, -1.12), (x + 0.82, -0.78), (x + 0.38, -0.78)),
        ((x + 0.45, -0.71), (x + 0.36, -0.60), (x + 0.36, -0.57)),
    ], SLATE, INK, 2.5) for x in (2.48, 3.15)))
    return VGroup(card, boots, duck_body, wing, head, bill, eye)


def averages():
    heading = T("Funniness (0–9)", 34).move_to((0, 1.72, 0))
    formula = T("Teeth average − lips average", 42).move_to((0, 0.32, 0))
    return VGroup(heading, formula)


def rating_tile(number, x):
    at = (x, -1.37, 0)
    return VGroup(rounded(2.81, 1.43, at, "#4F3F68"), M(number, 57, "#E1D1FA").move_to(at))


def difference_terms():
    return (
        rating_tile("5.14", -3.82),
        VGroup(M("−", 43).move_to((-1.94, -1.37, 0)), rating_tile("4.32", -0.07)),
        VGroup(M("=", 43).move_to((1.81, -1.37, 0)), rating_tile("0.82", 3.67)),
    )


def pen_condition(text):
    at = (3.21, -2.04, 0)
    return VGroup(rounded(4.20, 0.78, at, SHADOW), T(text, 32).move_to(at))


def lab_stack():
    sheets = VGroup(*(rounded(4.20, 3.35, (0.09 * i, -0.20 - i * 0.085, 0),
                              STEEL if i else PAPER, EDGE, 0.10)
                      for i in (3, 2, 1, 0)))
    title = T("17 labs", 48, TEXT, weight=BOLD).move_to((0, 0.36, 0))
    marks = VGroup(*(Line([-0.94, y, 0], [0.94, y, 0], color=EDGE, stroke_width=3)
                     for y in (-0.46, -0.75, -1.04)))
    return VGroup(sheets, title, marks)


def gap_axis():
    """One linear scale in points for the pooled estimate and both interval endpoints."""
    plot = Plot(box=(-5.1, 5.1, -0.63, 2.38), xr=(-0.20, 0.20), yr=(0, 1),
                xticks=[(-0.20, "−0.20"), (0, "0"), (0.20, "+0.20")],
                size=29, stroke=3, color=TEXT)
    plot.axes.remove(plot.axes[1])
    for label in plot.tick_labels:
        label.shift(DOWN * 0.28)
    plot.add(T("Cartoon funniness gap", 42).move_to((0, 1.96, 0)))
    return plot


def pooled_dot(plot):
    mark = Dot(plot.pt(0.03, 0), radius=0.15, color="#E1D1FA").set_z_index(2)
    at = mark.get_center() + UP * 0.69
    number = VGroup(rounded(1.86, 0.65, at, "#4F3F68"), M("+0.03", 36, "#E1D1FA").move_to(at))
    return VGroup(mark, number.set_z_index(2))


def endpoint(plot, value, label):
    p = plot.pt(value, 0)
    cap = Line(p + DOWN * 0.34, p + UP * 0.34, color=VIOLET, stroke_width=5)
    number = M(label, 34, VIOLET).next_to(cap, UP, buff=0.20)
    return VGroup(cap, number)


def interval_title():
    at = (0, 1.09, 0)
    return VGroup(rounded(7.62, 0.78, at, "#4F3F68"),
                  T("95% confidence interval", 35, "#E1D1FA").move_to(at))


def interval_bar(plot, start, end):
    left, right = plot.pt(start, 0), plot.pt(end, 0)
    return rect(right[0] - left[0], 0.58, (left + right) / 2, "#72579B")


def zero_tick(plot):
    zero = plot.pt(0, 0)
    return VGroup(Line(zero + DOWN * 0.29, zero + UP * 0.29, color=TEXT, stroke_width=4),
                  Circle(radius=0.21, color=TEXT, stroke_width=4).move_to(zero)).set_z_index(1)


def interval_caption(text):
    return VGroup(rounded(9.26, 0.92, (0, -2.07, 0), "#4F3F68"),
                  caption(text, color=TEXT, size=37, y=-2.07))


def display_rule_inset():
    inset = clue(4.53, 4.73, (-2.75, -0.59, 0))
    label = T("Display rules", 34, BLUE).next_to(inset, DOWN, buff=0.19)
    return inset, label


def report_card():
    return boxed_label("Small happiness\ngains", color=VIOLET, size=36,
                       box=(4.78, 1.35), fill_opacity=0.14).move_to((3.23, -2.02, 0))


class S00Hook(SpokenScene):
    def construct(self):
        wall, open_locker, teammate = framed_hallway("neutral", opened=0.65)
        teammate.scale(0.87, about_point=FACE_AT)
        self.add(wall, open_locker, teammate)
        self.at("emotions")
        self.play(Transform(teammate, face("smile")), run_time=2.85)
        self.at("read that grin")
        shade = crop_shade(4.03, 2.22, (-2.75, -0.94, 0))
        self.play(FadeIn(shade), Transform(teammate.eyes, face("smile", gaze=1).eyes), run_time=1.32)
        self.at("cheeks lift")
        trace = cheek_trace()
        self.play(Create(trace), FadeOut(shade), run_time=0.88)
        self.at("open locker")
        self.play(Transform(open_locker.door, locker_door()), run_time=1.33)
        self.at("movement gives you")
        inset = clue(4.01, 2.39, (-2.75, -0.82, 0)).set_fill(BLUE, opacity=0.18)
        self.play(FadeOut(trace), FadeIn(inset), Transform(teammate.eyes, face("smile").eyes), run_time=1.18)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Reading Faces, Testing Smiles"
    LESSON = LESSON_TITLE

    def construct(self):
        wall, open_locker, teammate = framed_hallway("smile")
        self.add(wall, open_locker, teammate)
        plate = rounded(5.42, 2.44, (3.30, 0, 0), BG)
        title = fit_text("Reading Faces,\nTesting Smiles", 4.75, 45, min_size=34,
                         font=TITLE_FONT).move_to((3.30, 0.14, 0))
        rule = Line([2.46, -0.79, 0], [4.14, -0.79, 0], color=GOLD, stroke_width=4)
        self.play(FadeIn(plate, shift=RIGHT * 0.18), run_time=0.23)
        self.play(FadeIn(title), GrowFromCenter(rule), run_time=0.53)
        self.play(Transform(open_locker.door, locker_door(0.83)), run_time=0.64)
        self.play(FadeOut(title), FadeOut(rule), run_time=0.20)
        self.play(FadeOut(plate), run_time=0.15)
        self.finish()


class S02Predict(SpokenScene):
    def construct(self):
        wall, open_locker, teammate = framed_hallway("smile", opened=0.83)
        self.add(wall, open_locker, teammate)
        self.at("now watch")
        self.play(acting(teammate, "brow"), run_time=1.64)
        marked = brow_trace()
        self.play(Create(marked), run_time=0.38)
        inset, shade = brow_inset(), brow_shade()
        self.play(Create(inset), FadeIn(shade), run_time=1.08)
        self.bring_to_front(inset)
        self.at("guess the person")
        self.play(FadeOut(marked), run_time=0.78)
        self.at("brow stays exactly")
        self.play(Transform(inset, clue(3.85, 1.82, (-2.75, 1.15, 0))),
                  Transform(shade, crop_shade(3.85, 1.82, (-2.75, 1.15, 0))), run_time=1.20)
        self.at("wider view")
        self.play(Transform(inset, brow_inset(wide=True)),
                  Transform(shade, brow_shade(wide=True)), run_time=1.20)
        backing, question = prediction()
        self.at("what might change")
        self.play(FadeIn(backing, shift=RIGHT * 0.48), run_time=0.40)
        self.play(FadeIn(question, shift=RIGHT * 0.75), run_time=1.76, rate_func=linear)
        self.finish()


class S03PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*framed_hallway("brow", opened=0.83), brow_shade(wide=True),
                 brow_inset(wide=True), *prediction())
        self.wait(4.5)


class S04Context(SpokenScene):
    def construct(self):
        wall, open_locker, teammate = framed_hallway("brow", opened=0.83)
        inset = brow_inset(wide=True)
        backing, question = prediction()
        shade = brow_shade(wide=True)
        self.add(wall, open_locker, teammate, shade, inset, backing, question)
        sheet, sunny_window = worksheet(), window()
        self.at("worksheet comes", lead=0.44)
        self.play(FadeOut(question), run_time=0.20)
        self.play(FadeOut(backing), FadeOut(shade), FadeIn(sheet, shift=UP * 1.25),
                  Transform(inset, clue(9.42, 5.09, (-0.35, 0.31, 0))), run_time=1.70)
        self.at("could mean focus")
        self.play(Transform(teammate.eyes, face("brow", gaze=1).eyes), run_time=0.74)
        self.at("bright sun")
        self.play(FadeOut(sheet), FadeOut(open_locker), run_time=0.46)
        self.play(FadeIn(sunny_window, shift=RIGHT * 0.83),
                  Transform(inset, clue(11.40, 4.99, (0.12, 0.34, 0))), run_time=1.09)
        self.at("could be a squint")
        self.play(Transform(teammate.eyes, face("brow").eyes),
                  sunny_window[3].animate.set_fill(opacity=0.55), run_time=1.18)
        self.at("posed faces offer")
        photo = portrait_photo("smile", (-2.75, 0.12, 0), 1.08)
        self.play(FadeOut(teammate), FadeOut(sunny_window), run_time=0.49)
        self.play(FadeIn(photo), Transform(inset, clue(4.67, 5.68, (-2.75, 0.12, 0))), run_time=1.33)
        self.at("across cultures")
        story = story_card((3.45, -0.02, 0))
        self.play(FadeIn(story, shift=UP * 0.89), run_time=1.22)
        tick = VMobject(stroke_color=TEAL, stroke_width=5)
        tick.set_points_as_corners([[-1.12, 1.91, 0], [-0.99, 1.78, 0], [-0.71, 2.09, 0]])
        self.at("match them to emotion", lead=0.24)
        self.play(story.animate(run_time=2.16).move_to(MATCHED_STORY_AT),
                  Create(tick, run_time=0.28))
        self.at("whether faces are universal")
        self.play(Transform(inset, clue(4.99, 5.96, (-2.75, 0.12, 0))),
                  FadeOut(tick), run_time=1.15)
        self.finish()


class S05Display(SpokenScene):
    def construct(self):
        photo = portrait_photo("smile", (-2.75, 0.12, 0), 1.08)
        story = story_card(MATCHED_STORY_AT)
        inset = clue(4.99, 5.96, (-2.75, 0.12, 0))
        self.add(hallway(), photo, story, inset)
        doorway, teammate = ceremony(opened=False), face("smile")
        self.at("everyday expressions")
        self.play(FadeOut(story), FadeOut(inset), run_time=0.71)
        self.play(FadeIn(doorway, shift=LEFT * 0.65), run_time=1.48)
        self.play(ReplacementTransform(photo, teammate), run_time=1.43)
        self.at("formal ceremony")
        self.play(Transform(doorway.door, ceremony_leaf(True)), run_time=1.42)
        self.at("composed face")
        self.play(acting(teammate, "neutral"), run_time=1.45)
        self.at("culturally learned standards")
        inset = clue(2.74, 3.24, (3.70, -0.18, 0))
        shade = crop_shade(2.74, 3.24, (3.70, -0.18, 0))
        self.play(FadeIn(shade), Create(inset), run_time=1.48)
        self.bring_to_front(inset)
        face_inset, rule = display_rule_inset()
        self.at("play up feelings")
        self.play(Transform(inset, face_inset), FadeOut(shade), run_time=0.87)
        contour = cheek_trace(composed=True)
        self.at("display rules", lead=0.24)
        self.play(FadeIn(rule), Create(contour), run_time=0.66)
        self.finish()


class S06Norms(SpokenScene):
    def construct(self):
        doorway, teammate = ceremony(), face("neutral")
        inset, rule = display_rule_inset()
        contour = cheek_trace(composed=True)
        self.add(hallway(), doorway, teammate, inset, rule, contour)
        member_a = dict(at=(-5.21, -0.29, 0), scale=0.60, skin="#D59974", hair="#463340", shirt="#586480", hair_part=-1)
        member_b = dict(at=(-2.36, 0.12, 0), scale=0.74, skin=SKIN, hair=HAIR, shirt=SHIRT)
        member_c = dict(at=(1.05, -0.42, 0), scale=0.56, skin="#94614F", hair="#252738", shirt="#615674", hair_part=-1)
        first, middle, last = face("smile", **member_a), face("neutral", **member_b), face("animated", **member_c)
        self.at("gender norms")
        self.play(FadeOut(rule), FadeOut(contour), run_time=0.46)
        self.play(ReplacementTransform(teammate, middle),
                  Transform(inset, clue(3.50, 3.17, member_b["at"])), run_time=1.42)
        self.at("differences linked to gender")
        self.play(FadeIn(first, shift=RIGHT * 0.77),
                  Transform(inset, clue(3.07, 4.30, (-5.17, -0.31, 0))), run_time=1.78)
        self.at("the expression")
        self.play(FadeIn(last, shift=LEFT * 0.65),
                  Transform(inset, clue(3.11, 3.65, member_c["at"])), run_time=1.86)
        self.at("often show similar")
        self.play(acting(middle, "smile", **member_b), acting(last, "neutral", **member_c),
                  Transform(inset, clue(9.35, 5.20, (-2.06, -0.06, 0))), run_time=2.17)
        self.at("check the situation")
        self.play(Transform(inset, clue(6.64, 6.38, (2.86, 0.15, 0))), run_time=2.70)
        self.finish()


class S07Feedback(SpokenScene):
    def construct(self):
        wall, open_locker, teammate = framed_hallway("neutral")
        inset = clue(5.77, 5.95, (3.23, 0.13, 0))
        self.add(wall, open_locker, teammate, inset)
        self.at("movement of a face")
        self.play(Transform(inset, clue(4.59, 2.05, (-2.75, -0.90, 0))),
                  acting(teammate, "smile"), run_time=1.85)
        contour = cheek_trace()
        self.play(Create(contour), run_time=0.62)
        self.at("idea behind")
        plate = rounded(5.41, 2.63, (3.24, 0.0, 0), BG)
        arrow = Arrow((1.49, -0.39, 0), (3.86, -0.39, 0), buff=0, color=TEAL, stroke_width=6)
        question = T("?", 68, VIOLET, weight=BOLD).move_to((4.57, -0.33, 0))
        self.play(FadeIn(plate), GrowArrow(arrow), run_time=0.78)
        self.at("facial feedback hypothesis")
        name = T("Facial feedback", 38).move_to((3.24, 0.60, 0))
        self.play(FadeIn(name), FadeIn(question), run_time=0.77)
        self.at("context shapes how")
        self.play(Transform(inset, clue(11.60, 4.71, (0.53, -0.06, 0))),
                  FadeOut(contour), run_time=1.59)
        self.at("the task matters")
        incoming = pen(at=(-2.57, -3.02, 0), angle=0.24)
        self.play(FadeOut(name), FadeOut(arrow), FadeOut(question), FadeOut(inset), run_time=0.29)
        self.play(FadeOut(plate), FadeIn(incoming, shift=UP * 0.38),
                  Transform(teammate.eyes, face("smile", gaze=1).eyes), run_time=1.60)
        self.finish()


class S08OriginalTest(SpokenScene):
    def construct(self):
        wall, open_locker, participant = framed_hallway("smile")
        participant.eyes.become(face("smile", gaze=1).eyes)
        held_pen = pen(at=(-2.57, -3.02, 0), angle=0.24)
        wall.set_z_index(-3)
        open_locker.set_z_index(-2)
        board, stimulus = clipboard().set_z_index(-1), cartoon()
        self.add(wall, open_locker, participant, held_pen)
        self.at("students held")
        self.play(FadeOut(open_locker, shift=RIGHT * 0.60),
                  FadeIn(board, shift=RIGHT * 0.55), run_time=0.76)
        self.play(acting(participant, "teeth"), Transform(held_pen, pen()), run_time=0.88)
        self.at("rated cartoons")
        self.play(FadeIn(stimulus, shift=UP * 0.66), run_time=1.35)
        self.at("between the teeth")
        condition = pen_condition("Between teeth")
        self.play(Transform(held_pen, pen(at=(-2.57, -0.80, 0), angle=-0.075)),
                  FadeIn(condition, shift=UP * 0.36), run_time=0.75)
        self.at("engaged smiling muscles")
        contour = cheek_trace()
        self.play(Create(contour), Transform(held_pen, pen(at=(-2.57, -0.81, 0))), run_time=1.05)
        self.at("between the lips")
        lips_condition = pen_condition("Between lips")
        self.play(FadeOut(contour), acting(participant, "lips"), swap(condition, lips_condition),
                  Transform(held_pen, pen(at=(-2.35, -0.91, 0), angle=0.10)), run_time=1.30)
        self.at("subtract the lips average")
        self.play(FadeOut(participant, shift=DOWN * 0.39), FadeOut(held_pen, shift=DOWN * 0.39),
                  FadeOut(stimulus, shift=DOWN * 0.39), FadeOut(lips_condition), run_time=0.61)
        self.play(FadeIn(averages(), shift=UP * 0.34), run_time=1.10)
        teeth, lips, difference = difference_terms()
        self.at("5 .14")
        self.play(FadeIn(teeth, shift=UP * 0.17), run_time=0.56)
        self.at("-4 .32")
        self.play(FadeIn(lips, shift=UP * 0.17), run_time=0.60)
        self.at("0 .82")
        self.play(FadeIn(difference, shift=UP * 0.17), run_time=0.73)
        self.finish()


class S09Repeat(SpokenScene):
    def construct(self):
        board = clipboard()
        old = VGroup(averages(), *difference_terms())
        self.add(hallway(), board, old)
        self.at("pen result held up")
        page = clipboard_page()
        self.play(FadeOut(old), run_time=0.25)
        self.play(FadeIn(page, shift=UP * 0.88), run_time=0.47)
        self.play(FadeOut(page, shift=UP * 0.91), run_time=0.68)
        self.at("17 labs")
        stack = lab_stack()
        self.play(FadeIn(stack, shift=RIGHT * 0.85), run_time=1.85)
        self.at("wrote down their plans")
        clasp = VGroup(rounded(1.78, 0.49, (0, 1.47, 0), SHADOW, EDGE, 0.09),
                       rect(1.31, 0.08, (0, 1.45, 0), SLATE))
        self.play(FadeIn(clasp, shift=DOWN * 0.52), run_time=1.50)
        self.at("combined the data")
        plot = gap_axis()
        self.play(FadeOut(VGroup(stack, clasp), shift=DOWN * 0.98), run_time=0.65)
        self.play(FadeIn(plot, shift=UP * 0.30), run_time=0.97)
        self.at("plus 0 .03")
        estimate = pooled_dot(plot)
        self.play(GrowFromCenter(estimate[0]), run_time=0.34)
        self.play(FadeIn(estimate[1], shift=UP * 0.64), run_time=0.86)
        self.finish()


class S10Range(SpokenScene):
    def construct(self):
        plot = gap_axis()
        estimate = pooled_dot(plot)
        self.add(hallway(), clipboard(), plot, estimate)
        self.at("confidence interval")
        origin = interval_bar(plot, 0.015, 0.045)
        self.play(FadeIn(interval_title(), shift=UP * 0.28), GrowFromCenter(origin), run_time=1.40)
        self.at("plausible range")
        self.play(origin.animate.stretch(1.8, 0), run_time=0.91)
        self.at("true average difference")
        range_hint = interval_caption("Plausible range")
        self.play(FadeIn(range_hint, shift=UP * 0.32), run_time=1.20)
        self.at("minus 0 .11")
        left_ray = interval_bar(plot, -0.11, 0.03)
        self.play(GrowFromEdge(left_ray, RIGHT), FadeOut(range_hint), run_time=0.74)
        self.play(FadeIn(endpoint(plot, -0.11, "−0.11")), run_time=0.60)
        self.at("plus 0 .16")
        right_ray = interval_bar(plot, 0.03, 0.16)
        self.play(GrowFromEdge(right_ray, LEFT), run_time=0.74)
        self.play(FadeIn(endpoint(plot, 0.16, "+0.16")), run_time=0.60)
        self.remove(origin)
        self.at("zero lies inside")
        zero = interval_caption("Zero lies inside the interval")
        self.play(Create(zero_tick(plot)), FadeIn(zero, shift=UP * 0.32), run_time=1.45)
        self.at("test leaves open")
        possible = interval_caption("The effect could be zero")
        self.play(swap(zero, possible), run_time=1.65)
        self.finish()


class S11OtherTasks(SpokenScene):
    def construct(self):
        plot = gap_axis()
        ci = VGroup(
            plot, interval_title(), pooled_dot(plot), interval_bar(plot, -0.11, 0.03),
            interval_bar(plot, 0.03, 0.16), endpoint(plot, -0.11, "−0.11"),
            endpoint(plot, 0.16, "+0.16"), zero_tick(plot),
            interval_caption("The effect could be zero"),
        )
        self.add(hallway(), clipboard(), ci)
        participant = study_portrait()
        self.at("also tested ways")
        page = clipboard_page()
        self.play(FadeOut(ci), FadeIn(page, shift=UP * 0.88), run_time=0.84)
        self.play(FadeOut(page, shift=UP * 0.91), run_time=0.65)
        self.play(FadeIn(participant, shift=UP * 0.54), run_time=1.31)
        self.at("19 countries")
        countries = T("19 countries", 36, TEXT).move_to((3.19, 2.65, 0))
        self.play(FadeIn(countries), run_time=0.69)
        self.at("smiled on purpose")
        first_trace = cheek_trace()
        self.play(acting(participant, "smile"), run_time=0.64)
        self.play(Create(first_trace), run_time=0.44)
        self.play(FadeOut(first_trace), acting(participant, "neutral"), run_time=0.45)
        self.at("copied a smiling")
        model = portrait_photo("smile", (3.20, 0.64, 0), 0.65, model=True)
        self.play(FadeIn(model, shift=LEFT * 0.73), run_time=0.73)
        self.play(acting(participant, "smile", gaze=1), run_time=1.17)
        second_trace = cheek_trace()
        self.play(Create(second_trace), run_time=0.63)
        self.at("small reliable gains")
        self.play(FadeOut(countries), FadeOut(second_trace), run_time=0.38)
        self.play(FadeIn(report_card(), shift=UP * 0.48), run_time=1.35)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        wall, open_locker, teammate = framed_hallway("smile")
        board = clipboard()
        model = portrait_photo("smile", (3.20, 0.64, 0), 0.65, model=True)
        reported = report_card()
        teammate.eyes.become(face("smile", gaze=1).eyes)
        self.add(wall, board, teammate, model, reported)
        self.at("brief ratings from")
        self.play(FadeOut(model, shift=UP * 0.15), run_time=1.42)
        self.at("leave open how much")
        self.play(Transform(teammate.eyes, face("smile").eyes),
                  reported.animate.move_to((3.23, -0.13, 0)), run_time=1.58)
        self.at("feelings in real life")
        self.play(FadeOut(reported, shift=DOWN * 0.60), run_time=1.39)
        self.at("back by the locker")
        self.play(FadeOut(board, shift=DOWN * 0.65), FadeIn(open_locker), run_time=1.0)
        self.at("that grin gives you")
        inset = clue(2.75, 1.45, (-2.75, -0.79, 0))
        contour = cheek_trace()
        self.play(Create(inset), Create(contour), run_time=1.05)
        self.at("to understand it")
        self.play(FadeOut(contour), run_time=0.42)
        other = face("smile", at=(5.28, -1.28, 0), scale=0.55, skin="#D59974",
                     hair="#463340", shirt="#586480", gaze=-1, hair_part=-1)
        self.play(Transform(inset, clue(12.25, 6.34, (0.57, -0.11, 0))),
                  FadeIn(other, shift=LEFT * 0.19), run_time=2.38)
        self.finish()


class S13End(EndCard):
    LINE = "Context shapes expression, and facial movements can nudge feelings."
