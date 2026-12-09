"""Word-synced cell schematics for What a Fluorescent Tag Can Tell You."""

from bp_parts import *
from bp_style import EndCard
from kx_manim import TAIL

# Color map: gray for structures, green for tagged proteins, cyan and yellow
# for the two sensor ends, purple for calcium, orange for the targeting address,
# violet-blue for excitation, and magenta for the peroxisome marker.
PURPLE = "#B58CD9"
ORANGE = "#F29E4C"
EXCITATION = "#7985FF"
MARKER = "#EA88CC"
CELL = "#314953"
CELL_INNER = "#233740"
MEMBRANE = "#587687"
LINK = "#8495A4"

PREDICTION = "What happens to the ratio?"
PREDICT_CARD = {"y": -3.22, "size": 38}
LOW_SIGNAL = 0.18
HIGH_SIGNAL = 0.82
BRANCH_ZOOM = 5.6
SYNAPSE_INDEX = 5


def point(x, y):
    return np.array([x, y, 0.0])


def shape(coords, color, edge=None, opacity=1):
    vertices = [point(x, y) for x, y in coords]
    return (VMobject().set_points_smoothly([*vertices, vertices[0]])
            .set_fill(color, opacity).set_stroke(edge or color, 2.5 if edge else 0))


def block(w, h, color, at, fill=0.8):
    return RoundedRectangle(width=w, height=h, corner_radius=min(w, h) * 0.22,
                            stroke_color=color, stroke_width=2.5,
                            fill_color=color, fill_opacity=fill).move_to(at)


def label(text, x=0, y=3.26, color=TEXT, size=34):
    return T(text, size, color).move_to(point(x, y))


def spot(at, radius, color=GREEN, strength=1):
    pale = interpolate_color(ManimColor(color), WHITE, 0.58)
    return VGroup(
        Dot(at, radius=radius * 1.95, color=color, fill_opacity=0.15 * strength),
        Dot(at, radius=radius * 1.38, color=color, fill_opacity=0.27 * strength),
        Dot(at, radius=radius, color=color, fill_opacity=strength),
        Dot(at, radius=radius * 0.38, color=pale, fill_opacity=0.94 * strength),
    )


def branch_world(strength=1):
    """Wide nerve-cell branch; each fluorescent spot stays at its contact."""
    trunk = shape([(-6.52, -1.16), (-4.9, -0.62), (-3.5, 0.09), (-1.5, 0.68),
                   (1.0, 0.84), (3.3, 1.24), (6.24, 1.98), (6.41, 1.35),
                   (3.5, 0.44), (1.12, -0.32), (-1.63, -0.52),
                   (-3.52, -1.23), (-4.9, -1.98), (-6.48, -2.55)], CELL)
    upper = shape([(-4.52, -0.76), (-3.1, 0.45), (-2.06, 1.25), (-1.12, 1.91),
                   (0.48, 2.43), (1.1, 2.61), (0.96, 2.85), (0.15, 2.82),
                   (-1.49, 2.53), (-2.66, 1.86), (-3.65, 1.03), (-4.73, 0.05)], CELL)
    lower = shape([(-2.5, -0.36), (-0.68, -0.54), (0.96, -1.04), (2.52, -1.54),
                   (4.9, -2.32), (5.27, -2.42), (5.16, -2.68), (4.69, -2.65),
                   (2.29, -2.17), (0.66, -1.69), (-0.9, -1.41), (-2.42, -1.16)], CELL)
    ridge = shape([(-6.45, -1.54), (-4.7, -0.95), (-2.45, 0.04), (-0.5, 0.46),
                   (1.62, 0.62), (4.05, 1.15), (6.21, 1.72), (6.25, 1.54),
                   (4.12, 0.88), (1.56, 0.26), (-0.92, 0.1), (-2.86, -0.39),
                   (-4.72, -1.45), (-6.44, -1.94)], MEMBRANE)
    positions = [(-5.55, -1.42), (-4.47, -0.95), (-3.32, -0.5), (-2.32, -0.19),
                 (-1.1, 0.17), (0, 0.27), (1.18, 0.38), (2.32, 0.58), (3.42, 0.9),
                 (4.6, 1.2), (5.62, 1.52), (-3.05, 1.08), (-2.27, 1.65),
                 (-1.38, 2.23), (-0.28, 2.55), (0.65, -1.34), (1.73, -1.65),
                 (2.82, -1.98), (4.07, -2.29)]
    contacts = VGroup(*[block(0.36, 0.23, LINK, point(x, y + 0.08), fill=0.45).rotate(0.18)
                        for x, y in positions])
    dots = VGroup(*[spot(point(x, y), 0.106 + 0.019 * (i % 3), strength=strength)
                    for i, (x, y) in enumerate(positions)])
    return VGroup(trunk, upper, lower, ridge, contacts, dots).stretch(0.96, 0, about_point=ORIGIN)


BRANCH_FOCUS = point(0, 0.27)
CLOSE_FOCUS = point(0, -0.58)


def branch_view(world, zoom):
    """Magnify the same branch around the synapse and position it in the frame."""
    shift = (CLOSE_FOCUS - BRANCH_FOCUS) * (zoom - 1) / (BRANCH_ZOOM - 1)
    return world.scale(zoom, about_point=BRANCH_FOCUS).shift(shift)


def close_branch():
    return branch_view(branch_world()[:4], BRANCH_ZOOM).set_z_index(-5)


def synapse_contact():
    return shape([(-0.56, 0.99), (-0.78, 1.39), (-0.57, 2.01), (-0.14, 2.44),
                  (1.42, 2.58), (2.05, 2.28), (2.29, 1.69), (1.95, 1.17),
                  (1.29, 0.88), (0.48, 0.87)], "#4C6672", GREY).shift(point(-1.57, 0.54))


def scaffold(glowing=True):
    body = shape([(-1.60, 0.35), (-0.95, 0.64), (-0.50, 0.39), (-0.05, 0.55),
                  (0.88, 0.53), (1.39, 0.19), (1.38, -0.32), (0.68, -0.51),
                  (0.16, -0.36), (-0.39, -0.56), (-1.02, -0.54), (-1.55, -0.25)],
                 GREY, TEXT)
    tag_at = point(1.57, 0.08)
    halo = spot(tag_at, 0.49, strength=0.65 if glowing else 0)
    tag = block(0.90, 0.78, GREEN, tag_at, fill=1 if glowing else 0.57)
    return VGroup(halo, body, tag).shift(point(-1.57, -1.19))


def excitation(target, width=3.6):
    """A soft beam entering the top of the shot and fading beyond its target."""
    frame_top = config.frame_height / 2
    height = frame_top - target[1] + 1.15
    x = np.linspace(-1, 1, 160)[None, :]
    y = np.linspace(0, 1, 240)[:, None]
    spread = interpolate(0.32, 0.56, y)
    cross_section = np.exp(-2.5 * (x / spread) ** 2)
    falloff = (1 - np.clip((y - 0.66) / 0.34, 0, 1) ** 2) ** 2
    pixels = np.empty((240, 160, 4), dtype=np.uint8)
    pixels[:, :, :3] = ManimColor(EXCITATION).to_int_rgb()
    pixels[:, :, 3] = np.round(255 * 0.36 * cross_section * falloff)
    return (ImageMobject(pixels).stretch_to_fit_width(width).stretch_to_fit_height(height)
            .move_to(point(target[0], frame_top - height / 2)).set_z_index(-2))


def intracellular_field():
    outline = Ellipse(width=12.82, height=5.41, color=MEMBRANE, stroke_width=2.5,
                      fill_color=CELL, fill_opacity=1).rotate(-0.055).shift(DOWN * 0.08)
    interior = Ellipse(width=11.33, height=4.48, stroke_width=0,
                       fill_color=CELL_INNER, fill_opacity=1).rotate(-0.055).shift(DOWN * 0.08)
    return VGroup(outline, interior).set_z_index(-5)


def free_calcium():
    positions = [(-5.46, -0.33), (-4.67, -1.36), (-4.03, -1.59), (-2.92, -1.98),
                 (-1.09, -1.61), (0.11, -1.62), (1.14, -0.87), (1.21, -0.21)]
    return VGroup(*[Dot(point(x, y), radius=0.10 + 0.02 * (i % 3), color=PURPLE)
                    for i, (x, y) in enumerate(positions)])


def bound_calcium(closed):
    _, _, center, _ = sensor_positions(closed)
    return VGroup(Dot(center + point(-0.67, 0.29), radius=0.13, color=PURPLE),
                  Dot(center + point(0.24, -0.43), radius=0.13, color=PURPLE))


def high_calcium():
    return VGroup(free_calcium()[2:], bound_calcium(True))


def sensor_positions(closure):
    open_pose = np.array([point(-4.40, 0.86), point(0.26, 0.86), point(-3.65, -0.82), point(-0.41, -0.82)])
    closed_pose = np.array([point(-3.47, 1.05), point(-0.42, 1.05), point(-2.51, -0.77), point(-2.34, -0.56)])
    return interpolate(open_pose, closed_pose, closure)


def sensor_brightness(signal):
    return 0.95 - 0.65 * signal, 0.20 + 0.91 * signal


def sensor(closure=0, signal=None):
    """Draw the sensor at the given closure, with fluorescence only when excited."""
    cyan_at, yellow_at, cup_at, short_at = sensor_positions(closure)
    cyan_fill, yellow_fill = (0.18, 0.18) if signal is None else sensor_brightness(signal)
    cyan = block(1.90, 1.58, BLUE, cyan_at, fill=cyan_fill)
    yellow = block(1.90, 1.58, YELLOW, yellow_at, fill=yellow_fill)
    halos = VGroup(
        Ellipse(width=2.69, height=2.24, color=BLUE, stroke_width=0,
                fill_opacity=0 if signal is None else 0.29 * cyan_fill).move_to(cyan_at),
        Ellipse(width=2.69, height=2.24, color=YELLOW, stroke_width=0,
                fill_opacity=0 if signal is None else 0.29 * yellow_fill).move_to(yellow_at),
    )
    cup = shape([(-1.15, -0.56), (-1.28, 0.10), (-0.95, 0.69), (-0.57, 0.66),
                 (-0.52, 0.20), (-0.27, -0.05), (0.21, -0.14), (0.52, 0.11),
                 (0.58, 0.49), (0.89, 0.36), (0.98, -0.28), (0.56, -0.67),
                 (-0.18, -0.78)], GREY, LINK).move_to(cup_at)
    piece = block(0.79, 0.43, TEXT, short_at, fill=0.89)
    links = VGroup(*[
        CubicBezier(a, a + point(bend, -0.84), b + point(bend, -0.61), b,
                    color=LINK, stroke_width=10)
        for a, b, bend in [(cyan_at, cup_at, -0.69), (cup_at, short_at, -0.28),
                           (short_at, yellow_at, 0.66)]
    ])
    return VGroup(halos, links, cup, piece, cyan, yellow)


def sensor_beam():
    return excitation(point(-3.94, 0.38), width=5.7)


def short_piece_label():
    return label("Short piece", x=-0.41, y=-2.10, size=33)


BAR_X, BAR_BOTTOM, BAR_HEIGHT = 5.34, -0.92, 1.65


def ratio_fill(signal):
    cyan, yellow = sensor_brightness(signal)
    # The schematic scale runs from zero to a yellow/cyan brightness ratio of 2.55.
    height = BAR_HEIGHT * (yellow / cyan) / 2.55
    return Rectangle(width=0.53, height=height, stroke_width=0, fill_color=TEXT, fill_opacity=1
                     ).move_to(point(BAR_X, BAR_BOTTOM + height / 2)).set_z_index(2)


def ratio_arrow(up):
    direction = UP if up else DOWN
    center = point(5.96, -0.09)
    return Arrow(center - direction * 0.39, center + direction * 0.39, buff=0, color=TEXT,
                 stroke_width=4, tip_length=0.18).set_z_index(2)


def ratio_display(signal=HIGH_SIGNAL):
    box = block(4.62, 3.00, LINK, point(4.10, 0.14), fill=0)
    # Make the text region solid so the cell outline behind it cannot cross the formula.
    box.set_fill(BG, opacity=1)
    top = label("Yellow", x=3.23, y=0.72, color=YELLOW, size=36)
    rule = Line(point(2.36, 0.13), point(4.10, 0.13), color=TEXT, stroke_width=2.5)
    bottom = label("Cyan", x=3.23, y=-0.46, color=BLUE, size=36)
    bar = Rectangle(width=0.68, height=BAR_HEIGHT + 0.14, stroke_color=LINK, stroke_width=2,
                    fill_color=CELL_INNER, fill_opacity=1).move_to(point(BAR_X, BAR_BOTTOM + BAR_HEIGHT / 2))
    track = VGroup(bar, label("Ratio", x=BAR_X, y=1.15, size=30))
    reading = label("?", x=BAR_X, y=-0.09, size=33) if signal is None else ratio_fill(signal)
    return VGroup(box, VGroup(top, rule, bottom), track, reading).set_z_index(1)


def prediction():
    return question_card(PREDICTION, **PREDICT_CARD)


PROTEIN_HOME = point(-3.34, -0.45)
PEROXISOME_AT = point(3.29, -0.05)


def targeted_protein(masked=False):
    body = shape([(-1.44, -0.38), (-1.34, 0.59), (-0.78, 0.84), (-0.21, 0.53),
                  (0.66, 0.56), (1.30, 0.28), (1.39, -0.23), (0.96, -0.53),
                  (0.36, -0.59), (-0.38, -0.55), (-1.06, -0.70)], GREY, TEXT).shift(PROTEIN_HOME)
    address = block(0.61, 0.79, ORANGE, PROTEIN_HOME + point(1.37, 0.02))
    tag = block(1.03, 1.11, GREEN, PROTEIN_HOME + point(1.61 if masked else -1.51, 0.02),
                fill=1 if masked else 0.82)
    return body, address, tag


def compartment(at=PEROXISOME_AT, w=4.65, h=4.74):
    return (Ellipse(width=w, height=h, color=GREY, stroke_width=3)
            .set_fill("#405963", opacity=1).rotate(0.19).move_to(at))


MARKER_CENTERS = [point(-3.8, 0.80), point(-0.45, -0.93), point(3.29, -0.05)]


def marker_field(highlight=False):
    compartments = VGroup(*[compartment(c, 2.13, 1.98) for c in MARKER_CENTERS])
    outlines = VGroup(*[Ellipse(width=1.81, height=1.65, color=MARKER, stroke_width=5)
                         .rotate(0.19).move_to(c) for c in MARKER_CENTERS])
    if highlight:
        outlines[1].set_stroke(MARKER, 9)
    return compartments, outlines


def marker_key():
    marker = label("Peroxisome marker", x=-2.88, color=MARKER, size=33)
    ring = Ellipse(width=0.32, height=0.27, color=MARKER, stroke_width=3)
    ring.next_to(marker, LEFT, buff=0.20)
    tagged = label("Tagged protein", x=2.82, color=GREEN, size=33)
    green = spot(ORIGIN, 0.117).next_to(tagged, LEFT, buff=0.16)
    return VGroup(ring, marker), VGroup(green, tagged)


def marker_comparison():
    # Sample spots show how to compare the two channels in the schematic.
    return VGroup(spot(point(-1.89, 0.98), 0.16), spot(MARKER_CENTERS[1], 0.20),
                  spot(point(2.15, 1.22), 0.14))


def comparison_cell(at, w, h):
    return Ellipse(width=w, height=h, color=GREY, stroke_width=2.5,
                   fill_color="#405963", fill_opacity=1).move_to(at)


def large_cell():
    return comparison_cell(point(0, -0.10), 5.70, 5.08)


def whi5_spots(cell):
    # Equal schematic counts, with closer spacing in the smaller cell.
    positions = [(-0.52, 0.22), (0.38, -0.39), (-0.15, 0.56), (0.58, -0.16),
                 (0.04, -0.06), (-0.46, -0.42), (0.42, 0.47), (0.01, -0.63),
                 (-0.60, -0.08), (0.22, 0.20), (-0.24, -0.24), (0.19, 0.67)]
    return VGroup(*[spot(cell.get_center() + point(x * cell.width * 0.46, y * cell.height * 0.46), 0.107)
                    for x, y in positions])


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT)


class FilmScene(SpokenScene):
    HOLD = 0.80

    def setup(self):
        super().setup()
        # A brief still hold between sentences lets the completed pictures land.
        self.narration_s += self.HOLD
        self.add(schematic())

    def change_sensor_ratio(self, model, fill, closure, target, *, run_time, extra=()):
        def signal():
            return interpolate(LOW_SIGNAL, HIGH_SIGNAL, closure.get_value())

        direction = ratio_arrow(up=target > closure.get_value())
        self.add(direction)
        self.play(closure.animate.set_value(target),
                  UpdateFromFunc(model, lambda mob: mob.become(sensor(closure.get_value(), signal()))),
                  UpdateFromFunc(fill, lambda mob: mob.become(ratio_fill(signal()))),
                  *extra, run_time=run_time)
        self.play(FadeOut(direction), run_time=0.20)


class S01Hook(FilmScene, TitleCard):
    TITLE = "What a Fluorescent Tag Can Tell You"
    LESSON = "Fluorescent Protein Tagging"

    def construct(self):
        branch = branch_world(strength=0.36)
        question = question_card("Where does it go?", y=3.25, size=43).shift(LEFT * 2.5)
        self.add(branch, question)
        self.at("those green dots", lead=0.45)
        self.play(Transform(branch[-1], branch_world()[-1]), run_time=0.70)

        self.at("we can see", lead=0)
        title = T(self.TITLE, 43, TEXT, font=TITLE_FONT).move_to(point(-0.5, 3.39))
        lesson = label(self.LESSON, x=-1.38, y=-3.17, color=TEAL, size=28)
        self.play(FadeOut(question), run_time=0.22)
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.24)
        self.finish()


class S02Tag(FilmScene):
    def construct(self):
        branch = branch_world()
        art = branch[:4].set_z_index(-5)
        markings = branch[4:]
        tag = block(1.69, 1.32, GREEN, point(0, -1.08), fill=0.56)
        self.add(art, markings)
        self.at("green fluorescent protein")
        self.play(FadeOut(markings), run_time=0.27)
        self.play(Transform(art, close_branch()), FadeIn(tag, scale=0.69), run_time=0.84)
        self.at("or gfp")
        name = place_label(T("GFP", 36, GREEN), tag, dirs=(DOWN,), buff=0.30)
        self.play(FadeIn(name), run_time=0.32)

        self.at("gives off green", lead=0.34)
        beam = excitation(tag.get_center())
        shine = spot(tag.get_center(), 0.80, strength=0.57).set_z_index(-1)
        self.play(FadeIn(beam), run_time=0.34)
        self.play(FadeIn(shine), tag.animate.set_fill(GREEN, opacity=1), run_time=0.43)

        self.at("join its gene", lead=0.38)
        self.play(FadeOut(beam), FadeOut(shine), tag.animate.set_fill(GREEN, opacity=0.56), run_time=0.28)
        self.play(FadeOut(name), FadeOut(tag), run_time=0.25)
        other = block(3.57, 0.75, GREY, point(-3.10, -1.14))
        gfp_gene = block(1.82, 0.75, GREEN, point(3.24, -1.14))
        self.play(FadeIn(other), FadeIn(gfp_gene), run_time=0.40)
        self.play(other.animate.move_to(point(-1.01, -1.14)),
                  gfp_gene.animate.move_to(point(1.69, -1.14)), run_time=1.13)

        self.at("the cell makes")
        product = scaffold(glowing=False)
        self.play(ReplacementTransform(VGroup(other, gfp_gene), product), run_time=1.07)
        self.at("so green light marks", lead=0.52)
        beam = excitation(product[-1].get_center(), width=3.3)
        self.play(FadeIn(beam), run_time=0.39)
        self.play(Transform(product, scaffold()), run_time=0.53)
        self.at("its location", lead=-0.33)
        self.play(FadeOut(beam), Transform(product, scaffold(glowing=False)), run_time=0.40)
        self.finish()


class S03Location(FilmScene):
    HOLD = -TAIL

    def construct(self):
        close, tagged = close_branch(), scaffold(glowing=False)
        self.add(close, tagged)
        self.at("here the tagged protein", lead=-0.70)
        name = label("Gephyrin", y=-2.21, size=37)
        self.play(FadeIn(name), run_time=0.32)

        self.at("it forms a scaffold")
        contact = synapse_contact()
        self.play(FadeIn(contact), run_time=0.49)
        self.play(tagged.animate.shift(point(0, 0.53)), run_time=0.89)
        self.at("inhibitory synapses")
        synapse = place_label(T("Inhibitory synapse", 33), contact, dirs=(RIGHT,), buff=0.52)
        self.play(FadeIn(synapse), run_time=0.34)

        self.at("pull back", lead=0.30)
        self.play(FadeOut(name), FadeOut(synapse), run_time=0.25)
        broad = branch_world()
        foreground = VGroup(contact, tagged)
        detail = foreground.copy().shift(BRANCH_FOCUS - CLOSE_FOCUS)
        detail.scale(1 / BRANCH_ZOOM, about_point=BRANCH_FOCUS)
        markings = broad[4:].copy().fade(1)
        self.add(markings)

        def pull_back(picture, progress):
            art, marks, synapse_detail = picture
            zoom = BRANCH_ZOOM ** (1 - progress)
            art.become(branch_view(broad[:4].copy(), zoom).set_z_index(-5))
            visible = branch_view(broad[4:].copy(), zoom)
            reveal = np.clip((progress - 0.28) / 0.54, 0, 1)
            for index, (contact_mark, dot) in enumerate(zip(*visible)):
                gap = min(6.75 - abs(dot.get_x()) - dot.width / 2,
                          3.0 - abs(dot.get_y()) - dot.height / 2)
                strength = np.clip(gap / 0.35, 0, 1) * reveal
                if index == SYNAPSE_INDEX:
                    strength *= progress ** 2
                contact_mark.fade(1 - strength)
                dot.fade(1 - strength)
            marks.become(visible)
            synapse_detail.become(branch_view(detail.copy(), zoom).fade(progress ** 2))

        self.play(UpdateFromAlphaFunc(VGroup(close, markings, foreground), pull_back), run_time=5.05)
        self.finish()


class S04Sensor(FilmScene):
    def construct(self):
        dot = spot(point(0, 0.27), 0.30)
        self.add(intracellular_field(), dot)
        self.at("report a signal")
        self.play(Transform(dot, spot(dot.get_center(), 0.30, strength=0.43)), run_time=0.76)

        self.at("calcium acts", lead=0.55)
        ions = free_calcium()
        calcium = label("Calcium", x=-3.70, color=PURPLE, size=36)
        self.play(FadeOut(dot, scale=0.72), run_time=0.23)
        self.play(FadeIn(ions), run_time=0.55)
        self.play(FadeIn(calcium), run_time=0.31)

        self.at("one calcium sensor")
        model = sensor()
        self.play(FadeOut(calcium), FadeOut(ions), run_time=0.23)
        self.play(FadeIn(model), run_time=0.76)
        self.at("cyan and yellow", lead=0.14)
        cyan_at, yellow_at, _, _ = sensor_positions(False)
        cyan = label("Cyan", x=cyan_at[0], y=2.99, color=BLUE)
        yellow = label("Yellow", x=yellow_at[0], y=2.99, color=YELLOW)
        self.play(FadeIn(cyan), FadeIn(yellow), run_time=0.34)

        self.at("between them sit")
        self.play(FadeOut(cyan), FadeOut(yellow), model[2].animate.set_stroke(TEXT, 4), run_time=0.42)
        self.at("called calmodulin")
        cup_name = label("Calmodulin", x=-3.65, y=-2.91, size=33)
        self.play(FadeIn(cup_name), run_time=0.33)
        self.at("a short piece")
        self.play(FadeIn(short_piece_label()), FadeOut(cup_name),
                  model[3].animate.set_stroke(TEXT, 5), model[2].animate.set_stroke(LINK, 2.5), run_time=0.31)
        self.finish()


class S05Transfer(FilmScene):
    def construct(self):
        model = sensor()
        short = short_piece_label()
        model[3].set_stroke(TEXT, 5)
        self.add(intracellular_field(), model, short)
        self.at("when calcium rises")
        ions = free_calcium()
        self.play(FadeIn(ions, shift=point(0.38, 0.18)), run_time=0.98)
        self.at("it binds calmodulin")
        bound = bound_calcium(False)
        entering = VGroup(ions[0], ions[1])
        ions.remove(*entering)
        self.add(entering)
        self.play(ReplacementTransform(entering, bound), run_time=0.78)

        self.at("which grips")
        grip = sensor(closure=0.44)
        grip[3].set_stroke(TEXT, 5)
        self.play(Transform(model, grip), Transform(bound, bound_calcium(0.44)),
                  short.animate.set_x(grip[3].get_x()), run_time=1.18)
        self.at("and pulls the ends")
        self.play(Transform(model, sensor(closure=1)), FadeOut(short),
                  Transform(bound, bound_calcium(True)), run_time=1.58)

        self.at("shine light")
        self.play(FadeIn(sensor_beam()), run_time=0.35)
        self.play(Transform(model, sensor(closure=1, signal=0.06)), run_time=0.48)

        self.at("some energy passes")
        cyan_at, yellow_at, _, _ = sensor_positions(True)
        a = cyan_at + point(1.20, 0.16)
        b = yellow_at + point(-1.20, 0.16)
        path = CubicBezier(a, a + point(0.20, 0.43), b + point(-0.20, 0.43), b)
        energy = spot(a, 0.111, color=YELLOW)
        self.play(FadeIn(energy, scale=0.6), run_time=0.22)
        self.play(MoveAlongPath(energy, path), run_time=1.17)
        self.at("making yellow brighter", lead=0.48)
        self.play(FadeOut(energy), Transform(model, sensor(closure=1, signal=HIGH_SIGNAL)),
                  run_time=1.24)
        self.finish()


class S06Predict(FilmScene):
    def construct(self):
        model = sensor(closure=1, signal=HIGH_SIGNAL)
        wash = sensor_beam()
        free, bound = high_calcium()
        self.add(intracellular_field(), wash, model, free, bound)
        box, fraction, track, fill = ratio_display()
        top, rule, bottom = fraction
        self.at("to track the change")
        self.play(FadeIn(box), run_time=0.53)
        self.at("divide the yellow")
        self.play(FadeIn(top), Create(rule), run_time=0.45)
        self.at("the cyan brightness")
        self.play(FadeIn(bottom), run_time=0.39)
        self.at("this ratio rises", lead=0.38)
        self.play(FadeIn(track), run_time=0.34)
        self.at("rises when calcium")
        up = ratio_arrow(up=True)
        self.add(up)
        self.play(GrowFromEdge(fill, DOWN), run_time=1.15)
        self.play(FadeOut(up), run_time=0.23)

        self.at("if calcium drops", lead=0)
        pending = ratio_display(None)[-1]
        self.play(FadeOut(free, shift=LEFT * 0.7), FadeOut(wash), FadeOut(fill), FadeIn(pending),
                  Transform(model, sensor(closure=1)), run_time=0.81)
        self.at("the ends move apart")
        self.play(FadeOut(bound, shift=DOWN * 0.42), Transform(model, sensor()), run_time=1.28)

        self.at("what should happen", lead=0.14)
        self.play(FadeIn(prediction()), run_time=0.47)
        self.finish()


class S07Think(PredictPause):
    QUESTION = PREDICTION
    CARD = PREDICT_CARD

    def construct(self):
        self.add(intracellular_field(), sensor(), ratio_display(None), schematic(), prediction())
        self.wait(self.narration_s)


class S08Reveal(FilmScene):
    def construct(self):
        # Replay the drop from the measured high-calcium state after the question.
        model = sensor(closure=1, signal=HIGH_SIGNAL)
        ions = high_calcium()
        display = ratio_display()
        self.add(intracellular_field(), sensor_beam(), model, ions, display)
        self.at("as calcium drops")
        self.play(FadeOut(ions[0], shift=point(-0.55, -0.19)), run_time=0.80)

        self.at("the grip loosens")
        self.play(FadeOut(ions[1], shift=DOWN * 0.36),
                  Transform(model, sensor(signal=HIGH_SIGNAL)), run_time=1.68)

        self.at("less energy passes")
        cyan_at, yellow_at, _, _ = sensor_positions(False)
        a = cyan_at + point(0.95, 0.27)
        b = yellow_at + point(-0.95, 0.27)
        path = CubicBezier(a, a + point(1.15, 0.63), b + point(-1.15, 0.63), b)
        energy = spot(a, 0.064, color=YELLOW, strength=0.72)
        self.play(FadeIn(energy), run_time=0.19)
        self.play(MoveAlongPath(energy, path), run_time=1.47)
        self.play(FadeOut(energy), run_time=0.20)

        self.at("yellow gives off less")
        fill = display[-1]
        self.play(Transform(model, sensor(signal=LOW_SIGNAL)), fill.animate.set_fill(opacity=0.38), run_time=1.42)
        self.at("falls", lead=0.04)
        down = ratio_arrow(up=False)
        self.add(down)
        self.play(Transform(fill, ratio_fill(LOW_SIGNAL)), run_time=0.76)
        self.play(FadeOut(down), run_time=0.22)

        self.at("the readout follows", lead=0)
        closure = ValueTracker(0)
        self.change_sensor_ratio(model, fill, closure, 1, run_time=2.28)
        self.change_sensor_ratio(model, fill, closure, 0, run_time=1.77)
        self.finish()


class S09Pitfall(FilmScene):
    def construct(self):
        model, readout = sensor(signal=LOW_SIGNAL), ratio_display(LOW_SIGNAL)
        wash = sensor_beam()
        self.add(intracellular_field(), wash, model, readout)
        body, address, tag = targeted_protein()
        tag.move_to(point(-3.46, 1.31)).set_z_index(1)
        self.at("for a location")
        self.play(FadeOut(readout[1:]), run_time=0.23)
        self.play(AnimationGroup(
            AnimationGroup(FadeOut(readout[0]), FadeOut(model), FadeOut(wash), run_time=0.63),
            AnimationGroup(FadeIn(body), FadeIn(tag), run_time=0.55),
            lag_ratio=0.60,
        ))

        self.at("some proteins carry", lead=0.15)
        self.play(FadeIn(address), run_time=0.41)
        self.at("at their very end")
        name = place_label(T("Tip address", 33, ORANGE), address, dirs=(DOWN,), buff=0.37)
        self.play(FadeIn(name), run_time=0.32)

        self.at("that address sends", lead=0.45)
        peroxisome = compartment()
        self.play(FadeOut(name), FadeIn(peroxisome), run_time=0.46)
        sample = VGroup(body, address)
        self.play(sample.animate.move_to(PEROXISOME_AT), run_time=1.28)
        self.at("called peroxisomes")
        peroxisome_name = label("Peroxisome", x=3.28, y=2.89, size=34)
        self.play(FadeIn(peroxisome_name), run_time=0.36)
        self.wait(0.63)
        self.play(sample.animate.move_to(VGroup(*targeted_protein()[:2])), run_time=0.89)

        self.at("a tag placed after")
        target = targeted_protein(masked=True)[2].set_z_index(1)
        self.play(Transform(tag, target), run_time=1.08)
        self.finish()


class S10Guard(FilmScene):
    def construct(self):
        body, address, tag = targeted_protein(masked=True)
        tag.set_z_index(1)
        peroxisome = compartment()
        name = label("Peroxisome", x=3.28, y=2.89, size=34)
        self.add(intracellular_field(), peroxisome, body, address, tag, name)
        self.at("put the tag where")
        self.play(Transform(tag, targeted_protein()[2].set_z_index(1)), run_time=1.06)
        self.at("stays exposed")
        tip = place_label(T("Tip address", 33, ORANGE), address, dirs=(DOWN,), buff=0.37)
        self.play(FadeIn(tip), run_time=0.32)

        self.at("then use a marker")
        compartments, outlines = marker_field()
        self.play(FadeOut(tip), FadeOut(name), run_time=0.25)
        self.play(FadeOut(body, scale=0.50), FadeOut(address, scale=0.50),
                  FadeOut(tag, scale=0.50), ReplacementTransform(peroxisome, compartments[2]),
                  FadeIn(compartments[:2], scale=0.72), run_time=0.89)
        self.at("shows where the peroxisomes")
        self.play(LaggedStart(*[Create(outline) for outline in outlines], lag_ratio=0.18), run_time=0.94)
        marker, tagged = marker_key()
        self.play(FadeIn(marker), run_time=0.32)

        self.at("check whether")
        check = question_card("Do the signals overlap?", **PREDICT_CARD)
        self.play(FadeIn(check), run_time=0.38)
        self.at("tagged protein")
        spots = marker_comparison()
        self.play(FadeIn(tagged), FadeIn(spots), run_time=0.55)
        self.at("light up the same spots", lead=-0.16)
        self.play(outlines[1].animate.set_stroke(MARKER, 9), run_time=0.61)
        self.finish()


class S11Cameleon(FilmScene):
    def construct(self):
        compartments, outlines = marker_field(highlight=True)
        marker, tagged = marker_key()
        check = question_card("Do the signals overlap?", **PREDICT_CARD)
        field = intracellular_field()
        spots = marker_comparison()
        self.add(field, compartments, outlines, spots, marker, tagged, check)
        self.at("miyawaki")
        model = sensor()
        self.play(FadeOut(marker), FadeOut(tagged), FadeOut(check), run_time=0.23)
        self.play(FadeOut(compartments), FadeOut(outlines), FadeOut(spots), FadeIn(model), run_time=0.84)
        credit = label("Miyawaki, Tsien and colleagues", x=-1.12, size=34)
        self.play(FadeIn(credit), run_time=0.37)

        self.at("called chameleon")
        name = label("Cameleon", x=-1.8, size=39)
        self.play(swap(credit, name, run_time=0.52))
        self.at("1997")
        year = label("1997", x=1.19, color=GOLD, size=34)
        self.play(FadeIn(year), run_time=0.28)

        self.at("its shifting balance")
        ratio = ratio_display(LOW_SIGNAL)
        wash = sensor_beam()
        self.play(FadeIn(wash), FadeIn(ratio[0]), run_time=0.29)
        self.play(Transform(model, sensor(signal=LOW_SIGNAL)), FadeIn(ratio[1:]), run_time=0.49)
        ions = high_calcium()
        self.change_sensor_ratio(model, ratio[-1], ValueTracker(0), 1, run_time=1.76, extra=(FadeIn(ions),))

        self.at("measure protein amounts")
        self.play(FadeOut(name), FadeOut(year), FadeOut(ratio), FadeOut(ions), run_time=0.37)
        self.play(FadeOut(model, scale=0.68), FadeOut(wash), FadeOut(field), FadeIn(large_cell(), scale=0.85),
                  run_time=1.18)
        self.finish()


class S12Whi5(FilmScene):
    def construct(self):
        large = large_cell()
        little = comparison_cell(point(-3.27, -0.38), 3.65, 3.65)
        self.add(large)
        self.at("in 2015")
        year = label("2015", x=-4.62, y=0.14, color=GOLD, size=34)
        self.play(FadeIn(year), run_time=0.34)
        self.at("kurt schmoller")
        credit = label("Schmoller, Skotheim and colleagues", x=0, y=3.18, size=32)
        self.play(FadeIn(credit), run_time=0.34)

        self.at("tagged a protein")
        bigger_dots = whi5_spots(large)
        self.play(FadeIn(bigger_dots, scale=0.92), run_time=0.55)
        self.at("called y5")
        whi = label("Tagged Whi5", color=GREEN, size=37)
        self.play(FadeOut(year), FadeOut(credit), run_time=0.27)
        self.play(FadeIn(whi), run_time=0.34)

        self.at("at birth", lead=0.45)
        self.play(VGroup(large, bigger_dots).animate.shift(RIGHT * 2.82),
                  FadeIn(little, scale=0.83), run_time=0.76)
        self.at("small daughter cells", lead=0.32)
        small_label = label("Small daughter cell", x=-3.27, y=2.08, size=32)
        self.play(FadeIn(small_label), run_time=0.32)
        self.at("about as many")
        self.play(FadeIn(whi5_spots(little), scale=0.9), run_time=0.76)
        self.at("as larger cells")
        big_label = label("Larger cell", x=2.82, y=2.86, size=32)
        self.play(FadeIn(big_label), run_time=0.32)

        self.at("in less space")
        self.play(little.animate.set_stroke(GREEN, 4.2), run_time=0.52)
        self.at("more concentrated")
        takeaway = caption("More concentrated", size=34, color=GREEN, y=-2.91).shift(LEFT * 2.37)
        self.play(FadeIn(takeaway), run_time=0.42)
        self.finish()


class S13End(EndCard):
    LINE = "Fluorescent tags reveal where proteins go and when signals change."
