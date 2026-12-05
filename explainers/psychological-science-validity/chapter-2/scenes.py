"""From One Lab to the Wider World, set in the lesson's recruitment hallway."""

from bp_parts import *
from bp_style import EndCard


# Colour map shared with the companion script:
# white = people and neutral text; blue = old-age words; gold = neutral words;
# teal = measured evidence; red = bias or risk; slate = architecture and paper.
INK = "#111820"
WALL = "#283648"
OUTSIDE = "#344558"
FLOOR = "#192634"
TRIM = "#516378"
PAPER = "#324457"
PORTAL_X = -2.05
RACK_X = 0.65
TIMER_X = 4.75
LEVEL = -2.06
EVERYDAY_WALK_END_X = -4.65
PROMPT = "Same pattern outside?"
COUNT = "100 psychology studies"
WESTERN = "Western industrialized\ncountries"


def p(x, y):
    return np.array([x, y, 0.0])


def slab(width, height, x, y, fill, stroke=None, radius=0.12, opacity=1):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        fill_color=fill, fill_opacity=opacity,
        stroke_color=stroke or fill, stroke_width=2 if stroke else 0,
    ).move_to(p(x, y))


def rule(x0, x1, y, color=TRIM, width=2):
    return Line(p(x0, y), p(x1, y), color=color, stroke_width=width)


def label(words, x=0, y=2.96, size=36, color=TEXT):
    return T(words, size=size, color=color, weight=SEMIBOLD).move_to(p(x, y))


def doorway(closed=False):
    """The same recruitment entrance, threshold and swing panel in every wide shot."""
    lintel = slab(1.64, 0.29, PORTAL_X, 2.23, TRIM)
    post = slab(0.19, 4.20, PORTAL_X - 0.77, 0.05, TRIM, radius=0.06)
    sill = slab(1.64, 0.14, PORTAL_X, LEVEL, TRIM, radius=0.05)
    leaf = slab(1.31 if closed else 0.26, 4.04,
                PORTAL_X + (0.03 if closed else 0.57), 0.06, PAPER,
                radius=0.08)
    return VGroup(lintel, post, sill, leaf)


def hallway(closed=False):
    """Side elevation: public corridor on the left, study runway on the right."""
    outside = slab(4.83, 5.02, -4.24, -0.13, OUTSIDE)
    lab = slab(8.35, 5.02, 2.54, -0.13, WALL)
    floor = slab(13.36, 0.55, 0, -2.48, FLOOR)
    outside_seam = rule(-6.39, -3.05, -1.71, color="#495E73")
    lab_seam = rule(-1.07, 6.43, -1.71, color="#3E5269")
    return VGroup(outside, lab, floor, outside_seam, lab_seam, doorway(closed))


def result(x=TIMER_X, y=0.35, small=False):
    """Unmarked evidence card. Its short rules are slots, with no measured values."""
    face = slab(1.55, 0.99, 0, 0, "#235960", TEAL)
    slots = VGroup(rule(-0.47, 0.47, 0.12, TEAL, 3),
                   rule(-0.47, 0.18, -0.15, TEAL, 3))
    card = VGroup(face, slots)
    if small:
        card.scale(0.72)
    return card.move_to(p(x, y))


def word_card(x, y, color):
    card = slab(1.14, 0.76, x, y, INK, color)
    marks = VGroup(rule(x - 0.32, x + 0.32, y + 0.12, color, 3),
                   rule(x - 0.32, x + 0.11, y - 0.10, color, 3))
    return VGroup(card, marks)


def rack(x=RACK_X, y=0.86):
    mount = slab(3.12, 1.52, x, y, INK, radius=0.16)
    return VGroup(mount, word_card(x - 0.73, y, BLUE),
                  word_card(x + 0.73, y, GOLD),
                  rule(x - 1.35, x + 1.35, y - 0.52, TRIM, 3))


def timer(x=TIMER_X, y=1.30):
    housing = slab(1.62, 0.90, x, y, INK, TEAL)
    face = slab(0.91, 0.40, x, y, "#235960")
    beam = slab(0.14, 3.01, x, -0.15, TEAL, radius=0.05, opacity=0.32)
    strip = slab(0.72, 0.11, x, LEVEL, TEAL, radius=0.05)
    return VGroup(beam, strip, housing, face)


def person(x, feet=LEVEL, height=1.66, facing=1, stride=0, student=False):
    """One schematic silhouette. Stride is only animated during a narrated walk."""
    hip = p(0, 0.63)
    shoulders = p(0.02 * facing, 1.11)
    limbs = VGroup(
        Line(hip, p(-0.10 - stride, 0.02), color=TEXT, stroke_width=13),
        Line(hip, p(0.14 + stride, 0.02), color=TEXT, stroke_width=13),
        Line(shoulders, p(-0.18 - 0.45 * stride, 0.71), color=TEXT, stroke_width=9),
        Line(shoulders, p(0.23 + 0.45 * stride, 0.71), color=TEXT, stroke_width=9),
    )
    body = slab(0.39, 0.69, 0, 0.92, TEXT, radius=0.17)
    head = Dot(p(0.06 * facing, 1.46), radius=0.184, color=TEXT)
    silhouette = VGroup(limbs, body, head)
    if student:
        bag = slab(0.23, 0.42, -0.22 * facing, 0.93, TRIM, radius=0.08)
        silhouette.add(bag)
    silhouette.scale(height / 1.65, about_point=ORIGIN)
    return silhouette.shift(p(x, feet))


def walk(figure, x, feet=LEVEL, height=1.66, seconds=2, facing=1, student=False):
    """Move one participant between actual locations in the diagram."""
    start_x = figure.get_x()
    start_feet = figure.get_bottom()[1]

    def step(mob, fraction):
        stride = 0.12 * np.sin(2 * np.pi * max(1, round(seconds * 1.25)) * fraction)
        mob.become(person(interpolate(start_x, x, fraction),
                          interpolate(start_feet, feet, fraction), height, facing, stride, student))

    return UpdateFromAlphaFunc(figure, step, run_time=seconds, rate_func=linear)


def crowd():
    """A schematic pool, with one place for each identical sampling ticket."""
    positions = [(-5.70, -0.04), (-4.70, -0.04), (-3.71, -0.04),
                 (-5.78, -1.86), (-4.77, -1.86), (-3.76, -1.86)]
    return VGroup(*[person(x, y, 1.42) for x, y in positions])


def condition_world():
    return hallway(), rack(), timer()


def walk_setup():
    """The lab/public comparison held across the predict, pause and answer."""
    hall = hallway()
    device = timer()
    everyday = VGroup(person(-5.66, -0.11, 1.48),
                      person(EVERYDAY_WALK_END_X, LEVEL, 2.33, facing=-1))
    return hall, device, everyday


def predict_question():
    return question_card(PROMPT, y=-3.23, size=39)


def sheet(x, y, width=3.15, height=3.55, color=TEXT, lines=True):
    face = slab(width, height, x, y, PAPER, color, radius=0.14)
    record = VGroup(face)
    if lines:
        for index, ratio in enumerate((0.76, 0.62, 0.76, 0.45)):
            row_y = y + height * (0.07 - 0.14 * index)
            record.add(rule(x - width * 0.38, x - width * 0.38 + width * ratio,
                            row_y, TRIM, 3))
    return record


def procedure(x, y):
    shell = slab(5.26, 1.34, x, y, INK, TRIM)
    line = rule(x - 0.19, x + 0.45, y, TRIM, 3)
    clock = VGroup(Circle(radius=0.29, color=TEAL, stroke_width=3).move_to(p(x + 1.14, y)),
                   Line(p(x + 1.14, y), p(x + 1.26, y + 0.11), color=TEAL, stroke_width=3))
    return VGroup(shell, word_card(x - 1.81, y, BLUE),
                  word_card(x - 0.57, y, GOLD), line, clock)


class S00Hook(SpokenScene):
    def construct(self):
        hall, cards, device = condition_world()
        evidence = result()
        tested_walker = person(1.75)
        passers = person(-5.97, -1.97, 1.62)
        self.add(hall, cards, device, evidence, tested_walker)

        self.at("controls help")
        self.play(walk(tested_walker, 4.02, seconds=2.8))
        self.at("how far")
        self.play(evidence.animate.move_to(p(-1.13, 0.35)), run_time=2.3)
        self.at("everyone we tested")
        self.play(walk(tested_walker, 5.80, seconds=2.7))
        self.at("who outside")
        self.play(FadeIn(passers, run_time=0.38), run_time=0.38)
        self.play(walk(passers, -3.75, feet=-1.97, height=1.62, seconds=2.4))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Psychology as Science: Design, Control and Validity"
    TITLE = "From One Lab to the Wider World"

    def construct(self):
        hall, cards, device = condition_world()
        evidence = result(-1.13)
        walker = person(-3.75, -1.97, 1.62)
        title_x = 2.63
        title = T(self.TITLE.replace(" to ", "\nto "), size=61, font=TITLE_FONT,
                  line_spacing=0.83).move_to(p(title_x, 1.20))
        gold_rule = rule(title_x - 1.42, title_x + 1.42, -0.40, GOLD, 4)
        self.add(hall, cards, device, evidence, walker)
        self.play(FadeOut(cards), FadeOut(device),
                  evidence.animate.move_to(p(-1.04, -1.09)).rotate(0.13), run_time=0.20)
        # The title takes the cleared upper wall while the walker follows the same corridor.
        self.play(FadeIn(title), GrowFromCenter(gold_rule), run_time=0.26)
        self.play(walk(walker, -5.36, -1.97, 1.62, seconds=1.42, facing=-1))
        self.finish()


class S02Sampling(SpokenScene):
    def construct(self):
        hall = hallway()
        pool = crowd()
        population = label("Population", -4.56)
        sample = label("Sample", 2.98)
        self.add(hall, pool)

        self.at("the population")
        self.play(FadeIn(population), run_time=0.62)
        self.at("everyone your claim")
        public_outline = SurroundingRectangle(pool, buff=0.22, color=TEXT,
                                              stroke_width=2, corner_radius=0.12)
        self.play(Create(public_outline), run_time=1.65)
        self.at("the sample")
        group = VGroup(person(-3.74, LEVEL, 1.61), person(-4.78, LEVEL, 1.61))
        self.remove(pool[4], pool[5])
        self.add(*group)
        self.play(FadeOut(public_outline), FadeOut(population), run_time=0.33)
        self.play(LaggedStart(walk(group[0], 2.85, height=1.61),
                              walk(group[1], 1.36, height=1.61), lag_ratio=0.23), run_time=2.5)
        self.play(FadeIn(sample), run_time=0.52)

        self.at("in random sampling")
        # Reset the two preview participants so the inset depicts a fresh draw.
        inset = slab(5.70, 3.56, 2.91, 0.07, INK, TRIM)
        tickets = VGroup(*[slab(0.72, 0.95, 1.44 + (i % 3) * 1.47,
                                0.73 - (i // 3) * 1.32, PAPER, TEXT)
                           for i in range(len(pool))])
        self.play(FadeOut(sample), FadeOut(group[0]), FadeOut(group[1]), run_time=0.28)
        self.add(pool[4], pool[5])
        self.play(GrowFromCenter(inset), FadeIn(tickets), run_time=1.0)
        self.at("every person in")
        permutation = (4, 3, 5, 2, 0, 1)
        destinations = [t.get_center().copy() for t in tickets]
        self.play(LaggedStart(*[ticket.animate(path_arc=0.28).move_to(destinations[j])
                                for ticket, j in zip(tickets, permutation)], lag_ratio=0.15),
                  run_time=2.28)
        self.at("equal chance")
        drawn = (tickets[1], tickets[4])
        self.play(drawn[0].animate.move_to(p(-0.39, 0.64)),
                  drawn[1].animate.move_to(p(-0.39, -0.67)), run_time=1.42)
        self.play(FadeOut(inset), FadeOut(tickets), run_time=0.44)
        self.at("that supports claims")
        first, second = pool[5], pool[4]
        self.play(LaggedStart(walk(first, 2.83, height=1.42),
                              walk(second, 1.49, height=1.42), lag_ratio=0.25),
                  run_time=2.50)
        self.finish()


class S03Assignment(SpokenScene):
    def construct(self):
        hall = hallway()
        pool = crowd()
        inside = VGroup(person(2.83, LEVEL, 1.42), person(1.49, LEVEL, 1.42))
        cards = rack(2.65, 0.91)
        coin = VGroup(Circle(radius=0.36, color=TEXT, stroke_width=3,
                             fill_color=TRIM, fill_opacity=1),
                      Circle(radius=0.23, color=TEXT, stroke_width=2)).move_to(p(2.65, 0.02))
        self.add(hall, *pool[:4], inside)

        self.at("once people are")
        self.play(FadeIn(cards, shift=UP * 0.27), run_time=1.15)
        self.at("random assignment uses")
        self.play(GrowFromCenter(coin), run_time=0.42)
        self.play(coin.animate(rate_func=there_and_back).stretch(0.13, 0), run_time=0.85)
        self.play(walk(inside[1], 1.89, height=1.42, seconds=1.42))
        self.at("tends to balance")
        self.play(coin.animate(rate_func=there_and_back).stretch(0.13, 0), run_time=0.82)
        self.play(walk(inside[0], 3.41, height=1.42, seconds=1.48))

        self.at("at recruitment")
        local = VGroup(person(-4.56, LEVEL, 1.66, student=True),
                       person(-5.51, LEVEL, 1.66, student=True))
        passer = person(-6.04, -0.18, 1.41)
        self.play(FadeOut(cards), FadeOut(coin), FadeOut(inside), FadeOut(VGroup(*pool[:4])),
                  run_time=0.58)
        self.play(FadeIn(local), FadeIn(passer), run_time=0.49)
        self.at("people nearby")
        self.play(LaggedStart(walk(local[0], -1.06, student=True, seconds=2.38),
                              walk(local[1], -1.98, student=True, seconds=2.38), lag_ratio=0.38),
                  run_time=3.0)
        self.at("a convenient sample")
        tag = label("Convenience sample", -2.62)
        self.play(FadeIn(tag, run_time=0.63),
                  walk(passer, -3.98, -0.18, 1.41, seconds=1.63))
        self.finish()


def audit_trays():
    left = slab(7.15, 3.8, -2.33, -0.15, INK, TRIM)
    right = slab(4.69, 3.8, 3.88, -0.15, INK, TRIM)
    return left, right


def audit_files(x, y, amount):
    """A continuous fill encodes the fraction of coded records in each tray."""
    width = 3.86
    track = slab(width, 0.32, x, y, FLOOR, TRIM)
    mark_width = (width - 0.10) * amount
    fill = slab(mark_width, 0.23, x - (width - 0.10) / 2 + mark_width / 2,
                y, TEAL, radius=min(0.08, mark_width / 4))
    return VGroup(track, fill)


class S04Scope(SpokenScene):
    def construct(self):
        hall = hallway()
        left, right = audit_trays()
        records = VGroup(*[sheet(-2.0 + 0.12 * i, 0.05 + 0.11 * i,
                                 width=2.25, height=1.98, color=TRIM)
                           for i in range(4)]).set_z_index(1)
        self.add(hall)
        self.at("in an audit")
        self.play(FadeIn(records, shift=RIGHT * 0.35), run_time=1.0)
        self.play(FadeIn(left), FadeIn(right), records.animate.move_to(p(-2.33, 0.05)),
                  run_time=1.36)
        other = sheet(3.88, 0.13, width=2.25, height=1.98, color=TRIM)
        self.play(FadeIn(other, shift=RIGHT * 0.55), run_time=0.70)
        self.at("96")
        share = label("96% of samples", -2.33, -1.49, 33)
        left_fill = audit_files(-2.33, -0.97, 0.96)
        right_fill = audit_files(3.88, -0.97, 0.04)
        # Put the quantitative comparison below the files, in equal-length tracks.
        self.play(records.animate.shift(UP * 0.40), other.animate.shift(UP * 0.39),
                  FadeIn(share), run_time=0.58)
        self.play(FadeIn(left_fill[0]), FadeIn(right_fill[0]),
                  GrowFromEdge(left_fill[1], LEFT), GrowFromEdge(right_fill[1], LEFT),
                  run_time=1.36)
        self.at("western industrialized")
        west = label(WESTERN, -2.33, 3.04, 31)
        self.play(FadeIn(west), run_time=0.66)
        self.at("those samples can differ")
        compare = label("Other populations", 3.88, 2.87, 31)
        self.play(FadeIn(compare), run_time=0.72)
        self.at("judge fairness")
        # Visually compare the provenance of the two sets without adding fairness results.
        self.play(Indicate(records, color=TEAL, scale_factor=1.03),
                  Indicate(other, color=TEAL, scale_factor=1.03), run_time=1.30)
        self.at("name who you tested")
        evidence = result(-0.78, -0.10, small=True)
        tab = label("Sample", -2.05, 2.85, 32)
        self.play(FadeOut(west), FadeOut(compare), FadeOut(share),
                  FadeOut(left_fill), FadeOut(right_fill), FadeOut(other), run_time=0.43)
        self.play(FadeIn(evidence, shift=LEFT * 0.46), run_time=0.45)
        self.play(FadeOut(left), FadeOut(right), FadeOut(records),
                  evidence.animate.move_to(p(-1.12, 0.35)), FadeIn(tab), run_time=0.81)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        hall, device, everyday = walk_setup()
        evidence = result(-1.12, 0.35, small=True)
        sample_tab = label("Sample", -2.05, 2.85, 32)
        self.add(hall, evidence, sample_tab)

        self.at("now look at")
        self.play(FadeOut(sample_tab), FadeIn(device),
                  evidence.animate.move_to(p(TIMER_X, 0.43)), run_time=2.17)
        self.at("suppose a lab walk")
        lab_label = label("Lab runway", 2.50)
        walker = person(0.0)
        self.play(FadeIn(walker), run_time=0.42)
        self.play(walk(walker, 4.23, seconds=2.43),
                  FadeIn(lab_label, run_time=0.72))
        self.at("can we count")
        external_label = label("Everyday hallway", -4.54)
        passing = person(-3.38, LEVEL, 2.33, facing=-1)
        self.play(FadeIn(everyday[0]), FadeIn(passing),
                  evidence.animate.move_to(p(-1.12, 0.35)), run_time=2.0)
        self.at("an everyday hallway")
        self.play(FadeIn(external_label), run_time=0.82)
        self.at("what would you need")
        self.play(FadeIn(predict_question(), shift=UP * 0.14, run_time=0.77),
                  walk(passing, EVERYDAY_WALK_END_X, height=2.33, seconds=2.30, facing=-1))
        self.finish()


class S06Think(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        hall, device, everyday = walk_setup()
        self.add(hall, device, everyday, result(-1.12, 0.35, small=True),
                 person(4.23), label("Lab runway", 2.50),
                 label("Everyday hallway", -4.54), predict_question())
        self.wait(4.5)


class S07External(SpokenScene):
    def construct(self):
        hall, device, everyday = walk_setup()
        evidence = result(-1.12, 0.35, small=True)
        lab = label("Lab runway", 2.50)
        public = label("Everyday hallway", -4.54)
        prompt = predict_question()
        walker = person(4.23)
        self.add(hall, device, everyday, evidence, walker, lab, public, prompt)

        self.at("we'd need to check")
        self.play(FadeOut(prompt, run_time=0.46),
                  evidence.animate.stretch(0.10, 0),
                  walk(everyday[1], -4.88, height=2.33, seconds=0.35, facing=-1),
                  run_time=0.35)
        blank = slab(1.55, 0.99, -1.12, 0.35, "#536C81", TEXT)
        self.play(ReplacementTransform(evidence, blank), run_time=0.76)
        setting = label("Everyday setting", -4.54)
        self.at("everyday conditions")
        self.play(swap(public, setting, run_time=0.66),
                  blank.animate.move_to(p(-4.48, 0.67)), run_time=1.49)
        self.play(walk(walker, 1.30, seconds=1.22, facing=-1))
        self.at("ecological validity asks")
        ecological = label("Ecological validity", 0, -3.23, 39)
        self.play(FadeIn(ecological), FadeOut(everyday), run_time=0.65)
        self.at("the lab task")
        self.play(walk(walker, -5.09, feet=LEVEL, seconds=3.21, facing=-1))
        self.at("for a wider claim")
        pool = crowd()
        population = label("Population", -4.54)
        self.play(FadeOut(blank), FadeOut(walker), run_time=0.43)
        self.play(swap(setting, population), FadeIn(pool, shift=RIGHT * 0.30), run_time=1.19)
        self.at("across the people")
        evidence = result(0.55, 0.45)
        self.play(FadeIn(evidence), run_time=0.45)
        self.play(evidence.animate.move_to(p(-0.51, 0.45)), run_time=0.81)
        self.at("and settings")
        self.play(evidence.animate.move_to(p(-1.53, 0.45)),
                  FadeIn(person(2.30, height=2.04), shift=RIGHT * 0.85), run_time=1.68)
        self.at("that's external validity")
        external = label("External validity", 0, -3.23, 39)
        self.play(swap(ecological, external, run_time=0.65), run_time=0.65)
        self.finish()


class S08Replication(SpokenScene):
    def construct(self):
        hall = hallway()
        evidence = result(-1.53, 0.45)
        strip = procedure(2.72, 1.18)
        title = label("Replication", 1.84)
        slot = slab(1.39, 0.86, 2.48, -0.10, INK, TEAL)
        self.add(hall, evidence)

        self.at("replication means")
        self.play(FadeIn(strip, shift=LEFT * 0.46), run_time=1.06)
        self.play(FadeIn(title), evidence.animate.move_to(p(4.56, 0.03)), run_time=1.52)
        self.at("with new data")
        self.play(evidence.animate.move_to(p(4.56, -0.10)), run_time=0.68)
        self.play(Create(slot), run_time=1.52)
        self.at("a direct replication")
        direct = label("Direct replication", 1.84)
        self.play(swap(title, direct), run_time=0.80)
        self.at("the original procedure")
        copy = strip.copy()
        self.play(TransformFromCopy(strip, copy.move_to(p(2.72, -1.32))),
                  FadeOut(slot), run_time=0.98)
        blank = slab(0.76, 0.67, 4.85, -1.32, INK, TEAL)
        walker = person(-0.92, LEVEL, 1.63)
        self.play(FadeIn(blank), FadeIn(walker), run_time=0.41)
        self.play(walk(walker, -0.43, height=1.63, seconds=2.14))
        self.at("a conceptual replication")
        conceptual = label("Conceptual replication", 1.84)
        self.play(FadeOut(copy), FadeOut(walker), FadeOut(direct), run_time=0.48)
        self.play(FadeIn(conceptual),
                  blank.animate.move_to(p(-4.60, 0.70)), run_time=0.70)
        self.at("keeps the idea")
        public_walker = person(-5.94, LEVEL, 2.23)
        self.play(FadeIn(public_walker), run_time=0.65)
        self.at("a different procedure")
        setting = label("Everyday setting", -4.54)
        self.play(walk(public_walker, -3.31, height=2.23, seconds=2.66),
                  FadeIn(setting, run_time=0.58))
        self.finish()


def study_stack(x, y):
    """Equal-footprint stacks represent the same set of studies before and after replication."""
    back = VGroup(*[slab(5.50, 3.57, x + offset, y + offset, WALL, TRIM)
                    for offset in (0.19, 0.10)])
    front = slab(5.50, 3.57, x, y, INK, TEAL)
    markers = VGroup(*[rule(x - 2.19, x + 2.19, y + offset, TRIM, 2)
                       for offset in (0.30, 0.64, 0.98)])
    track = slab(4.40, 0.48, x, y - 0.84, FLOOR, TRIM)
    return VGroup(back, front, markers, track)


def marked_share(x, y, percent):
    usable = 4.26
    width = usable * percent / 100
    return slab(width, 0.35, x - usable / 2 + width / 2, y - 0.84, TEAL)


def trial_record(x, heights):
    form = slab(5.22, 3.62, x, -0.24, PAPER, TRIM)
    marks = VGroup(*[slab(0.11, 0.43, x + dx, dy, TEAL, radius=0.05)
                     for dx, dy in zip((-1.32, -0.45, 0.51, 1.43), heights)])
    return form, marks


class S09OpenScience(SpokenScene):
    def construct(self):
        hall = hallway()
        original = study_stack(-3.05, -0.05)
        repeat = study_stack(2.95, -0.05)
        cards = VGroup(result(-1.12, 0.35, small=True), result(1.12, 0.65, small=True))
        self.add(hall, cards)

        self.at("independent teams repeated")
        self.play(cards.animate.move_to(p(-3.05, 0.30)), FadeIn(original, shift=UP * 0.23),
                  run_time=1.43)
        self.at("hundred psychology studies")
        count = label(COUNT, -0.25, 2.89, 38)
        self.play(FadeOut(cards), FadeIn(count, shift=DOWN * 0.18), run_time=0.72)
        self.play(FadeIn(repeat, shift=RIGHT * 0.52), run_time=1.34)
        self.at("97", lead=0.42)
        orig_share = marked_share(-3.05, -0.05, 97)
        orig_title = label("Original positives: 97%", -3.05, 1.15, 32)
        # The top text has its own area above the tracks and ruled marks.
        self.play(FadeOut(original[2]), run_time=0.20)
        self.play(FadeIn(orig_title, run_time=0.30),
                  GrowFromEdge(orig_share, LEFT, run_time=0.80))
        self.at("were treated as")
        result_tab = result(-3.05, 0.17)
        self.play(FadeIn(result_tab, shift=DOWN * 0.22), run_time=0.90)
        self.at("only 36")
        repeat_share = marked_share(2.95, -0.05, 36)
        repeat_title = label("Repeats meeting\ncutoff: 36%", 2.95, 0.96, 32)
        self.play(FadeOut(repeat[2]), run_time=0.20)
        self.play(FadeIn(repeat_title, run_time=0.30),
                  GrowFromEdge(repeat_share, LEFT, run_time=0.95))
        self.at("statistical cutoff for")
        repeat_tab = result(2.95, -0.07)
        self.play(FadeIn(repeat_tab, shift=DOWN * 0.22), run_time=1.10)

        self.at("small samples can")
        first, first_marks = trial_record(-3.00, (0.62, 0.14, 0.45, 0.82))
        second, second_marks = trial_record(3.00, (0.46, 0.71, -0.07, 0.54))
        schematic = label("Schematic trials", 0, 2.89, 32)
        self.play(FadeOut(VGroup(original, repeat, count, orig_share, repeat_share,
                                 orig_title, repeat_title, result_tab, repeat_tab)), run_time=0.35)
        self.play(FadeIn(first), FadeIn(second), FadeIn(schematic),
                  FadeIn(first_marks), FadeIn(second_marks), run_time=0.50)
        self.at("swing by chance")
        self.play(*[mark.animate.shift(UP * dy)
                    for mark, dy in zip(second_marks, (-0.51, 0.31, 0.33, -0.50))],
                  run_time=1.46)
        self.at("sharing data and materials")
        materials = rack(1.18, -0.12)
        data = sheet(-2.86, -0.13, width=3.28, height=3.95, color=TEAL)
        data_label = label("Data", -2.86, 2.90)
        materials_label = label("Materials", 1.18, 2.90)
        self.play(FadeOut(second), FadeOut(first_marks), FadeOut(second_marks),
                  FadeOut(schematic), run_time=0.43)
        self.play(ReplacementTransform(first, data), FadeIn(materials, shift=LEFT * 0.50),
                  run_time=1.26)
        self.play(FadeIn(data_label), FadeIn(materials_label), run_time=0.56)
        self.at("other teams check")
        reader = person(5.41, LEVEL, height=2.67, facing=-1)
        self.play(FadeIn(reader, shift=LEFT * 0.57), run_time=0.62)
        self.play(walk(reader, 3.50, height=2.67, seconds=2.90, facing=-1))
        self.finish()


def consent_form(x, y, width=3.37, height=3.45):
    return sheet(x, y, width, height, lines=False)


def consent_page():
    """The information sheet travels from the volunteer to the reviewer."""
    return consent_form(-0.31, 0.05)


class S10Preregistration(SpokenScene):
    def construct(self):
        hall = hallway()
        strip = procedure(2.90, 1.21)
        evidence = result(4.67, -0.60)
        self.add(hall, strip, evidence)

        self.at("picking tests after")
        marks = VGroup(*[sheet(-0.65 + 1.37 * i, -0.60, 1.18, 1.88, TRIM)
                         for i in range(3)])
        self.play(LaggedStart(*[FadeIn(mark, shift=RIGHT * 0.39) for mark in marks],
                              lag_ratio=0.30), run_time=1.59)
        choices = SurroundingRectangle(marks[2], buff=0.10, color=RED,
                                         stroke_width=3, corner_radius=0.08)
        self.at("produce effects")
        self.play(Create(choices), run_time=0.72)
        self.play(choices.animate.move_to(marks[0]),
                  evidence.animate.move_to(p(3.78, -0.60)), run_time=1.16)

        self.at("preregistration puts")
        plan = sheet(0.40, -0.14, width=3.96, height=3.68)
        VGroup(*plan[1:]).shift(DOWN * 0.23)
        heading = label("Preregistration", 1.39)
        planned = label("Planned tests", 0.40, 1.22, 33)
        date = boxed_label("Dated record", color=TEXT, size=29, fill_opacity=0.12)
        date.move_to(p(0.40, 0.43))
        self.play(FadeOut(VGroup(strip, evidence, marks, choices)), run_time=0.63)
        self.play(FadeIn(plan, shift=UP * 0.21), FadeIn(heading), run_time=0.75)
        self.at("the test plan")
        self.play(FadeIn(planned, shift=DOWN * 0.12), run_time=0.62)
        self.at("a dated record")
        self.play(FadeIn(date, shift=DOWN * 0.08), run_time=0.65)
        self.at("researchers collect")
        device = timer()
        self.play(FadeIn(device), run_time=1.19)
        self.at("examine outcomes")
        evidence = result(TIMER_X, -0.55)
        self.play(FadeIn(evidence, shift=DOWN * 0.43), run_time=1.16)
        self.at("explore unexpected patterns")
        explored = sheet(4.23, -0.14, width=3.32, height=3.68, color=TEAL)
        tab = label("Exploratory", 4.23, 1.04, 33)
        self.play(FadeOut(device), FadeOut(evidence), run_time=0.55)
        self.play(FadeIn(explored, shift=LEFT * 0.52), run_time=1.05)
        self.at("label those analyses")
        self.play(FadeIn(tab, shift=UP * 0.19), run_time=0.76)
        self.finish()


class S11Participants(SpokenScene):
    def construct(self):
        hall = hallway(closed=True)
        leaf = hall[-1][-1]
        volunteer = person(-5.72, LEVEL, 2.52)
        page = consent_page()
        self.add(hall, volunteer)

        self.at("repeating a study")
        self.play(walk(volunteer, -3.38, height=2.52, seconds=3.17))
        self.at("informed consent")
        consent = label("Informed consent", -0.31)
        self.play(GrowFromEdge(page, UP), run_time=0.64)
        self.play(FadeIn(consent), run_time=0.49)
        topics = [
            label("Procedures", -0.31, 0.96, 30),
            label("Risks", -0.31, 0.30, 30),
            label("Benefits", -0.31, -0.36, 30),
            label("Right to leave", -0.31, -1.02, 30),
        ]
        self.at("procedures")
        self.play(FadeIn(topics[0], shift=UP * 0.13), run_time=0.58)
        self.at("risks")
        self.play(FadeIn(topics[1], shift=UP * 0.13), run_time=0.51)
        self.at("benefits")
        self.play(FadeIn(topics[2], shift=UP * 0.13), run_time=0.54)
        self.at("right to leave")
        self.play(FadeIn(topics[3]),
                  Transform(leaf, doorway()[-1]), run_time=0.72)
        self.play(walk(volunteer, -5.19, height=2.52, seconds=1.52, facing=-1))

        self.at("minimize harm")
        self.play(FadeOut(VGroup(consent, *topics)), run_time=0.43)
        risk = slab(0.37, 1.95, 0.30, 0.01, RED)
        self.play(FadeIn(risk), run_time=0.32)
        self.play(risk.animate.stretch(0.26, 1, about_edge=DOWN), run_time=0.77)
        self.at("protect private data")
        private_record = sheet(3.74, 0.05, width=3.30, height=3.45, color=TEAL)
        name = label("Name", 3.74, 1.02, 29)
        # The flap unfolds over a non-text identifier once the field has been identified.
        identifier = rule(2.82, 4.66, 0.48, TEAL, 4)
        flap = slab(2.31, 0.44, 3.74, 0.48, INK)
        self.play(FadeOut(risk), FadeIn(private_record), FadeIn(name),
                  FadeIn(identifier), run_time=0.56)
        self.play(GrowFromEdge(flap, UP), run_time=0.59)
        self.at("share research burdens")
        waiting = person(-4.06, LEVEL, 1.92)
        self.play(FadeOut(VGroup(private_record, flap, name, identifier)),
                  FadeIn(waiting), run_time=0.66)
        self.at("benefits fairly")
        self.play(walk(waiting, -2.27, height=1.92, seconds=1.35))
        self.finish()


class S12Oversight(SpokenScene):
    def construct(self):
        hall = hallway(closed=True)
        leaf = hall[-1][-1]
        page = consent_page().set_z_index(3)
        reviewer = person(4.99, LEVEL, 2.64, facing=-1)
        review = slab(5.54, 3.16, 1.64, 0.16, INK, TRIM).set_z_index(1)
        self.add(hall, page)

        self.at("an independent committee")
        self.play(FadeIn(reviewer, shift=LEFT * 0.37), run_time=1.12)
        self.at("institutional review board")
        board = label("Institutional Review Board", 1.50, 2.95, 36)
        self.play(FadeIn(board), page.animate.move_to(p(3.22, 0.11)), run_time=1.13)
        self.at("checks those protections")
        self.play(FadeIn(review), page.animate.move_to(p(1.33, 0.16)).scale(0.51),
                  run_time=1.51)
        self.at("some studies qualify")
        upper = VMobject(color=TRIM, stroke_width=3).set_z_index(2)
        upper.set_points_as_corners([p(-0.55, 0.16), p(1.12, 0.64), p(2.33, 0.64)])
        lower = VMobject(color=TRIM, stroke_width=3).set_z_index(2)
        lower.set_points_as_corners([p(-0.55, 0.16), p(1.12, -0.52), p(2.33, -0.52)])
        self.play(Create(upper), Create(lower), page.animate.move_to(p(-0.14, 0.16)),
                  run_time=0.97)
        self.at("for exemption")
        exemption = label("Exemption", -4.75, 1.08, 33)
        self.play(FadeIn(exemption), upper.animate.set_stroke(TEXT, width=4), run_time=0.65)
        self.at("the institution determines")
        self.play(page.animate.move_to(p(3.14, 0.39)), run_time=1.38)
        self.at("otherwise when")
        self.play(FadeOut(exemption), upper.animate.set_stroke(TRIM, width=3),
                  page.animate.move_to(p(-0.14, 0.16)), run_time=0.89)
        self.at("human research rules")
        self.play(lower.animate.set_stroke(TEXT, width=4),
                  page.animate.move_to(p(3.13, -0.38)), run_time=1.46)
        self.at("need approval", lead=0.45)
        approval = label("Board approval", -4.75, -0.56, 33)
        self.play(FadeIn(approval), run_time=0.34)
        self.at("before they begin")
        self.wait(1.34)
        self.play(FadeOut(VGroup(board, approval, review, page, upper, lower)),
                  Transform(leaf, doorway()[-1]), run_time=0.95)
        self.at("each new test")
        evidence = result(2.04, 0.16)
        sample = boxed_label("Sample", color=TEXT, size=30, fill_opacity=0.12)
        sample.next_to(evidence, UP, buff=0.25)
        pack = VGroup(evidence, sample)
        new_researcher = person(-5.88, height=2.43)
        self.play(FadeIn(pack), FadeIn(new_researcher), run_time=0.52)
        self.play(pack.animate.shift(LEFT * 5.94),
                  walk(new_researcher, -5.00, height=2.43, seconds=2.25), run_time=2.25)
        self.finish()


class SEnd(EndCard):
    LINE = "Match your claim to who was tested and where it held."
