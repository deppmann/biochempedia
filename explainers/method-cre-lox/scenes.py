"""Cre-lox explainer. All chromosome and gene-status views are schematic."""

from base64 import b64decode
from io import BytesIO

from PIL import Image

from bp_parts import *
from bp_style import EndCard

# Reference color map: white DNA, blue target gene, yellow loxP, green Cre.
FIELD = "#384D61"
RIM = "#819CAD"
TISSUE = "#425767"
NERVE = "#E9A36D"
FOCUS = "#67839A"
SKIN = "#56616F"
CHART = "#263748"
config.background_color = BG
CELL_X = 3.2
QUESTION = "Will Cell B’s daughter cells have the blue gene?"


def xy(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=32, weight=NORMAL):
    return T(text, size, color, weight=weight).move_to(xy(x, y))


def line(x0, y0, x1, y1, color=TEXT, width=3):
    return Line(xy(x0, y0), xy(x1, y1), color=color, stroke_width=width)


def box(w, h, x, y, stroke=RIM, fill=FIELD, opacity=1, ink=2):
    return RoundedRectangle(width=w, height=h, corner_radius=min(0.18, h * 0.22),
                            stroke_color=stroke, stroke_width=ink,
                            fill_color=fill, fill_opacity=opacity).move_to(xy(x, y))


def ellipse(w, h, x, y, stroke=RIM, fill=FIELD, opacity=1, ink=2):
    return Ellipse(width=w, height=h, stroke_color=stroke, stroke_width=ink,
                   fill_color=fill, fill_opacity=opacity).move_to(xy(x, y))


def gene(x, y, w=0.75, h=0.34):
    return box(w, h, x, y, BLUE, BLUE, 1, 0)


def rails(x0, x1, y, gap, width):
    return VGroup(*(line(x0, y + dy, x1, y + dy, width=width) for dy in (-gap, gap)))


def chromosome(x=0, y=-0.25, width=11.45, scale=1):
    dna = rails(x - width / 2, x + width / 2, y, 0.14 * scale, 5 * scale)
    target = gene(x, y, 0.33 * width, 1.02 * scale)
    distance = 0.203 * width
    tags = VGroup(*(box(0.48 * scale, 1.46 * scale, x + dx, y, YELLOW, YELLOW, 1, 0)
                    for dx in (-distance, distance)))
    return dna, target, tags


def dna_inset():
    return ellipse(12.75, 5.48, 0, -0.04)


def floxed_labels():
    gene_name = label("Target gene", 0, -0.25, BG, 34, BOLD)
    tag_names = VGroup(*(label("loxP", x, -1.28, size=28, weight=BOLD) for x in (-2.324, 2.324)))
    bracket = VGroup(line(-2.7, 0.81, 2.7, 0.81, YELLOW),
                     line(-2.7, 0.81, -2.7, 0.55, YELLOW),
                     line(2.7, 0.81, 2.7, 0.55, YELLOW))
    floxed = label("Floxed", 0, 1.36, size=34, weight=BOLD)
    return gene_name, tag_names, bracket, floxed


def cre_shape(x, y, width=1.36):
    # One cartoon enzyme, with an open face toward the chromosome.
    shape = Polygon(xy(-0.68, 0.12), xy(-0.46, 0.46), xy(0.46, 0.46),
                    xy(0.68, 0.12), xy(0.54, -0.39), xy(0.24, -0.39),
                    xy(0.17, -0.12), xy(-0.17, -0.12), xy(-0.24, -0.39), xy(-0.54, -0.39),
                    stroke_color=GREEN, stroke_width=2, fill_color=GREEN, fill_opacity=0.9)
    return shape.set_width(width).move_to(xy(x, y))


def split_cells():
    heads = VGroup(label("Cell A", -CELL_X, 2.76, size=34),
                   label("Cell B", CELL_X, 2.76, size=34))
    membranes = VGroup(*(ellipse(5.94, 4.7, x, -0.07) for x in (-CELL_X, CELL_X)))
    left = chromosome(-CELL_X, -0.32, 4.7, 0.64)
    right = chromosome(CELL_X, -0.32, 4.7, 0.64)
    return heads, membranes, left, right


def predict_prompt():
    prompt = label(QUESTION, 0, -3.12, size=37, weight=BOLD)
    backing = box(12.85, 0.92, 0, -3.12, RIM, CHART, 1, 2)
    return VGroup(backing, prompt)


class S01Hook(SpokenScene, TitleCard):
    LESSON = "Cre-lox and binary expression systems"
    TITLE = "Cre-lox: Deleting a Gene in Chosen Cells"

    def construct(self):
        mouse = ImageMobject(np.array(Image.open(BytesIO(b64decode(MOUSE_WEBP))).convert("RGBA")))
        mouse.set_width(11.75).move_to(xy(-0.2, -1.03))
        regions, markers, links = mouse_regions()
        question = label("Which cell type needs a gene?", 0, 3.18, size=42, weight=BOLD)
        title = fit_text(self.TITLE, max_w=12.1, size=40, min_size=34, font=TITLE_FONT).move_to(xy(0, 3.18))
        self.add(mouse, question, links, regions)
        self.at("which cell type")
        self.play(LaggedStart(*(FadeIn(m) for m in markers), lag_ratio=0.16), run_time=0.85)
        self.at("a whole body deletion")
        self.play(*(FadeOut(m) for m in markers),
                  regions.animate.set_stroke(RIM, opacity=0.55), run_time=0.58)
        self.at("which cells needed")
        self.play(*(Indicate(r, color=RIM, scale_factor=1.06) for r in regions), run_time=1.65)
        self.at("with cre")
        self.play(swap(question, title, run_time=0.66))
        self.at("you can remove")
        self.play(regions.animate.set_stroke(RIM, opacity=1),
                  *(FadeIn(m) for m in markers), run_time=0.46)
        self.at("in selected cells")
        self.play(regions[2].animate.set_stroke(TEXT, width=5).set_fill(FOCUS),
                  links[2].animate.set_stroke(TEXT, width=4), FadeOut(markers[2]), run_time=0.57)
        self.finish()


class S01bTitle(TitleCard):
    LESSON = "Cre-lox and binary expression systems"
    TITLE = "Cre-lox: Deleting a Gene in Chosen Cells"


def mouse_regions():
    # Callouts sit above the illustration. Leader endpoints are measured on the torso.
    landmarks = ((-1.80, -0.37), (-0.67, 0.15), (0.47, 0.45), (1.64, 0.12))
    xs = (-2.10, -0.35, 1.40, 3.15)
    regions = VGroup(*(box(1.14, 0.58, x, 1.94) for x in xs))
    markers = VGroup(*(gene(x, 1.94, 0.65, 0.27) for x in xs)).set_z_index(1)
    links = VGroup(*(line(x, 1.65, tx, ty, RIM, 2.6) for x, (tx, ty) in zip(xs, landmarks)))
    return regions, markers, links


class S02Floxed(SpokenScene):
    def construct(self):
        inset = dna_inset()
        dna, target, tags = chromosome()
        name, loxp, bracket, floxed = floxed_labels()
        self.add(inset, dna)
        self.at("this white strip")
        self.play(GrowFromCenter(target), inset.animate.set_fill("#45617A"), run_time=1.12)
        self.at("carries the target")
        self.play(FadeIn(name), run_time=0.45)
        self.at("place one")
        self.play(FadeIn(tags, shift=UP * 0.48), inset.animate.set_fill(FIELD), run_time=1.3)
        self.at("are called loxp")
        self.play(FadeIn(loxp), inset.animate.set_fill("#4C5E71"), run_time=1.08)
        self.at("stays intact between")
        self.play(Create(bracket), inset.animate.set_fill("#516A80"), run_time=1.93)
        self.at("is called floxed")
        self.play(FadeIn(floxed), inset.animate.set_fill(FIELD), run_time=0.45)
        self.finish()


class S03Cre(SpokenScene):
    def construct(self):
        dna, target, tags = chromosome()
        name, loxp, bracket, floxed = floxed_labels()
        enzyme = cre_shape(-3.8, 1.33, 2.15)
        inset = dna_inset()
        self.add(inset, dna, target, tags, name, loxp, bracket, floxed)
        self.at("only chosen cells")
        self.play(FadeIn(enzyme, shift=LEFT * 0.7), inset.animate.set_fill("#446453"), run_time=1.9)
        self.at("it deletes the")
        self.play(FadeOut(name), FadeOut(loxp), FadeOut(bracket), FadeOut(floxed), run_time=0.55)
        self.play(enzyme.animate.move_to(xy(0, 0.94)), run_time=0.94)
        self.play(FadeOut(target, shift=UP * 0.7), FadeOut(tags), run_time=0.94)
        self.play(inset.animate.set_fill("#455F73"), run_time=0.82)
        self.at("is called cre")
        self.play(enzyme.animate.move_to(xy(-0.75, 1.66)), run_time=0.7)
        cre_name = label("Cre", 0.86, 1.66, size=36, weight=BOLD)
        self.play(FadeIn(cre_name), run_time=0.36)
        self.at("no longer carries")
        self.play(Indicate(dna, color=TEXT, scale_factor=1.015), inset.animate.set_fill(FIELD), run_time=1.78)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        heads, membranes, left, right = split_cells()
        self.add(membranes, *left, *right)
        self.play(membranes.animate.set_stroke(TEXT, opacity=0.8), run_time=1.5)
        self.at("cell a and cell b")
        self.play(FadeIn(heads), membranes.animate.set_fill(FOCUS), run_time=1.35)
        enzyme = cre_shape(CELL_X, 0.85)
        self.at("suppose")
        self.play(FadeIn(enzyme, shift=DOWN * 0.18),
                  membranes.animate.set_fill(FIELD).set_stroke(RIM), run_time=0.82)
        self.at("removes the blue gene")
        self.play(enzyme.animate.move_to(xy(CELL_X, 0.46)),
                  FadeOut(right[1]), FadeOut(right[2]), run_time=1.05)
        self.at("then switches off")
        self.play(FadeOut(enzyme), run_time=0.65)
        self.at("will cell b's")
        self.play(FadeIn(predict_prompt()), run_time=0.28)
        self.finish()


class S05Think(Scene):
    def construct(self):
        heads, membranes, left, right = split_cells()
        self.add(heads, membranes, *left, right[0], predict_prompt())
        self.wait(4.5)


class S06Reveal(SpokenScene):
    def construct(self):
        heads, membranes, left, right = split_cells()
        self.add(heads, membranes, *left, right[0])
        self.at("keep the deletion")
        self.play(Indicate(right[0], color=TEXT, scale_factor=1.045), run_time=1.32)
        self.at("cell a never had")
        self.play(membranes[0].animate.set_fill(FOCUS), run_time=0.95)
        self.at("its blue gene stays")
        self.play(Indicate(left[1], color=BLUE, scale_factor=1.2),
                  membranes[0].animate.set_fill(FIELD), run_time=1.55)
        self.at("removed the blue gene")
        self.play(Indicate(right[0], color=TEXT, scale_factor=1.05),
                  membranes[1].animate.set_fill(FOCUS), run_time=1.8)
        self.finish()


class S07Descendants(SpokenScene):
    def construct(self):
        heads, membranes, left, right = split_cells()
        membranes[1].set_fill(FOCUS)
        self.add(heads, *membranes, *left, right[0])
        self.at("it stays gone")
        self.play(Indicate(right[0], color=TEXT, scale_factor=1.04),
                  membranes[1].animate.set_fill("#53758F"), run_time=1.48)
        self.at("when cell b divides")
        xs = (1.76, 4.64)
        daughters = VGroup(*(ellipse(2.62, 2.62, x, -0.07, fill=FIELD) for x in xs))
        daughter_dna = VGroup(*(rails(x - 0.95, x + 0.95, -0.22, 0.065, 2.7) for x in xs))
        self.play(membranes[1].animate.scale(0.82).set_fill(FIELD),
                  right[0].animate.scale(0.55), FadeOut(heads[1]), run_time=0.58)
        self.play(FadeOut(membranes[1]), FadeOut(right[0]), run_time=0.3)
        self.play(FadeIn(VGroup(daughters[0], daughter_dna[0]), shift=LEFT * 0.09),
                  FadeIn(VGroup(daughters[1], daughter_dna[1]), shift=RIGHT * 0.09),
                  run_time=0.55)
        self.at("its daughter cells")
        self.play(FadeIn(label("Cell B’s daughter cells", CELL_X, 2.76, size=31)), run_time=0.43)
        # Hold both daughter chromosomes through the reminder that the deletion persists.
        self.finish()


def tissue_cells():
    flank_positions = [(-5.36, 0.85), (-3.59, 1.9), (-1.82, 0.85),
                       (-5.36, -0.93), (-3.59, -1.96), (-1.82, -0.93)]
    surrounding = VGroup(*(ellipse(1.63, 1.35, x, y, fill=TISSUE) for x, y in flank_positions))
    intact = VGroup(*(gene(x, y) for x, y in flank_positions)).set_z_index(1)
    chosen = VGroup(*(ellipse(0.88, 0.77, x, y, TEXT, CHART)
                      for x, y in [(-4.09, -0.32), (-3.09, -0.32), (-3.59, 0.51)])).set_z_index(2)
    return surrounding, intact, chosen


def collection_tube():
    rim = box(2.95, 0.31, 3.32, 1.46, RIM, CHART, 1, 2.6).set_z_index(3)
    body = Polygon(xy(2.04, 1.30), xy(4.6, 1.30), xy(4.6, -0.72), xy(3.93, -1.7),
                   xy(2.71, -1.7), xy(2.04, -0.72), stroke_color=RIM,
                   stroke_width=2.6, fill_color=FIELD, fill_opacity=0.88)
    return VGroup(body, rim)


class S08Separate(SpokenScene):
    def construct(self):
        surrounding, intact, chosen = tissue_cells()
        tube = collection_tube()
        tissue = VGroup(surrounding, intact, chosen)
        tissue.save_state()
        tissue.scale(1.24).set_x(0)
        self.add(tissue)
        self.at("next check whether")
        self.play(tissue.animate.scale(1.10), run_time=2.06)
        self.at("surrounding tissue cells")
        self.play(LaggedStart(*(Indicate(surrounding[i], color=FOCUS, scale_factor=1.08) for i in range(len(intact))),
                              lag_ratio=0.21), run_time=2.95)
        self.at("separate the chosen")
        source_label = label("Chosen cells", -0.07, -0.06, size=32)
        source_link = line(-2.75, -0.06, source_label.get_left()[0] - 0.11, -0.06, RIM)
        tube_label = label("Separated chosen cells", 3.32, -2.36, size=32)
        self.play(Restore(tissue), FadeIn(tube), run_time=0.50)
        self.play(FadeIn(source_label), Create(source_link),
                  surrounding.animate.set_opacity(0.42), intact.animate.set_opacity(0.48),
                  run_time=0.47)
        outside_mouth = xy(3.32, 2.64)
        route = CubicBezier(chosen.get_center(), xy(-3.70, 3.30), xy(-0.60, 2.95), outside_mouth)
        self.play(MoveAlongPath(chosen, route), FadeOut(source_label), FadeOut(source_link), run_time=1.09)
        self.play(chosen.animate.scale(0.80).move_to(xy(3.32, -0.05)),
                  FadeIn(tube_label), run_time=0.82)
        self.finish()


def gel_band(x, y):
    # Layers suggest a soft, fluorescent band without assigning sizes or concentrations.
    return VGroup(
        box(2.16, 0.51, x, y, BLUE, BLUE, 0.10, 0),
        box(2.03, 0.34, x, y, BLUE, BLUE, 0.24, 0),
        box(1.88, 0.19, x, y, BLUE, BLUE, 0.92, 0),
        box(1.51, 0.065, x - 0.12, y + 0.015, TEXT, TEXT, 0.66, 0),
    )


class S09Readout(SpokenScene):
    def construct(self):
        title = label("Target gene check (schematic)", 0, 3.35, size=37, weight=BOLD)
        xs = (-2.62, 0.65, 3.92)
        band_y = -0.40
        gel = box(10.15, 3.48, 0.65, -0.22, RIM, "#1D2B3A", 1, 2.5)
        wells = VGroup(*(box(1.34, 0.23, x, 1.10, RIM, BG, 1, 1.5) for x in xs))
        row = label("Intact\ntarget gene", -5.70, band_y, size=28)
        tick = line(-4.37, band_y, -4.02, band_y, RIM)
        control = label("Floxed-only control\n(no Cre)", xs[0], -2.67, size=29)
        chosen = label("Chosen cells", xs[1], -2.67, size=29)
        failed = label("Failed run", xs[2], -2.67, size=29)
        bands = VGroup(*(gel_band(x, band_y) for x in (xs[0], xs[2])))
        self.add(gel, wells)
        self.at("this schematic target gene")
        self.play(FadeIn(title), run_time=0.8)
        self.at("how much intact target gene")
        self.play(FadeIn(row), Create(tick), gel.animate.set_fill("#35495D"), run_time=1.65)

        self.at("the floxed only control")
        self.play(FadeIn(control), wells[0].animate.set_stroke(TEXT, width=3.4), run_time=0.9)
        x = xs[0]
        sample_y = 2.25
        sample = VGroup(ellipse(2.8, 1.06, x, sample_y),
                        *chromosome(x, sample_y, 2.26, 0.40))
        leader = line(x, 1.71, x, 1.25, TEXT, 2.6)
        self.at("comparison cells with")
        self.play(FadeIn(sample), Create(leader), run_time=0.68)
        self.at("this shows how much")
        self.play(FadeOut(sample), FadeOut(leader), run_time=0.53)
        self.play(FadeIn(bands[0]), wells[0].animate.set_stroke(RIM, width=1.5), run_time=1.4)

        self.at("the other two samples")
        self.play(LaggedStart(*(well.animate.set_stroke(TEXT, width=3.4) for well in wells[1:]),
                              lag_ratio=0.65), run_time=1.9)
        pair_x = (xs[1] + xs[2]) / 2
        pair_key = VGroup(box(4.68, 0.67, pair_x, 2.38, RIM, CHART),
                          label("With Cre", pair_x, 2.38, size=32))
        pair_links = VGroup(*(line(x, 2.045, x, 1.25, RIM, 2.6) for x in xs[1:]))
        self.at("setups with kree")
        self.play(FadeIn(pair_key), Create(pair_links), run_time=0.62)
        guide = DashedLine(xy(xs[0] + 1.22, band_y), xy(xs[2] + 1.22, band_y),
                           dash_length=0.12, stroke_color=RIM, stroke_width=2.5)
        self.at("compare each with the control")
        self.play(Create(guide), wells[0].animate.set_stroke(TEXT, width=3.4),
                  *(well.animate.set_stroke(RIM, width=1.5) for well in wells[1:]), run_time=1.38)
        self.at("with complete deletion")
        self.play(FadeIn(chosen), FadeOut(pair_key), FadeOut(pair_links),
                  wells[1].animate.set_stroke(TEXT, width=3.4),
                  wells[0].animate.set_stroke(RIM, width=1.5), run_time=1.45)
        self.at("no intact target gene remains")
        absent = label("No intact\ntarget gene", xs[1], -1.22, size=28)
        self.play(FadeIn(absent), run_time=0.85)

        self.at("in this failed run")
        self.play(FadeIn(failed), wells[2].animate.set_stroke(TEXT, width=3.4),
                  wells[1].animate.set_stroke(RIM, width=1.5), run_time=1.18)
        self.at("matches the control")
        self.play(FadeIn(bands[1]), wells[0].animate.set_stroke(TEXT, width=3.4), run_time=1.13)
        self.at("the check shows no drop")
        self.play(FadeIn(label("No drop", xs[2], -1.30, size=29)),
                  gel.animate.set_fill("#233445"), run_time=1.35)
        self.at("confirm removal before")
        self.play(FadeOut(guide), wells[1].animate.set_stroke(TEXT, width=3.4),
                  *(wells[i].animate.set_stroke(RIM, width=1.5) for i in (0, 2)), run_time=1.32)
        self.play(wells[1].animate.set_stroke(RIM, width=1.5), run_time=1.46)
        self.finish()


def skin_view():
    # The band is purely anatomical. Only the two external callouts encode gene status.
    lower = box(7.67, 3.15, -2.52, -1.02, RIM, FIELD, 1, 2)
    layer = box(7.67, 2.8, -2.52, 1.16, RIM, SKIN, 1, 2.5)
    upper_label = label("Outer skin layer", -4.53, 1.93, size=31)
    skin_cell = ellipse(1.95, 1.02, -0.85, 0.46, TEXT, TISSUE, 1, 2.5)
    ending = VMobject(stroke_color=NERVE, stroke_width=13)
    ending.set_points_smoothly([xy(-3.64, -2.0), xy(-2.39, -1.43), xy(-1.64, -0.47), xy(-0.88, -0.04)])
    contact = Dot(xy(-0.88, -0.04), radius=0.15, color=NERVE)
    anatomy = VGroup(lower, layer, upper_label, ending, contact, skin_cell)

    nerve_link = VMobject(stroke_color=RIM, stroke_width=3)
    nerve_link.set_points_as_corners([xy(-1.94, -0.96), xy(-1.94, -1.38), xy(1.72, -1.38),
                                      xy(2.10, -1.02), xy(2.16, -1.02)])
    links = VGroup(line(0.18, 0.59, 2.16, 0.59, RIM), nerve_link)
    frames = VGroup(box(3.75, 0.92, 4.14, 0.59, RIM, CHART, 1, 2),
                    box(3.75, 0.92, 4.14, -1.02, RIM, CHART, 1, 2))
    headers = VGroup(label("Merkel cell", -0.85, 1.29, size=32).set_z_index(3),
                     label("Touch nerve", 4.14, -0.28, NERVE, 32))
    active = VGroup(*(gene(4.14, y, 1.28, 0.4) for y in (0.59, -1.02))).set_z_index(2)
    still_on = label("Gene switched on", 4.14, -1.94, size=31)
    return anatomy, links, frames, headers, active, still_on


def scope_outline():
    return box(7.65, 2.78, -2.52, 1.16, GREEN, GREEN, 0, 4.5)


class S10ExampleSetup(SpokenScene):
    def construct(self):
        anatomy, links, frames, headers, active, still_on = skin_view()
        anatomy.save_state()
        anatomy.set_x(0).scale(1.16)
        name_at_closeup = headers[0].copy().next_to(anatomy[5], UP, buff=0.19)
        self.add(*anatomy[:3], anatomy[5])
        self.at("a touch sensing cell")
        self.play(Indicate(anatomy[5], color=FOCUS, scale_factor=1.09),
                  anatomy[1].animate.set_fill("#657482"), run_time=1.8)
        self.at("contacts a touch nerve")
        self.play(Create(anatomy[3]), FadeIn(anatomy[4]),
                  anatomy[0].animate.set_fill("#4F6275"), run_time=1.82)
        self.at("that is a")
        self.play(FadeIn(name_at_closeup),
                  anatomy[0].animate.set_fill(FIELD), run_time=1.6)
        self.at("the same gene is active")
        self.play(Restore(anatomy), Transform(name_at_closeup, headers[0]), run_time=0.69)
        self.play(Create(links[0]), Create(links[1]), FadeIn(headers[1]),
                  FadeIn(frames), FadeIn(active), run_time=1.0)
        self.at("a channel for sensing touch")
        self.play(*(Indicate(block, color=BLUE, scale_factor=1.16) for block in active), run_time=1.85)
        self.at("colleagues used kree")
        enzyme = cre_shape(-3.03, 0.66, 1.18)
        name = label("Cre", -3.03, 1.38, size=31, weight=BOLD)
        scope = scope_outline()
        self.play(FadeIn(enzyme), FadeIn(name), Create(scope),
                  anatomy[1].animate.set_fill("#586E5D"),
                  anatomy[5].animate.set_fill(opacity=0), run_time=1.15)
        self.at("to remove that gene")
        self.play(FadeOut(active[0], shift=UP * 0.18), FadeOut(enzyme), FadeOut(name),
                  FadeOut(scope), anatomy[1].animate.set_fill(SKIN),
                  anatomy[5].animate.set_fill(TISSUE, opacity=1), run_time=1.1)
        self.at("the touch nerve still")
        self.play(Indicate(active[1], color=BLUE, scale_factor=1.12), FadeIn(still_on), run_time=1.35)
        self.finish()


class S11ExampleResult(SpokenScene):
    def construct(self):
        initial_title = label("Merkel cells", 0, 3.23, size=37, weight=BOLD)
        title = label("Cultured Merkel cells", 0, 3.23, size=37, weight=BOLD)
        dish = ellipse(5.55, 3.92, -3.12, -0.35)
        cells = VGroup(*(ellipse(0.63, 0.48, x, y, TEXT, TISSUE, 1, 2)
                         for y, count in ((0.47, 4), (-0.29, 5), (-1.05, 4))
                         for x in (-3.12 + 0.88 * (i - (count - 1) / 2) for i in range(count)))).set_z_index(1)
        culture = VGroup(dish, cells)
        culture.save_state()
        culture.scale(1.42).move_to(xy(0, -0.19))
        target_x = -3.56
        probe = line(target_x + 0.78, 2.36, target_x, 0.73, RIM, 7)
        force_arrow = Arrow(xy(target_x - 0.28, 1.95), xy(target_x - 0.28, 0.88),
                            buff=0, color=TEXT, stroke_width=5, max_tip_length_to_length_ratio=0.25)
        force = label("Force", target_x - 1.05, 2.04, size=30)
        stimulus = VGroup(probe, force_arrow, force)
        # Woo et al., Nature 509 (2014), Fig. 2 and Extended Data Fig. 5.
        result = box(5.95, 4.58, 3.16, -0.02, RIM, CHART).set_z_index(-1)
        condition = label("After skin deletion", 3.16, 1.57, size=31)
        fraction = label("0 of 13", 3.16, 0.64, size=64, weight=BOLD)
        finding = label("cultured Merkel cells showed\na detectable electrical current\nin response to force", 3.16, -0.89, size=28)
        note = label("Touch nerves: gene still switched on", 3.16, -2.84, size=28)
        self.add(culture, initial_title)
        self.play(dish.animate.set_fill("#506980"), run_time=2.0)
        self.at("cultured them overnight")
        self.play(swap(initial_title, title, run_time=0.46), dish.animate.set_fill(FIELD), run_time=0.62)
        self.at("after the skin deletion")
        self.play(Restore(culture), run_time=0.9)
        self.play(FadeIn(condition), run_time=0.85)
        self.at("zero of 13")
        self.play(FadeIn(fraction, shift=UP * 0.18), run_time=0.85)
        self.at("showed a detectable electrical")
        self.play(FadeIn(result), FadeIn(finding), run_time=1.04)
        self.at("in response to force")
        self.play(FadeIn(stimulus), run_time=0.26)
        self.wait(1.55)
        self.play(FadeOut(stimulus), run_time=0.35)
        self.at("the team recorded only")
        self.play(dish.animate.set_stroke(TEXT, width=4).set_fill(FOCUS), run_time=1.75)
        self.at("the touch nerve still")
        self.play(FadeIn(note), dish.animate.set_fill(FIELD), run_time=1.56)
        self.finish()


class S12Limit(SpokenScene):
    def construct(self):
        anatomy, links, frames, headers, active, still_on = skin_view()
        self.add(anatomy, links, frames, headers, active[1], still_on)
        self.at("can act beyond")
        layer = scope_outline()
        neighbors = VGroup(*(ellipse(1.03, 1.16, x, 0.72, RIM, opacity=0)
                             for x in (-5.42, -4.04, -2.57)))
        self.play(Create(layer), FadeIn(neighbors), anatomy[1].animate.set_fill("#586E5D"),
                  anatomy[5].animate.set_fill(opacity=0), run_time=1.6)
        self.at("the deletion targeted")
        self.play(layer.animate.set_stroke(width=5.5),
                  anatomy[1].animate.set_fill("#607864"), run_time=2.13)
        self.at("including")
        self.play(anatomy[5].animate.set_stroke(TEXT, width=4), run_time=0.8)
        self.at("researchers must check")
        takeaway = boxed_label("Check where Cre cuts", TEXT, size=33, pad=0.19, stroke=0,
                               fill_opacity=0.24).move_to(xy(0, -3.25))
        self.play(FadeIn(takeaway), run_time=1.32)
        self.finish()


class S13End(EndCard):
    LINE = "Here, Cre deletes the floxed gene. Descendants keep the deletion."


# Compressed built-in imagegen illustration, embedded for single-file rendering.
MOUSE_WEBP = (
    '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'
    'Yrmz56yJpQAAAAA='
)
