"""A schematic mouse-to-DNA view of Cre-lox excision and inversion."""

from bp_parts import *
from bp_style import EndCard

# Color map: blue target, yellow loxP, green Cre, white flanking DNA.
# Orange marks scratching, and teal marks tamoxifen.
MAGENTA = "#EF8AC7"  # asymmetric loxP spacer
ORANGE = "#F29E4C"   # touch and scratching
PURPLE = "#B58CD9"   # Flp and inactive ER
FIELD = "#293744"
MEMBRANE = "#536878"
TISSUE = "#425767"
RIM = "#819CAD"


def xy(x, y):
    return np.array([x, y, 0.0])


def line(x0, y0, x1, y1, color=TEXT, width=4):
    return Line(xy(x0, y0), xy(x1, y1), color=color, stroke_width=width)


def path(points, color, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly([xy(*p) for p in points])


def ellipse(w, h, x=0, y=0, stroke=MEMBRANE, fill=FIELD, opacity=1, width=3):
    return Ellipse(width=w, height=h, stroke_color=stroke, stroke_width=width,
                   fill_color=fill, fill_opacity=opacity).move_to(xy(x, y))


def block(w, h, x, y, color, opacity=0.24, stroke=2.5):
    return RoundedRectangle(width=w, height=h, corner_radius=min(0.13, h * 0.24),
                            stroke_color=color, stroke_width=stroke,
                            fill_color=color, fill_opacity=opacity).move_to(xy(x, y))


def site(x, y, direction=1, size=0.72, outlined=False):
    return Polygon(xy(-0.42, 0.48), xy(0.48, 0), xy(-0.42, -0.48),
                   color=YELLOW, stroke_width=3, fill_opacity=0 if outlined else 1).scale(
                       size * 0.96).stretch(direction, 0).move_to(xy(x, y))


def rails(x0, x1, y, color=TEXT, gap=0.15, width=4):
    return VGroup(*(line(x0, y + offset, x1, y + offset, color, width)
                    for offset in (-gap, gap)))


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to(xy(x, y))


def heading(text, color=TEXT):
    return label(text, 0, 3.22, color, 38)


def frame():
    return ellipse(13.25, 5.45, y=-0.06).set_z_index(-5)


def bracket(x0, x1, y, color=TEXT, direction=1):
    return VGroup(line(x0, y, x1, y, color, 2.2),
                  line(x0, y, x0, y + direction * 0.13, color, 2.2),
                  line(x1, y, x1, y + direction * 0.13, color, 2.2))


def mouse(embryo=False):
    if embryo:
        outline = [(-3.05, 0.16), (-3.80, 1.21), (-3.15, 2.34), (-1.56, 2.63),
                   (-0.72, 2.07), (0.85, 2.09), (2.78, 1.23), (3.18, -0.12),
                   (2.10, -1.75), (0.14, -2.35), (-1.19, -1.72), (-1.08, -0.83),
                   (-2.02, -0.43), (-3.05, 0.16)]
        tail = [(2.55, -0.97), (3.56, -1.48), (4.32, -2.02),
                (4.02, -2.40), (3.38, -2.30)]
    else:
        outline = [(-4.0, 0.08), (-3.21, 0.86), (-2.53, 1.05), (-1.85, 1.67),
                   (-0.12, 2.03), (1.58, 1.88), (2.95, 1.02), (3.24, -0.52),
                   (2.44, -1.42), (1.34, -1.47), (0.89, -1.14), (-0.68, -1.12),
                   (-1.28, -1.59), (-2.10, -1.55), (-1.88, -0.96), (-3.05, -0.40),
                   (-4.0, 0.08)]
        tail = [(2.97, -0.49), (4.02, -0.84), (4.78, -1.43), (4.98, -2.01), (4.46, -2.17)]
    body = path(outline, RIM, 4).set_fill(FIELD, opacity=1)
    tail = path(tail, RIM, 5)
    if embryo:
        head = ellipse(1.23, 0.8, -2.57, 1.33, RIM, TISSUE).rotate(-0.28)
        eye = Dot(xy(-3.18, 0.92), radius=0.10, color=BG)
        regions = VGroup(head, ellipse(1.36, 1.0, -0.58, 0.55, RIM, TISSUE).rotate(-0.32),
                         ellipse(1.55, 1.07, 1.50, 0.52, RIM, TISSUE).rotate(-0.40),
                         ellipse(1.27, 0.87, 0.73, -1.15, RIM, TISSUE).rotate(0.16))
    else:
        ear = ellipse(1.06, 1.23, -2.27, 1.21, RIM, TISSUE).rotate(-0.28)
        eye = Dot(xy(-3.18, 0.44), radius=0.11, color=TEXT)
        regions = VGroup(ear)
    g = VGroup(tail, body, regions, eye)
    g.regions = regions
    return g


def embryo_state(genes=True):
    embryo = mouse(embryo=True)
    tiles = VGroup(*(block(0.52, 0.25, r.get_x(), r.get_y(), BLUE, 0.94, 1)
                     for r in embryo.regions))
    if genes:
        embryo.add(tiles)
    return embryo, tiles


def embryo_close():
    embryo, _ = embryo_state(genes=False)
    return embryo.scale(1.085, about_point=xy(0.8, 0.35)).shift(xy(-0.05, 0.12))


def chromosome(direction=1, flipped=False, y=0, altered=False, width=12.0):
    half = width / 2
    span = width * 0.23
    outside = VGroup(rails(-half, -span, y), rails(span, half, y))
    target = target_tile(span, y, flipped)
    left = site(-span, y, outlined=altered)
    right = site(span, y, direction=direction, outlined=altered)
    return VGroup(outside, target, left, right)


def target_tile(half, y, flipped=False, h=0.92):
    notch = half * (-0.53 if not flipped else 0.53)
    bottom, top = y - h / 2, y + h / 2
    return Polygon(xy(-half, bottom), xy(half, bottom), xy(half, top),
                   xy(notch + 0.22, top), xy(notch, top - h * 0.32),
                   xy(notch - 0.22, top), xy(-half, top),
                   stroke_color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=0.43)


def joined(y=-1.55, width=12.0):
    return VGroup(rails(-width / 2, width / 2, y), site(0, y))


def circle_product(x=0, y=0.83, radius=1.42):
    circle = Circle(radius=radius, color=BLUE, stroke_width=12,
                    fill_color=BLUE, fill_opacity=0.095).move_to(xy(x, y))
    return VGroup(circle, site(x, y + radius, size=min(0.65, radius * 1.3)))


def excised_product(x=0, y=0.83, radius=1.42):
    circle, marker = circle_product(x, y, radius)
    marker.move_to(circle.get_bottom())
    return VGroup(circle, marker)


def cell_chromosome():
    # Same single highlighted site appears at the end of the title and start of the close-up.
    return VGroup(rails(-5.85, 5.85, 0), block(1.08, 0.73, 0, 0, YELLOW, 0.7))


TOP = ("ATAACTTCGTATA", "ATGTATGC", "TATACGAAGTTAT")
BOTTOM = ("TATTGAAGCATAT", "TACATACG", "ATATGCTTCAATA")
GROUP_SIZES = (13, 8, 13)
PITCH = 0.334
BASE_X = -17 * PITCH
TOP_Y, BOTTOM_Y = 0.63, -0.63


def base_edges(group):
    left = BASE_X + PITCH * sum(GROUP_SIZES[:group])
    return left, left + PITCH * GROUP_SIZES[group]


def site_strip(colors=(YELLOW, MAGENTA, YELLOW)):
    bands = VGroup()
    for i, (count, color) in enumerate(zip(GROUP_SIZES, colors)):
        left, right = base_edges(i)
        band = block(right - left - 0.018, 2.16, (left + right) / 2, 0, color, 0.155, stroke=0)
        ticks = VGroup(*(VGroup(line(left + PITCH * j, -0.12, left + PITCH * j, 0.12, color, 1.5),
                                 line(left + PITCH * j, -1.05, left + PITCH * j, -0.93, color, 1),
                                 line(left + PITCH * j, 0.93, left + PITCH * j, 1.05, color, 1))
                         for j in range(1, count)))
        bands.add(VGroup(band, ticks))
    return bands


def base_letters(parts, y):
    row = VGroup()
    for i, letters in enumerate(parts):
        color = MAGENTA if i == 1 else YELLOW
        left, _ = base_edges(i)
        row.add(VGroup(*(M(base, 29, color).move_to(xy(left + (j + 0.5) * PITCH, y))
                         for j, base in enumerate(letters))))
    return row


def strand_ends():
    return VGroup(*(label(word, x, y, size=29)
                    for x, y, word in [(-6.01, TOP_Y, "5′"), (6.01, TOP_Y, "3′"),
                                       (-6.01, BOTTOM_Y, "3′"), (6.01, BOTTOM_Y, "5′")]))


def spacer_label():
    return label("Spacer", 0, 1.52, MAGENTA, 34)


def strip_bracket():
    return VGroup(bracket(BASE_X, -BASE_X, 2.34, direction=-1),
                  label("34 base pairs", 0, 3.11, size=37))


def trace(scene, x0, x1, y, color, duration, row_y, radius=0.073):
    # A bead and its growing underline track the reading direction of one strand.
    guide = line(x0, y, x1, y, color, 3)
    bead = Dot(xy(x0, y), radius=radius, color=color)
    wash = Rectangle(width=abs(x1 - x0) + 0.24, height=0.69, stroke_width=0,
                     fill_color=color, fill_opacity=0.29).set_z_index(-2)
    wash.move_to(xy((x0 + x1) / 2, row_y))
    from_edge = LEFT if x0 < x1 else RIGHT
    scene.play(Create(guide), MoveAlongPath(bead, guide.copy()), GrowFromEdge(wash, from_edge),
               run_time=duration, rate_func=linear)
    return VGroup(guide, bead, wash)


def cre(x, y):
    return ellipse(0.82, 0.61, x, y, GREEN, GREEN, 0.63, 3.2)


LOOP_Y = -1.55


def loop_strip(a):
    """Bend the original segment while keeping its two ends attached to the sites."""
    d = interpolate(2.76, 0.78, a)
    t = np.linspace(0, 1, 49)
    x = -d * np.cos(PI * t) - 2.40 * a * np.sin(TAU * t)
    y = LOOP_Y + 4.12 * a * np.sin(PI * t)
    blue = path(list(zip(x, y)), BLUE, 15)
    accent = path(list(zip(x, y + 0.09)), BLUE, 4)
    arms = VGroup(block(0.92, 0.38, -d, LOOP_Y, YELLOW, 0.25),
                  block(0.92, 0.38, d, LOOP_Y, YELLOW, 0.25))
    for k, sx in enumerate((-d, d)):
        arms[k].add(block(0.19, 0.38, sx, LOOP_Y, MAGENTA, 0.85, 1.1))
    return VGroup(VGroup(rails(-6.0, -d, LOOP_Y), rails(d, 6.0, LOOP_Y)),
                  blue, accent, arms)


def docked(a):
    d = interpolate(2.76, 0.78, a)
    return VGroup(*(cre(x + dx, LOOP_Y + dy) for x in (-d, d) for dx, dy in ((-0.35, -0.52), (0.35, 0.52))))


def complex_outline():
    return ellipse(3.32, 2.25, y=LOOP_Y, stroke=GREEN, opacity=0, width=2.25)


class S01Hook(SpokenScene):
    def construct(self):
        embryo, tiles = embryo_state()
        q = question_card("Which tissue needs it?", y=3.29, color=YELLOW, size=45).move_to(xy(0, 3.29))
        self.add(embryo)
        self.at("Which tissue")
        self.play(FadeIn(q), embryo.animate.scale(1.045), run_time=1.6)
        self.at("whole body knockout")
        self.play(LaggedStart(*(FadeOut(tile, scale=0.35) for tile in tiles), lag_ratio=0),
                  embryo[1].animate.set_fill("#313948"), run_time=1.35)
        embryo.remove(tiles)
        self.at("With the gene")
        self.play(Transform(embryo, embryo_close()), run_time=3.9)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Cre-lox and binary expression systems"
    TITLE = "How Cre-lox Excises and Inverts DNA"

    def construct(self):
        embryo = embryo_close()
        cell = frame()
        track = cell_chromosome()
        title = fit_text(self.TITLE, max_w=12.35, size=46, color=TEXT,
                         font=TITLE_FONT).move_to(xy(0, 3.29))
        self.add(embryo)
        focus = embryo.regions[1].get_center()
        self.play(FadeOut(embryo, shift=DOWN * 0.38, run_time=0.48),
                  FadeIn(cell, scale=0.26, target_position=focus, run_time=0.48),
                  FadeIn(title, run_time=0.20))
        self.play(FadeIn(track), run_time=0.49)
        self.wait(1.06)
        self.play(FadeOut(title), run_time=0.27)
        self.finish()


class S03Site(SpokenScene):
    def construct(self):
        track = cell_chromosome()
        strip = site_strip((YELLOW, YELLOW, YELLOW))
        measure = strip_bracket()
        self.add(frame(), track)
        self.at("Each LOX")
        self.play(FadeOut(track[0]), ReplacementTransform(track[1], strip), run_time=1.22)
        self.at("34 base pairs")
        self.play(Create(measure[0]), FadeIn(measure[1]), run_time=0.9)
        _, middle, last = site_strip()
        self.at("13 base pair arm")
        self.play(strip[0][0].animate.set_fill(YELLOW, 0.31), run_time=0.87)
        self.at("8 base pair spacer")
        self.play(Transform(strip[1], middle), FadeIn(spacer_label()), run_time=1.0)
        self.at("another 13")
        self.play(strip[2][0].animate.set_fill(YELLOW, 0.31),
                  strip[0][0].animate.set_fill(YELLOW, 0.105), run_time=1.08)
        self.play(Transform(strip[2], last), run_time=0.58)
        self.finish()


class S04Sequence(SpokenScene):
    def construct(self):
        top = base_letters(TOP, TOP_Y)
        bottom = base_letters(BOTTOM, BOTTOM_Y)
        ends = strand_ends()
        measure = strip_bracket()
        self.add(frame(), site_strip(), spacer_label(), measure)
        self.at("The arms")
        self.play(FadeIn(top, shift=UP * 0.11), FadeIn(ends[0]), FadeIn(ends[1]),
                  FadeOut(measure), run_time=0.88)
        self.play(FadeIn(bottom, shift=DOWN * 0.11), FadeIn(ends[2]), FadeIn(ends[3]), run_time=1.05)
        self.at("Read the first")
        l0, l1 = base_edges(0)
        r0, r1 = base_edges(2)
        left_trace = trace(self, l1 - 0.13, l0 + 0.13, -1.31, YELLOW, 2.65, BOTTOM_Y)
        self.at("and you get")
        self.play(FadeOut(left_trace), run_time=0.24)
        right_trace = trace(self, r0 + 0.13, r1 - 0.13, 1.30, YELLOW, 1.32, TOP_Y)
        self.play(FadeOut(right_trace), run_time=0.32)
        self.finish()


class S05Direction(SpokenScene):
    def construct(self):
        panel = frame()
        strip = site_strip()
        top, bottom = base_letters(TOP, TOP_Y), base_letters(BOTTOM, BOTTOM_Y)
        spacer = spacer_label()
        ends = strand_ends()
        self.add(panel, strip, top, bottom, spacer, ends)
        self.at("A palindrome")
        l0, l1 = base_edges(0)
        r0, r1 = base_edges(2)
        read1 = trace(self, l1 - 0.13, l0 + 0.13, -1.31, YELLOW, 2.0, BOTTOM_Y)
        read2 = trace(self, r0 + 0.13, r1 - 0.13, 1.30, YELLOW, 2.1, TOP_Y)
        self.at("The arms form")
        arms = VGroup(strip[0], strip[2], top[0], top[2], bottom[0], bottom[2])
        self.play(FadeOut(read1), FadeOut(read2), FadeOut(ends),
                  arms.animate.set_opacity(0.16), run_time=0.95)
        self.at("the spacer gives")
        expanded_letters = [
            letter.animate.scale(1.37).move_to(xy(letter.get_x() * 2.45, letter.get_y() * 1.40))
            for row in (top[1], bottom[1]) for letter in row
        ]
        self.play(FadeOut(arms), strip[1].animate.stretch(2.45, 0).stretch(1.40, 1),
                  spacer.animate.shift(UP * 0.40), *expanded_letters, run_time=0.78)
        a, b = -3.0, 3.0
        guides = VGroup(Arrow(xy(a, 1.25), xy(b, 1.25), buff=0, color=MAGENTA, stroke_width=3),
                        Arrow(xy(b, -1.25), xy(a, -1.25), buff=0, color=MAGENTA, stroke_width=3))
        directions = VGroup(*(label(word, x, y, MAGENTA, 28)
                              for x, y, word in [(-3.71, 1.25, "5′"), (3.71, 1.25, "3′"),
                                                 (-3.71, -1.25, "3′"), (3.71, -1.25, "5′")]))
        self.play(GrowArrow(guides[0]), GrowArrow(guides[1]), FadeIn(directions), run_time=2.55)
        self.at("The arrow marks")
        core = site(0, 0)
        self.play(FadeOut(spacer), FadeOut(guides), FadeOut(directions), FadeOut(top[1]), FadeOut(bottom[1]), run_time=0.27)
        self.play(ReplacementTransform(strip[1], core), run_time=0.42)
        dna = chromosome()
        self.play(ReplacementTransform(core, dna[2]), FadeIn(VGroup(dna[0], dna[1], dna[3])),
                  run_time=1.46)
        self.finish()


class S06Loop(SpokenScene):
    def construct(self):
        dna = chromosome()
        panel = frame()
        docks = docked(0).shift(UP * -LOOP_Y)
        self.add(panel, dna)
        self.at("Cre is the enzyme")
        arms = loop_strip(0)[3].shift(UP * -LOOP_Y)
        self.play(ReplacementTransform(VGroup(dna[2], dna[3]), arms), run_time=0.8)
        name = heading("Cre", GREEN)
        self.at("binds the arms")
        self.play(FadeIn(docks[0]), FadeIn(docks[2]), FadeIn(name), run_time=0.86)
        self.at("one protein per arm")
        self.play(FadeIn(docks[1]), FadeIn(docks[3]), run_time=0.88)
        self.remove(*docks)
        self.add(docks)
        self.at("The DNA between")
        flat = loop_strip(0)
        old = VGroup(dna[0], dna[1], arms)
        self.play(ReplacementTransform(old, flat), FadeOut(name), docks.animate.shift(UP * LOOP_Y),
                  run_time=0.9)
        slide = ValueTracker(0)
        flat.add_updater(lambda mob: mob.become(loop_strip(slide.get_value())))
        docks.add_updater(lambda mob: mob.become(docked(slide.get_value())))
        self.play(slide.animate.set_value(0.92), run_time=4.02, rate_func=smooth)
        self.at("Four Cre proteins")
        outline = complex_outline()
        self.play(slide.animate.set_value(1), Create(outline), run_time=2.7)
        flat.clear_updaters()
        docks.clear_updaters()
        self.finish()


def junction_edges():
    outer = VGroup(
        path([(-1.24, -0.63), (-2.43, 0.04), (-2.52, 1.42), (-1.40, 2.43),
              (0.0, 2.64), (1.40, 2.43), (2.52, 1.42), (2.43, 0.04), (1.24, -0.63)], BLUE, 12),
        path([(-1.24, -1.32), (-2.78, -1.54), (-4.42, -1.55), (-6, -1.55)], TEXT, 7),
        path([(1.24, -1.32), (2.78, -1.54), (4.42, -1.55), (6, -1.55)], TEXT, 7),
    )
    return outer


def exchange_tracks(cross=False):
    upper, lower = -0.63, -1.32
    rows = VGroup(line(-1.24, upper + 0.12, 1.24, upper + 0.12, BLUE, 5),
                  line(-1.24, lower - 0.12, 1.24, lower - 0.12, TEXT, 5))
    blue_to, white_to = (lower + 0.12, upper - 0.12) if cross else (upper - 0.12, lower + 0.12)
    rows.add(
        path([(-1.24, upper - 0.12), (-0.50, upper - 0.12), (0.50, blue_to), (1.24, blue_to)], BLUE, 5),
        path([(-1.24, lower + 0.12), (-0.50, lower + 0.12), (0.50, white_to), (1.24, white_to)], TEXT, 5),
    )
    return rows


class S07Exchange(SpokenScene):
    def construct(self):
        loop, proteins, outline = loop_strip(1), docked(1), complex_outline()
        panel = frame()
        edges = junction_edges()
        tracks = exchange_tracks()
        blocks = VGroup(block(2.56, 0.46, 0, -0.63, MAGENTA, 0.24),
                        block(2.56, 0.46, 0, -1.32, MAGENTA, 0.24)).set_z_index(-1)
        tags = VGroup(label("Spacer", 3.42, -0.56, MAGENTA, 32),
                      label("Spacer", 3.04, -2.04, MAGENTA, 32))
        schematic = scope_tag(size=28, color=TEXT)
        self.add(panel, loop, proteins, outline, schematic)
        self.at("Strands swap")
        self.play(ReplacementTransform(VGroup(loop[0], loop[1], loop[2]), edges),
                  ReplacementTransform(loop[3], blocks), FadeIn(tracks),
                  FadeOut(proteins), FadeOut(outline), run_time=1.35)
        halo = ellipse(5.35, 2.08, y=-1.01, stroke=MAGENTA, fill=MAGENTA, opacity=0,
                       width=0).set_z_index(-2)
        self.at("the two sites")
        self.play(FadeIn(tags), blocks.animate.set_fill(MAGENTA, 0.42),
                  halo.animate.set_fill(MAGENTA, 0.27), run_time=2.60, rate_func=linear)
        self.at("The first exchange")
        self.play(Transform(tracks, exchange_tracks(cross=True)), FadeOut(halo),
                  blocks.animate.set_fill(MAGENTA, 0.12), run_time=2.55, rate_func=linear)
        self.at("connection called")
        name = heading("Holliday intermediate")
        self.play(FadeIn(name), blocks.animate.set_fill(MAGENTA, 0.36), run_time=1.38)
        self.at("A second strand exchange")
        self.play(FadeOut(name), FadeOut(tags), Transform(tracks, exchange_tracks()), run_time=0.5)
        circle = excised_product()
        chrom = joined()
        # Close the blue contour at the junction while the two flanks meet at the scar.
        circle_contour = Arc(radius=circle[0].width / 2, start_angle=-PI / 2, angle=-TAU,
                             arc_center=circle[0].get_center()).match_style(circle[0])
        left_rails = rails(0, -6, LOOP_Y)
        right_rails = rails(0, 6, LOOP_Y)
        circle_y = circle[1].get_y()
        self.play(Transform(edges[0], circle_contour),
                  Transform(edges[1], left_rails[0]), TransformFromCopy(edges[1], left_rails[1]),
                  Transform(edges[2], right_rails[0]), TransformFromCopy(edges[2], right_rails[1]),
                  *(Transform(track, line(-0.01, y, 0.01, y, color, 0))
                    for track, (y, color) in zip(tracks, ((circle_y, BLUE), (LOOP_Y, TEXT),
                                                         (circle_y, BLUE), (LOOP_Y, TEXT)))),
                  Transform(blocks[0], block(0.82, 0.46, 0, circle_y, YELLOW, 0.46).set_z_index(1)),
                  Transform(blocks[1], block(0.82, 0.46, 0, LOOP_Y, YELLOW, 0.46).set_z_index(1)),
                  run_time=2.08)
        self.remove(edges, tracks, left_rails[1], right_rails[1])
        self.add(circle[0], chrom[0])
        self.at("releases a closed")
        # Start each arrow at its tip with the same winding as the rounded box.
        for marker in (circle[1], chrom[1]):
            marker.reverse_points()
            marker.set_points(np.roll(marker.points, 4, axis=0))
        self.play(ReplacementTransform(blocks[0], circle[1]),
                  ReplacementTransform(blocks[1], chrom[1]), run_time=1.02)
        self.play(FadeOut(schematic), run_time=0.4)
        self.finish()


PRODUCT_X, PRODUCT_Y = 2.4, 0.67


class S08Products(SpokenScene):
    def construct(self):
        chrom = joined()
        circle = excised_product()
        self.add(frame(), chrom, circle)
        self.at("Same way")
        self.play(circle.animate.shift(xy(0.58, 0.02)), run_time=1.82)
        self.at("sites give excision")
        title = heading("Excision")
        self.play(FadeIn(title), circle.animate.shift(xy(0.36, 0.02)), run_time=1.14)
        self.at("site stays")
        anchor = SurroundingRectangle(chrom[1], color=YELLOW, buff=0.18, corner_radius=0.16)
        self.play(Create(anchor), circle.animate.shift(xy(0.41, 0.02)), run_time=1.48)
        self.at("one goes with")
        self.play(FadeOut(anchor), circle.animate.move_to(excised_product(2.1, 0.79)),
                  run_time=max(0.5, self.narration_s - self.elapsed()), rate_func=linear)
        self.play(FadeOut(title), circle.animate.move_to(excised_product(PRODUCT_X, PRODUCT_Y)),
                  run_time=3.0, rate_func=linear)
        self.finish()


def exon_view():
    chrom = joined(y=0.35, width=11.4)
    exons = VGroup(*(block(w, 0.62, x, 0.35, TEXT, 0.48, 2.5)
                     for x, w in [(-4.52, 1.28), (-2.28, 1.13), (2.05, 0.93), (4.64, 1.08)]))
    return VGroup(chrom, exons)


def rna(spliced=False):
    xs = [(-4.14, 1.38), (-2.66, 1.14), (-1.38, 0.95), (-0.12, 1.29)]
    if spliced:
        xs = [(-4.14, 1.38), (-2.46, 0.95), (-1.20, 1.29)]
    right = xs[-1][0] + xs[-1][1] / 2
    return VGroup(line(-5.24, -1.68, right, -1.68, TEAL, 5),
                  *(block(w, 0.41, x, -1.68, TEAL, 0.65, 1.5) for x, w in xs))


def outcome_cell(x, y, w=5.45, h=3.5, intact=False, active=False, flipped=False):
    cell = ellipse(w, h, x, y, stroke=GREEN if active else MEMBRANE, fill=FIELD).set_z_index(-3)
    if intact:
        dna = chromosome(direction=-1 if flipped else 1, flipped=flipped, width=w * 0.77)
    else:
        dna = joined(y=0, width=w * 0.77)
    dna.shift(xy(x, y - 0.12))
    return VGroup(cell, dna.set_z_index(1))


class S09Scar(SpokenScene):
    def construct(self):
        panel, chrom = frame(), joined()
        circle = excised_product(PRODUCT_X, PRODUCT_Y).set_z_index(3)
        gene = exon_view()
        scar = VGroup(bracket(-0.58, 0.58, 1.31, YELLOW, -1),
                      label("34 bp scar", 0, 1.80, YELLOW, 34))
        intron = VGroup(bracket(-1.53, 1.48, -0.36, direction=1),
                        label("Intron", 0, -0.82, size=30))
        self.add(panel, chrom, circle)
        self.at("34 base")
        self.play(ReplacementTransform(chrom, gene[0]),
                  Transform(circle, excised_product(3.22, 1.54, radius=0.59).set_z_index(3)), run_time=1.12)
        self.play(FadeIn(gene[1]), Create(scar[0]), FadeIn(scar[1]), run_time=0.86)
        self.at("an intron")
        self.play(Create(intron[0]), FadeIn(intron[1]), run_time=1.10)
        self.at("It can disrupt")
        strand = rna()
        rna_name = label("RNA", -3.22, -2.10, TEAL, 30)
        self.play(Create(strand), FadeIn(rna_name), run_time=1.32)
        self.at("splicing or expression")
        self.play(Transform(strand, rna(spliced=True)), run_time=1.50)
        self.at("coding DNA remains")
        self.play(gene[1].animate.set_fill(TEXT, 0.76), run_time=1.38)
        self.at("Without a replication origin")
        mother = outcome_cell(0, 0, w=10.9, h=5.1)
        left, right = outcome_cell(-3.0, 0), outcome_cell(3.0, 0)
        self.play(FadeOut(scar), FadeOut(intron), FadeOut(strand), FadeOut(rna_name),
                  FadeOut(gene[1]), run_time=0.55)
        self.play(ReplacementTransform(panel, mother[0]), ReplacementTransform(gene[0], mother[1]),
                  Transform(circle, excised_product(2.65, 1.14, radius=0.40).set_z_index(3)),
                  run_time=1.03)
        self.at("the circle goes")
        self.play(ReplacementTransform(mother[0], right[0]), TransformFromCopy(mother[0], left[0]),
                  ReplacementTransform(mother[1], right[1]), TransformFromCopy(mother[1], left[1]),
                  Transform(circle, excised_product(3.9, 0.92, radius=0.33).set_z_index(3)),
                  run_time=2.0)
        self.at("as cells divide")
        ll, lu, rl, ru = (outcome_cell(x, y, w=4.65, h=2.62)
                          for x in (-2.63, 2.63) for y in (-1.51, 1.51))
        self.play(ReplacementTransform(left[0], ll[0]), TransformFromCopy(left[0], lu[0]),
                  ReplacementTransform(left[1], ll[1]), TransformFromCopy(left[1], lu[1]),
                  ReplacementTransform(right[0], ru[0]), TransformFromCopy(right[0], rl[0]),
                  ReplacementTransform(right[1], ru[1]), TransformFromCopy(right[1], rl[1]),
                  Transform(circle, excised_product(3.50, 2.14, radius=0.28).set_z_index(3)),
                  run_time=1.42)
        self.play(circle.animate.shift(xy(0.12, 0.04)), run_time=1.74)
        self.play(FadeOut(circle, scale=0.65),
                  run_time=max(1.0, self.narration_s + 3.0 - self.elapsed()))
        self.finish()


QUESTION = "What happens between them?"


def predict_diagram(facing=True):
    return VGroup(frame(), chromosome(direction=-1 if facing else 1))


def predict_question():
    return question_card(QUESTION, y=3.12, color=YELLOW, size=43).move_to(xy(0, 3.12))


class S10Predict(SpokenScene):
    def construct(self):
        panel, dna = predict_diagram(facing=False)
        panel.stretch(0.79, 1)
        self.add(panel, dna)
        self.at("The direction")
        halo = SurroundingRectangle(dna[2], color=YELLOW, buff=0.17, corner_radius=0.13)
        right_halo = SurroundingRectangle(dna[3], color=YELLOW, buff=0.17, corner_radius=0.13)
        self.play(Create(halo), panel.animate.set_fill("#3C5061"), run_time=2.55)
        self.play(Transform(halo, right_halo), panel.animate.stretch(1 / 0.79, 1),
                  run_time=2.75)
        self.play(FadeOut(halo), run_time=0.68)
        self.at("What happens")
        self.play(dna[3].animate.rotate(PI, axis=UP), FadeIn(predict_question()), run_time=1.54)
        self.play(panel.animate.set_fill(FIELD),
                  run_time=max(0.3, self.narration_s + 0.4 - self.elapsed()), rate_func=linear)
        self.finish()


class S11Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_diagram(), predict_question())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


def flip(scene, tile, duration):
    # The axes of the diagram and both sites stay fixed while the target rolls end for end.
    # Keep a narrow face visible at mid-turn so the schematic chromosome stays continuous.
    original = tile.copy()
    span = tile.width / 2
    x, y, _ = tile.get_center()
    scaffold = rails(x - span, x + span, y, BLUE, gap=0.12, width=3)
    scene.add(scaffold)
    def turn(mob, alpha):
        angle = PI * alpha
        mob.become(original.copy().rotate(angle, axis=UP).stretch(
            0.74 + 0.26 * abs(np.cos(angle)), 1))
    scene.play(UpdateFromAlphaFunc(tile, turn), run_time=duration, rate_func=smooth)
    scene.remove(scaffold)


class S12Invert(SpokenScene):
    def construct(self):
        panel, dna = predict_diagram()
        prompt = predict_question()
        self.add(panel, dna, prompt)
        self.at("Head to head")
        self.play(FadeOut(prompt), panel.animate.set_fill("#40586B"), run_time=0.48, rate_func=linear)
        self.play(Indicate(dna[2], color=YELLOW, scale_factor=1.14),
                  Indicate(dna[3], color=YELLOW, scale_factor=1.14),
                  panel.animate.set_fill(FIELD), run_time=1.72)
        self.at("flips the segment")
        flip(self, dna[1], 1.64)
        title = heading("Inversion", BLUE)
        self.play(FadeIn(title), run_time=0.55)
        self.at("Both sites survive")
        self.play(Indicate(dna[2], color=YELLOW), Indicate(dna[3], color=YELLOW), run_time=1.10)
        self.at("keep flipping")
        flip(self, dna[1], 1.88)
        self.at("Some cells")
        wells = VGroup(ellipse(5.74, 4.65, -3.04, -0.07), ellipse(5.74, 4.65, 3.04, -0.07))
        copies = VGroup(*(chromosome(direction=-1, flipped=flipped, y=-0.07, width=4.85).shift(
            RIGHT * x) for x, flipped in [(-3.04, False), (3.04, True)]))
        self.play(FadeOut(title), ReplacementTransform(panel, wells[0]),
                  ReplacementTransform(dna, copies[0]), run_time=1.15)
        self.play(FadeIn(wells[1], shift=RIGHT * 0.33),
                  FadeIn(copies[1], shift=RIGHT * 0.33), run_time=0.95)
        self.at("Flip switches")
        switch = chromosome(direction=-1, altered=True)
        switch_name = heading("Flip switch")
        self.play(FadeOut(wells[1], shift=RIGHT * 0.50), FadeOut(copies[1], shift=RIGHT * 0.50),
                  ReplacementTransform(wells[0], frame()), ReplacementTransform(copies[0], switch),
                  FadeIn(switch_name), run_time=1.25)
        self.at("lock the segment")
        flip(self, switch[1], 1.56)
        locked = caption("Locked", 37, YELLOW, y=-2.05).move_to(xy(0, -2.05))
        self.play(FadeIn(locked, shift=UP * 0.12), run_time=0.6)
        self.finish()


def pedigree_mouse(x, y, scale):
    return mouse().scale(scale).move_to(xy(x, y))


def conditional_cells():
    return VGroup(outcome_cell(-3.06, -0.14, w=5.56, h=4.62, intact=True, active=True),
                  outcome_cell(3.06, -0.14, w=5.56, h=4.62, intact=True))


def conditional_delete(scene, cell, x, y, duration):
    before = cell[1]
    scar = joined(y=y, width=before.width).shift(RIGHT * x)
    circle = circle_product(x - 0.94, y + 0.99, 0.57)
    segment = before[1].copy()
    scene.add(segment)
    scene.play(ReplacementTransform(before, scar), ReplacementTransform(segment, circle),
               run_time=duration)
    return scar, circle


class S13WhereWhen(SpokenScene):
    def construct(self):
        parent = pedigree_mouse(-0.30, -0.23, 1.15)
        allele = chromosome(width=6.30, y=-0.08).shift(LEFT * 0.53)
        left_name = label("Floxed parent", -0.30, 2.70)
        other = pedigree_mouse(3.0, 0.85, 0.58)
        cre_mark = cre(3.0, 0.85)
        right_name = label("Cre parent", 3.0, 2.70, GREEN)
        self.add(parent)
        self.at("A floxed mouse")
        self.play(FadeIn(allele), FadeIn(left_name), parent.animate.shift(LEFT * 0.08), run_time=1.08)
        self.play(Indicate(allele[2], color=YELLOW, scale_factor=1.16),
                  Indicate(allele[3], color=YELLOW, scale_factor=1.16), run_time=1.75)
        self.at("Cross it with")
        self.play(Transform(parent, pedigree_mouse(-3.0, 0.85, 0.58)),
                  Transform(allele, chromosome(width=3.25, y=0.77).shift(LEFT * 3.10)),
                  left_name.animate.move_to(xy(-3.0, 2.70)), run_time=0.60)
        self.play(FadeIn(other), FadeIn(cre_mark), FadeIn(right_name), run_time=0.55)
        pup = pedigree_mouse(0, -1.4, 0.50)
        inherited = chromosome(width=2.92, y=-1.46)
        inherited_cre = cre(0.05, -0.75).scale(0.62)
        self.play(FadeIn(pup), TransformFromCopy(allele, inherited),
                  TransformFromCopy(cre_mark, inherited_cre), run_time=2.02)
        cells = conditional_cells()
        self.play(swap(VGroup(parent, allele, other, cre_mark, left_name, right_name,
                              pup, inherited, inherited_cre), cells, 1.0))
        self.at("The segment is deleted")
        active = boxed_label("Cre", GREEN, size=30, pad=0.16).move_to(xy(-2.04, 1.24))
        self.play(FadeIn(active), run_time=0.37)
        scar, circle = conditional_delete(self, cells[0], -3.06, -0.26, 1.02)
        self.at("conditional knockout")
        title = heading("Conditional knockout")
        self.play(FadeIn(title), circle.animate.shift(xy(-0.12, 0.25)), run_time=1.24)
        self.at("For timing")
        ready = chromosome(width=5.56 * 0.77, y=-0.26).shift(LEFT * 3.06)
        inactive = boxed_label("CreER", PURPLE, size=30, pad=0.16).move_to(xy(-2.04, 1.24))
        self.play(FadeOut(title), FadeOut(circle), ReplacementTransform(scar, ready),
                  swap(active, inactive, 0.56), run_time=0.56)
        self.at("tamoxifen switches", lead=0.55)
        trigger = boxed_label("Tamoxifen", TEAL, size=30, pad=0.18).move_to(xy(-3.06, -1.43))
        on = boxed_label("CreER", GREEN, size=30, pad=0.16).move_to(xy(-2.04, 1.24))
        self.play(FadeIn(trigger, shift=UP * 0.16), run_time=0.32)
        self.play(swap(inactive, on, 0.33))
        conditional_delete(self, VGroup(cells[0][0], ready), -3.06, -0.26, 0.57)
        self.finish()


def reporter_cell():
    cell = ellipse(11.4, 5.55, y=-0.05, stroke=GREEN)
    chrom = chromosome(width=9.45, y=-0.66)
    lamp = VGroup(*(ellipse(w, h, 0, 1.18, GREEN, GREEN, fill, width)
                    for w, h, fill, width in [(1.65, 1.18, 0.08, 0),
                                              (1.18, 0.82, 0.21, 1.5),
                                              (0.71, 0.48, 0.86, 2.7)]))
    return cell, chrom, lamp


class S14Controls(SpokenScene):
    def construct(self):
        cell, chrom, lamp = reporter_cell()
        headline = heading("Reporter", GREEN)
        self.add(cell, chrom)
        self.at("A reporter lights up")
        self.play(LaggedStart(*(FadeIn(part, scale=0.65) for part in reversed(lamp)),
                              lag_ratio=0.26), FadeIn(headline), run_time=1.34)
        self.at("The target gene")
        dna_focus = SurroundingRectangle(chrom[1], color=BLUE, buff=0.16, corner_radius=0.16)
        self.play(lamp.animate.set_opacity(0.22), Create(dna_focus), run_time=1.38)
        self.at("check its DNA")
        check = heading("Check the target DNA")
        self.play(swap(headline, check, 0.77), run_time=0.77)
        beam = line(-2.05, -1.44, 2.05, -1.44, TEAL, 5)
        self.play(Create(beam), run_time=1.42)
        self.at("If recombination happens")
        parent = pedigree_mouse(-3.15, 0.32, 0.68).set_z_index(-2)
        pup = pedigree_mouse(3.32, -0.12, 0.50).set_z_index(-2)
        self.play(swap(VGroup(check, beam, lamp, dna_focus, chrom, cell), VGroup(parent, pup), 1.35))
        germ = ellipse(2.40, 1.34, -2.79, 0.54, RIM, BG)
        allele = joined(y=0.54, width=1.85).shift(LEFT * 2.79)
        origin = label("Egg or sperm", -2.92, 2.36, size=30)
        self.at("an egg")
        self.play(FadeIn(germ, scale=0.7), FadeIn(allele), FadeIn(origin), run_time=0.88)
        self.at("a pup without")
        child = label("Without Cre", 3.33, 2.36, size=32)
        received = joined(y=-0.10, width=2.53).shift(RIGHT * 3.33)
        self.play(FadeIn(child),
                  TransformFromCopy(allele, received, path_arc=-PI / 7), run_time=1.96)
        self.at("Genotype every")
        self.play(Create(bracket(2.12, 4.54, -0.75, YELLOW, 1)), run_time=0.73)
        self.play(FadeIn(caption("Genotype every animal", 35, TEXT)), run_time=1.05)
        self.finish()


def study_mouse():
    whole = pedigree_mouse(0, -0.03, 1.21)
    spine = path([(-1.46, 0.93), (-0.19, 1.22), (1.19, 1.18),
                  (2.17, 0.88), (2.82, 0.32)], TEXT, 8)
    brain = ellipse(1.54, 0.83, -2.90, 0.68, RIM, TISSUE).rotate(0.20)
    nerve = path([(1.63, -1.08), (1.47, 0.06), (0.86, 0.98), (-0.93, 1.18),
                  (-2.92, 0.73)], GREEN, 5)
    return whole, spine, brain, nerve


def spinal_cells():
    return VGroup(*(ellipse(1.13, 0.92, x, y, RIM, TISSUE, 1, 2.7)
                    for x, y in [(-2.10, 0.55), (-0.65, 0.87), (0.79, 0.81), (2.10, 0.44)]))


class S15Unlocked(SpokenScene):
    def construct(self):
        panel = frame()
        strip = chromosome(y=-0.45)
        stop = label("Stop", 0, -0.45, TEXT, 35)
        tool = boxed_label("Tool", TEXT, 31, pad=0.22).move_to(xy(4.13, 0.48))
        self.add(panel, strip, stop, tool)
        self.at("can remove a stop")
        loop = circle_product(0.0, 0.96, 1.02)
        join = joined(y=-0.45)
        self.play(FadeOut(stop), run_time=0.31)
        self.play(ReplacementTransform(strip, join), TransformFromCopy(strip[1], loop),
                  run_time=1.70)
        self.at("switching a tool on")
        lit = boxed_label("Tool", GREEN, 31, pad=0.22, fill_opacity=0.32).move_to(tool)
        self.play(swap(tool, lit, 0.78), loop.animate.shift(LEFT * 1.33 + UP * 0.25), run_time=1.65)
        self.at("2015")
        old = VGroup(panel, join, loop, lit)
        mouse_body, spine, brain, nerve = study_mouse()
        study = heading("Bourane et al. · 2015")
        self.play(FadeOut(old), run_time=0.53)
        self.play(FadeIn(mouse_body), Create(spine), FadeIn(study), run_time=0.80)
        close = ellipse(11.8, 5.48, y=0.03)
        cluster = spinal_cells()
        self.at("team used")
        self.play(swap(VGroup(mouse_body, spine), VGroup(close, cluster), 0.96))
        a = boxed_label("Cre", GREEN, size=29, pad=0.16).move_to(xy(-2.33, -1.31))
        b = boxed_label("Flp", PURPLE, size=29, pad=0.16).move_to(xy(2.33, -1.31))
        self.play(FadeIn(a), FadeIn(b), run_time=0.68)
        a_path = Arrow(xy(-1.44, -1.27), xy(-0.26, 0.14), buff=0, color=GREEN, tip_length=0.19)
        b_path = Arrow(xy(1.44, -1.27), xy(0.42, 0.15), buff=0, color=PURPLE, tip_length=0.19)
        self.at("to remove one lineage")
        self.play(GrowArrow(a_path), GrowArrow(b_path), cluster[1:3].animate.set_fill(GREEN, 0.62),
                  run_time=0.75)
        group_tool = label("Tool on", 0, 1.74, GREEN, 30)
        self.play(FadeIn(group_tool), run_time=0.38)
        self.play(FadeOut(cluster[1]), FadeOut(cluster[2]), FadeOut(a), FadeOut(b),
                  FadeOut(a_path), FadeOut(b_path), FadeOut(group_tool), run_time=0.90)
        self.at("raised touch")
        back, spine, brain, nerve = study_mouse()
        touch = Circle(radius=0.23, color=ORANGE, stroke_width=3).move_to(xy(1.81, 0.73))
        scratches = VGroup(*(path([(1.06 + i * 0.24, -0.76), (1.31 + i * 0.24, -0.46),
                                   (1.39 + i * 0.24, -0.15)], ORANGE, 3.7) for i in range(3)))
        self.play(swap(VGroup(close, cluster[0], cluster[3]), back, 0.76))
        paw = path([(2.40, -1.28), (2.05, -1.04), (1.75, -0.76), (1.51, -0.68)], RIM, 6)
        result = caption("More scratching", 32, ORANGE)
        self.play(Create(touch), FadeIn(paw), run_time=0.54)
        self.play(Rotating(paw, angle=0.38, about_point=xy(2.40, -1.28),
                           rate_func=lambda t: (1 - np.cos(6 * PI * t)) / 2),
                  LaggedStart(*(Create(s) for s in scratches), lag_ratio=0.29),
                  FadeIn(result), FadeOut(touch), run_time=1.46)
        self.at("2023")
        study2 = heading("Elias et al. · 2023")
        self.play(FadeOut(scratches), FadeOut(paw), FadeOut(result), swap(study, study2, 1.08),
                  back.animate.shift(UP * 0.12), run_time=1.34)
        self.play(FadeIn(brain), run_time=0.73)
        self.at("stimulating a Kree")
        sensory = VGroup(*(Dot(xy(1.56 + i * 0.22, -1.12 + i * 0.12),
                               radius=0.13, color=GREEN) for i in range(3)))
        activation = boxed_label("Cre", GREEN, size=29, pad=0.17).move_to(xy(2.62, -2.57))
        tool_on = boxed_label("Tool on", GREEN, size=29, pad=0.17,
                              fill_opacity=0.36).move_to(activation)
        self.play(FadeIn(activation), FadeIn(sensory), run_time=0.64)
        self.play(LaggedStart(*(Indicate(d, scale_factor=1.6, color=GREEN) for d in sensory)),
                  swap(activation, tool_on, 0.74), Create(nerve), run_time=1.42)
        self.at("evoked dopamine")
        signal = Dot(nerve.get_start(), radius=0.14, color=TEXT)
        self.play(MoveAlongPath(signal, nerve), run_time=1.21, rate_func=linear)
        indicator = ellipse(1.66, 0.97, -2.89, 0.70, TEAL, TEAL, 0.42, 4).rotate(0.20)
        dopamine = boxed_label("Dopamine", TEAL, 31, pad=0.16).move_to(xy(-4.30, -1.24))
        self.play(FadeIn(indicator), FadeIn(dopamine), FadeOut(signal), run_time=0.55)
        self.finish()


class S16End(EndCard):
    LINE = "Cre excises DNA between same-way sites and flips it between facing sites."
