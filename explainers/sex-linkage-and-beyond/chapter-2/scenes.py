"""Two Ways Parent of Origin Matters, on chapter one's inheritance board.

COLOR MAP
  TEAL  = maternal chromosomes, organelles and their routes
  GOLD  = paternal chromosomes, organelles and their routes
  TEXT  = white-eye allele; RED = red-eye allele (chapter one)
  GREY  = Y chromosome, neutral slots and inactive marks
  GREEN = expressed output
"""
from bp_parts import *
from bp_style import EndCard


LESSON = "Sex Linkage, Dosage Compensation and Non-Mendelian Inheritance"
QUESTION = "Who can continue the organelle lineage through eggs?"
QUESTION_STYLE = {"y": -3.23, "size": 32, "max_w": 10.9}


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to(point(x, y))


def schematic():
    return scope_tag("schematic", size=28)


def board(w, h, x, y, color=GREY, fill=0.26):
    return RoundedRectangle(
        corner_radius=min(0.2, h / 2), width=w, height=h,
        stroke_color=color, stroke_width=2.5,
        fill_color=color, fill_opacity=fill,
    ).move_to(point(x, y))


def organelle(color=TEAL, chloroplast=False, width=0.56):
    """A filled cartoon block with a DNA badge, shared by all transmission beats."""
    body = RoundedRectangle(
        corner_radius=width * (0.13 if chloroplast else 0.3), width=width,
        height=width * 0.61, color=color, stroke_width=2.8,
        fill_color=color, fill_opacity=0.53,
    )
    dna = RoundedRectangle(
        corner_radius=width * 0.045, width=width * 0.40, height=width * 0.12,
        stroke_width=0, fill_color=TEXT, fill_opacity=1,
    ).move_to(body)
    g = VGroup(body, dna)
    g.dna = dna
    return g


def egg(x, y, radius, crowded=False):
    center = point(x, y)
    shell = Circle(radius=radius, color=TEAL, stroke_width=4.5,
                   fill_color=TEAL, fill_opacity=0.30).move_to(center)
    nucleus = Circle(radius=radius * 0.35, color=GREY, stroke_width=3,
                     fill_color=BG, fill_opacity=1).move_to(center)
    placements = [(-.48, .35), (.48, .35), (-.36, -.48), (.46, -.42)]
    if crowded:
        placements += [(-.68, -.07), (.70, -.01), (-.01, .59)]
    contents = VGroup(*[
        organelle(chloroplast=i % 2 == 1, width=radius * .29)
        .move_to(center + radius * point(dx, dy))
        for i, (dx, dy) in enumerate(placements)
    ])
    g = VGroup(shell, nucleus, contents)
    g.shell, g.nucleus, g.contents = shell, nucleus, contents
    return g


def sperm(x, y, scale=1):
    head = Ellipse(width=1.12, height=0.64, color=GOLD, stroke_width=3.5,
                   fill_color=GOLD, fill_opacity=0.30).move_to(point(x, y))
    nucleus = board(.69, .31, x, y, GOLD, .55)
    tail = CubicBezier(point(x + .57, y), point(x + 1.2, y + .48),
                       point(x + 1.33, y - .55), point(x + 2, y + .05),
                       color=GOLD, stroke_width=3.5)
    return VGroup(head, nucleus, tail).scale(scale, about_point=point(x, y))


def gametes(detail=False):
    """The opening view and the closer look at the same labelled cartoons."""
    if detail:
        e, s = egg(-2.9, .05, 2.25, crowded=True), sperm(2.5, .05, .92)
        e_name = label("egg", -2.9, 2.68, TEAL, 34)
        s_name = label("sperm", 2.6, .78, GOLD)
    else:
        e, s = egg(-1.8, .94, 1.72), sperm(2.01, 1, 1.27)
        e_name = label("egg", -1.8, -1.09, TEAL)
        s_name = label("sperm", 2.05, .22, GOLD)
    return e, s, e_name, s_name


def organelle_stage():
    return board(12.5, 6.22, 0, .08, TEAL, .13)


def lanes(expanded=False):
    """The same two inheritance lanes on the title, hook and comparison."""
    top, bottom, height = (1.45, -1.45, 2.6) if expanded else (-1.78, -2.95, .84)
    return VGroup(board(12.5, height, 0, top, TEAL, .18),
                  board(12.5, height, 0, bottom, GOLD, .16))


def hook_scope():
    return schematic().move_to(point(5.3, -.8))


def question_lanes():
    bars = lanes()
    names = VGroup(label("Which DNA arrives?", 0, -1.78, TEAL, 34),
                   label("Which allele acts?", 0, -2.95, GOLD, 34))
    return bars, names


def route_map():
    """The X-shaped maternal and paternal routes at the end of chapter one."""
    return VGroup(
        Line(point(-2.6, 1.1), point(2.6, -1.2), color=TEAL, stroke_width=12),
        Line(point(2.6, 1.1), point(-2.6, -1.2), color=GOLD, stroke_width=12),
    ).move_to(point(-.1, .5))


def small_route_map():
    return route_map().scale(.31).move_to(point(-5.16, 2.62))


def allele(x, y, color, name=None, width=2.85, height=1.0):
    """Use the same DNA strip in either parental chromosome block."""
    frame = board(width, height, x, y, color, .30)
    strip = RoundedRectangle(corner_radius=.075, width=width * .64,
                             height=height * .19, stroke_width=0,
                             fill_color=TEXT, fill_opacity=1)
    strip.move_to(point(x, y - (height * .24 if name else 0)))
    g = VGroup(frame, strip)
    g.strip = strip
    if name:
        g.add(label(name, x, y + height * .18, TEXT, 29).set_z_index(2))
    return g


def arrow(a, b, color=TEAL, width=6):
    return Arrow(a, b, buff=0, color=color, stroke_width=width,
                 max_tip_length_to_length_ratio=.21)


def person(title, x, y, color=GREY, w=3.26, h=1.2):
    frame = board(w, h, x, y, color, .31)
    title = label(title, x, y + .28, TEXT, 30).set_z_index(2)
    badge = organelle(width=.70).move_to(point(x, y - .24))
    g = VGroup(frame, title)
    g.frame, g.badge = frame, badge
    return g


def lineage():
    """Stable landmarks for the maternal pedigree, the prediction and its reveal."""
    p = person("mother", 0, 2.37, TEAL)
    d = person("daughter", -2.9, .51)
    s = person("son", 2.9, .51)
    left = arrow(point(-.69, 1.68), point(-2.9, 1.22))
    right = arrow(point(.69, 1.68), point(2.9, 1.22))
    egg_space = board(2.28, 1.0, -2.9, -1.58, GREY, .19)
    sperm_space = board(2.28, 1.0, 2.9, -1.58, GREY, .19)
    return p, d, s, VGroup(left, right), VGroup(egg_space, sperm_space)


def badge_route(source, child):
    end = child.badge.get_center()
    direction = np.sign(end[0])
    path = CubicBezier(source.get_center(), point(direction * .85, 1.7),
                       point(direction * .79, end[1]), end)
    traveler = source.copy()
    return MoveAlongPath(traveler, path, remover=True)


def receive(child):
    return AnimationGroup(
        FadeIn(child.badge),
        child.frame.animate.set_fill(TEAL, .47).set_stroke(TEAL),
    )


def carrier(child):
    child.frame.set_fill(TEAL, .47).set_stroke(TEAL)
    return child


def lineage_carries():
    p, d, s, routes, slots = lineage()
    return VGroup(p, carrier(d), carrier(s), routes, p.badge, d.badge, s.badge), slots


def approach_routes():
    return VGroup(*[
        DashedLine(point(x, -.18), point(x, -.86), dash_length=.13,
                   color=GREY, stroke_width=4)
        for x in (-2.9, 2.9)
    ])


def neutral_lane():
    return VGroup(board(5.7, .48, 0, -2.49, GREY, .14),
                  label("Expression", 0, -2.49, GREY, 28))


def predict_header():
    return boxed_label("Transmission", TEAL, size=34, box=(3.75, .77),
                       fill_opacity=.35).move_to(point(-4.47, 2.62))


def predict_scope():
    return schematic().move_to(point(5.17, 1.93))


def question_backing():
    return board(11.64, .71, -.5, QUESTION_STYLE["y"], GOLD, .26)


def predict_world():
    carried, slots = lineage_carries()
    for slot in slots:
        slot.set_fill(GREY, .41)
    return VGroup(carried, slots, approach_routes(), neutral_lane(),
                  predict_header(), predict_scope(), question_backing())


def nuclear_world():
    nucleus = board(7.88, 5.25, -1, .13, GREY, .23)
    n_title = label("nucleus", -1, 2.34, TEXT)
    m = allele(-2.91, 1.02, TEAL, "maternal copy")
    p = allele(.91, 1.02, GOLD, "paternal copy")
    return nucleus, n_title, m, p


def mark(x, y, width=.83):
    return board(width, .24, x, y, GREY, .84)


def output_arrow(x, top, bottom):
    return arrow(point(x, top), point(x, bottom), GREEN, 9)


def comparison():
    """The same side-by-side close-up in the comparison and the closing beat."""
    panels = TwoPanel("Which DNA arrives?", "Which allele acts?",
                      colors=(TEAL, GOLD), top=2.85, bottom=-2.55)
    panels.left_frame.set_fill(TEAL, .17)
    panels.right_frame.set_fill(GOLD, .15)
    e = egg(-3.3, -.17, 1.63)
    m = allele(2.06, .18, TEAL, "maternal", width=2.15)
    p = allele(4.54, .18, GOLD, "paternal", width=2.15)
    on = output_arrow(2.06, -.43, -1.44)
    off = mark(4.54, -.93, width=.70)
    return panels, e, m, p, on, off


def lens(x, y, r):
    ring = Circle(radius=r, color=TEXT, stroke_width=4).move_to(point(x, y))
    handle = Line(point(x + r * .73, y - r * .68),
                  point(x + r * 1.01, y - r * .96), color=TEXT, stroke_width=6)
    return VGroup(ring, handle)


class S00Title(TitleCard):
    LESSON = LESSON
    TITLE = "Two Ways Parent of Origin Matters"

    def construct(self):
        bars = lanes()
        title = fit_text(self.TITLE, max_w=11.65, size=54, min_size=44,
                         font=TITLE_FONT, color=TEXT).move_to(point(0, .75))
        lesson = fit_text(self.LESSON.upper(), max_w=12, size=23, min_size=22,
                          color=TEAL, max_lines=1).next_to(title, UP, buff=.42)
        rule = Line(LEFT * 1.4, RIGHT * 1.4, color=GOLD, stroke_width=4).next_to(title, DOWN, buff=.37)
        self.play(LaggedStart(GrowFromCenter(bars[0]), GrowFromCenter(bars[1]),
                              lag_ratio=.28), run_time=.8)
        self.play(FadeIn(lesson), FadeIn(title, shift=UP * .13),
                  GrowFromCenter(rule), run_time=.82)
        self.finish()


class S01Hook(SpokenScene):
    def construct(self):
        route = route_map()
        self.add(route)
        self.play(ShowPassingFlash(route[0].copy().set_stroke(width=16), time_width=.65),
                  ShowPassingFlash(route[1].copy().set_stroke(width=16), time_width=.65),
                  run_time=1.65)
        self.at("sat on the X")
        self.play(Transform(route, small_route_map()), run_time=1.35)

        e, s, e_name, s_name = gametes()
        self.at("Can parent of origin")
        self.play(GrowFromCenter(e.shell), run_time=1.0)
        self.play(FadeIn(e.nucleus), FadeIn(e.contents), FadeIn(e_name), run_time=.65)
        self.play(FadeIn(s, shift=LEFT * .6), run_time=.93)
        self.play(FadeIn(s_name), FadeIn(hook_scope()), run_time=.55)

        bars, names = question_lanes()
        self.at("in two different ways")
        self.play(LaggedStart(GrowFromCenter(bars[0]), GrowFromCenter(bars[1]),
                              lag_ratio=.46), run_time=1.75)
        self.at("whether transmission")
        self.play(FadeIn(names[0]), run_time=.65)
        self.at("or expression changed")
        self.play(FadeIn(names[1]), run_time=.8)
        self.finish()


class S02TwoLanes(SpokenScene):
    def construct(self):
        bars, questions = question_lanes()
        e, s, en, sn = gametes()
        opener = VGroup(e, s, en, sn, small_route_map())
        scope = hook_scope()
        self.add(bars, questions, opener, scope)
        expanded = lanes(expanded=True)
        self.at("In the first lane")
        self.play(FadeOut(opener), FadeOut(questions), FadeOut(scope), run_time=.7)
        self.play(Transform(bars, expanded), FadeIn(schematic()), run_time=.95)
        transmission = label("Transmission", -4.42, 1.45, TEAL, 32)
        expression = label("Expression", -4.42, -1.45, GOLD, 32)
        track = arrow(point(-2.39, .68), point(5.38, .68), TEAL)
        target = board(1.8, 1.25, 4.7, 1.61, TEAL, .26)
        travelers = VGroup(*[
            organelle(width=.65).move_to(point(-1.93 + i * .82, 1.61))
            for i in range(3)
        ])
        self.play(GrowArrow(track), FadeIn(target), run_time=.72)
        self.play(FadeIn(travelers), run_time=.47)
        self.at("which DNA arrives")
        self.play(travelers.animate.arrange(RIGHT, buff=.12).scale(.75)
                  .move_to(point(4.7, 1.61)), run_time=2.03)
        self.play(FadeIn(transmission), run_time=.55)

        self.at("In the second")
        nucleus = board(3.8, 1.68, 2.66, -1.45, GREY, .25)
        m = allele(-1.78, -1.1, TEAL, width=1.64, height=.42)
        p = allele(-1.78, -1.8, GOLD, width=1.64, height=.42)
        self.play(FadeIn(nucleus), FadeIn(m), FadeIn(p), run_time=.8)
        self.at("which parental nuclear allele")
        self.play(m.animate.shift(RIGHT * 3.82), p.animate.shift(RIGHT * 3.82), run_time=1.85)
        out = arrow(point(2.98, -1.1), point(4.12, -1.1), GREEN)
        tag = mark(3.33, -1.8, .48)
        self.play(GrowArrow(out), FadeIn(tag), run_time=.78)
        self.play(FadeIn(expression), run_time=.65)

        self.at("Keep transmission")
        self.play(bars[0].animate.set_fill(TEAL, .30).set_stroke(width=5), run_time=.8)
        self.at("and expression separate")
        self.play(bars[1].animate.set_fill(GOLD, .27).set_stroke(width=5), run_time=.8)
        self.at("Both mechanisms")
        result = boxed_label("Different routes through a pedigree", TEXT, size=31,
                             box=(8.2, .69), fill_opacity=.18).move_to(point(-.72, -3.22))
        self.play(target.animate.set_fill(TEAL, .53),
                  nucleus.animate.set_fill(GREY, .45), run_time=1.3)
        self.at("for different physical reasons")
        self.play(FadeIn(result), run_time=.93)
        self.finish()


class S03Organelles(SpokenScene):
    def construct(self):
        e, s, en, sn = gametes(detail=True)
        f = organelle_stage()
        exemplars = VGroup(organelle(width=1.43).move_to(point(2.06, 1.78)),
                           organelle(chloroplast=True, width=1.43).move_to(point(2.06, .42)))
        mito = label("mitochondrion", 4.29, 1.78, TEAL, 30)
        chloro = label("chloroplast", 4.29, .42, TEAL, 30)
        nucleus_name = label("nucleus", -2.9, .05, TEXT, 29)
        dna_name = label("small genomes", 3.15, -.92, TEXT)
        self.add(f, e.shell, e.nucleus, e.contents[0], schematic())
        self.at("Mitochondria and chloroplasts")
        self.play(TransformFromCopy(e.contents[0], exemplars[0]), run_time=.85)
        self.play(FadeIn(mito), FadeIn(e.contents[1]), run_time=.53)
        self.play(TransformFromCopy(e.contents[1], exemplars[1]), run_time=.75)
        self.play(FadeIn(chloro), run_time=.51)

        self.at("small genomes outside")
        self.play(FadeIn(dna_name),
                  *[Indicate(g.dna, color=TEXT, scale_factor=1.32) for g in exemplars],
                  run_time=1.22)
        self.play(FadeIn(nucleus_name), e.nucleus.animate.set_fill(GREY, .25), run_time=.7)
        self.at("An egg supplies")
        self.play(FadeIn(en), e.shell.animate.set_fill(TEAL, .44), run_time=.67)
        self.play(LaggedStart(*[GrowFromCenter(o) for o in e.contents[2:]],
                              lag_ratio=.48), run_time=2.02)
        self.play(FadeOut(VGroup(exemplars, mito, chloro, dna_name)), run_time=.65)

        self.at("A male gamete")
        self.play(FadeIn(s, shift=RIGHT * .95),
                  e.shell.animate.set_fill(TEAL, .19), run_time=1.56)
        self.play(FadeIn(sn), run_time=.65)
        self.at("far less cytoplasm")
        small = label("less cytoplasm", 3.44, -.76, GOLD, 30)
        self.play(FadeIn(small), s[0].animate.set_fill(GOLD, .72), run_time=.84)
        self.at("That difference gives")
        large = boxed_label("many maternal organelles", TEAL, size=31,
                            box=(5.52, .60), pad=.15, min_size=28,
                            fill_opacity=.34).move_to(point(-2.9, -2.59))
        self.play(e.shell.animate.set_fill(TEAL, .43), run_time=1.04)
        self.play(LaggedStart(*[Indicate(o, scale_factor=1.18, color=TEAL)
                                for o in e.contents], lag_ratio=.30), run_time=2.03)
        self.at("numerical head start")
        self.play(FadeIn(large), run_time=.94)
        self.finish()


class S04Maternal(SpokenScene):
    def construct(self):
        e, s, en, sn = gametes(detail=True)
        e.shell.set_fill(TEAL, .43)
        e.nucleus.set_fill(GREY, .25)
        self.add(organelle_stage(), e, en,
                 label("nucleus", -2.9, .05, TEXT, 29), schematic())
        source = organelle(GOLD, width=.88).move_to(point(2.77, 2.64))
        self.add(source)
        panels, branches, samples = [], [], []
        for x, name in zip((.50, 2.77, 5.04), ("excluded", "depleted", "destroyed")):
            panel = VGroup(board(2.07, 2.84, x, -.16, GREY, .27),
                           label(name, x, .96, TEXT, 28),
                           label("schematic", x, -1.19, GREY, 24))
            branch = arrow(point(2.77, 2.25), point(x, 1.39), GOLD, 4)
            sample = organelle(GOLD, width=.62).move_to(point(x, .24))
            panels.append(panel)
            branches.append(branch)
            samples.append(sample)

        self.at("exclude deplete or destroy")
        for panel, branch, sample in zip(panels, branches, samples):
            self.play(FadeIn(panel[0]), GrowArrow(branch), run_time=.54)
            self.play(FadeIn(panel[1:]), FadeIn(sample), run_time=.47)
        barrier = Line(point(-.18, -.05), point(1.18, -.05), color=GREY, stroke_width=5)
        depleted = VGroup(*[
            organelle(GOLD, width=.37).move_to(point(x, -.33))
            for x in (2.43, 3.11)
        ])
        self.play(Create(barrier), FadeIn(depleted), run_time=.38)
        self.play(samples[0].animate.shift(UP * .16),
                  FadeOut(depleted, shift=DOWN * .23),
                  FadeOut(samples[2], scale=.45), run_time=1.05)

        self.at("Organelle genomes are")
        self.clear()
        p, d, s, routes, _ = lineage()
        self.add(p, d, s, schematic())
        self.play(GrowFromCenter(p.badge), run_time=1.15)
        scope = caption("Generally maternal · exceptions occur", color=TEAL, size=32, y=-2.83)
        self.play(FadeIn(scope), run_time=.85)
        self.at("inherited from the mother")
        self.play(p.frame.animate.set_fill(TEAL, .51), run_time=.95)

        self.at("mother's organelle pattern")
        self.play(GrowArrow(routes[0]), GrowArrow(routes[1]), run_time=.79)
        self.at("reaches sons and daughters")
        self.play(badge_route(p.badge, s), badge_route(p.badge, d), run_time=1.21)
        self.play(receive(s), receive(d), run_time=.89)

        self.at("Some species instead")
        other = boxed_label("paternal or biparental", GOLD, size=31).move_to(point(0, -1.72))
        gold = organelle(GOLD, width=.65).move_to(other.get_left() + LEFT * .65)
        teal = organelle(width=.65).move_to(other.get_right() + RIGHT * .65)
        self.play(FadeIn(gold), run_time=.78)
        self.at("or biparental organelle")
        self.play(FadeIn(teal), run_time=.8)
        self.play(FadeIn(other), run_time=1.03)
        self.finish()


class S05Lineage(SpokenScene):
    def construct(self):
        p, d, s, routes, slots = lineage()
        self.add(p, p.badge, d, s, schematic())
        self.at("Both sexes can inherit")
        self.play(GrowArrow(routes[0]), GrowArrow(routes[1]), run_time=1.09)
        self.play(badge_route(p.badge, d), badge_route(p.badge, s), run_time=2.01)
        self.play(receive(d), receive(s), run_time=1.0)
        self.at("Each child now carries")
        self.play(d.frame.animate.set_fill(TEAL, .65),
                  s.frame.animate.set_fill(TEAL, .65), run_time=1.27)
        self.at("But carrying a variant")
        blank = label("Next generation", 0, -2.56, GREY)
        self.play(LaggedStart(*[FadeIn(f) for f in slots], lag_ratio=.56), run_time=1.54)
        self.play(FadeIn(blank), run_time=.91)
        self.finish()


class S06Imprint(SpokenScene):
    def construct(self):
        nuc, title, m, p = nuclear_world()
        self.add(nuc, schematic())
        self.at("Imprinting is different")
        expression = boxed_label("Expression", GOLD, size=35, box=(3.1, .78),
                                 fill_opacity=.38).move_to(point(4.73, 2.53))
        self.play(FadeIn(expression), run_time=1.17)

        self.at("An imprinted gene")
        self.play(FadeIn(title), run_time=.74)
        self.play(FadeIn(m, shift=RIGHT * .44), run_time=1.0)
        self.at("Both parents transmit")
        self.play(FadeIn(p, shift=LEFT * 1.05), run_time=1.15)

        self.at("only one parental copy")
        on = output_arrow(-2.91, .39, -1.23)
        off = DashedLine(point(.91, .39), point(.91, -.41),
                         dash_length=.17, color=GREY, stroke_width=5)
        result = boxed_label("expressed", GREEN, size=32, box=(2.68, .86),
                             fill_opacity=.44).move_to(point(-2.91, -1.80))
        silent = label("silent", .91, -1.76, GREY)
        self.play(GrowArrow(on), Create(off), run_time=1.35)
        self.play(FadeIn(result), FadeIn(silent), run_time=.78)

        self.at("parent of origin mark")
        tag = mark(.91, -.38, 1.53)
        mark_name = VGroup(board(3.16, 1.37, 4.79, .78, GREY, .38),
                           label("Parent-of-origin\nmark", 4.79, .78, TEXT, 28))
        self.play(FadeIn(tag, shift=DOWN * .27), run_time=.82)
        self.play(FadeIn(mark_name), run_time=.92)

        self.at("does not change")
        no_change = label("DNA sequence\nunchanged", 4.75, -.43, TEXT, 29)
        self.play(*[Indicate(a.strip, color=TEXT, scale_factor=1.31) for a in (m, p)],
                  FadeIn(no_change), run_time=1.56)
        self.play(FadeOut(mark_name), FadeOut(no_change), run_time=.6)

        self.at("marks are set")
        copy = allele(4.72, .59, GOLD, width=2.69, height=.85)
        new_tag = mark(4.72, 1.30, 1.48)
        set_text = label("Set in gametes", 4.72, -.38, TEXT, 29)
        self.play(FadeIn(copy, shift=RIGHT * .43), run_time=.77)
        self.play(FadeIn(new_tag, shift=DOWN * .17), run_time=.75)
        self.play(FadeIn(set_text), run_time=.76)
        self.at("then reset in")
        reset = label("Reset next\ngeneration", 4.72, -.48, TEXT, 29)
        self.play(FadeOut(new_tag, shift=UP * .45), swap(set_text, reset), run_time=1.42)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        p, d, s, routes, slots = lineage()
        self.add(p, p.badge, neutral_lane(), predict_scope())
        self.at("Both a daughter")
        self.play(FadeIn(d), FadeIn(s), run_time=.95)
        self.play(GrowArrow(routes[0]), GrowArrow(routes[1]), run_time=1.0)
        self.play(badge_route(p.badge, d), badge_route(p.badge, s), run_time=2.00)
        self.at("Each carries it")
        self.play(receive(d), receive(s), run_time=1.24)

        self.at("Which child can place")
        q = question_card(QUESTION, **QUESTION_STYLE)
        self.play(FadeIn(slots), run_time=1.0)
        self.play(FadeIn(question_backing()), FadeIn(q), run_time=1.03)
        self.at("next generation's eggs")
        approaches = approach_routes()
        self.play(Create(approaches), run_time=1.15)
        self.at("Trace the lineage")
        self.play(*[ShowPassingFlash(r.copy().set_stroke(width=10), time_width=.62)
                    for r in routes], slots[0].animate.set_fill(GREY, .41),
                  slots[1].animate.set_fill(GREY, .41), run_time=2.36)
        self.at("is about transmission")
        self.play(FadeIn(predict_header()), run_time=1.66)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5

    def backdrop(self):
        return predict_world()


class S09Reveal(SpokenScene):
    def construct(self):
        carried, slots = lineage_carries()
        approaches = approach_routes()
        neutral = neutral_lane()
        for slot in slots:
            slot.set_fill(GREY, .41)
        self.add(carried, slots, approaches, neutral, predict_header(), predict_scope())
        self.at("daughter can usually")
        self.play(FadeOut(VGroup(slots[0], approaches[0], neutral)), run_time=.43)
        e = egg(-2.9, -1.57, .76)
        e.shell.set_fill(TEAL, .48)
        route = arrow(point(-2.9, -.19), point(-2.9, -.72))
        self.play(GrowArrow(route), FadeIn(e.shell), run_time=.86)
        self.play(TransformFromCopy(carried[5], e.contents[0]), FadeIn(e.nucleus), run_time=.83)
        child = person("offspring", -5.45, -1.57, w=2.05)
        next_arrow = arrow(point(-3.72, -1.57), point(-4.35, -1.57))
        self.play(FadeIn(child), GrowArrow(next_arrow), run_time=.7)
        self.play(TransformFromCopy(e.contents[0], child.badge),
                  child.frame.animate.set_fill(TEAL, .47).set_stroke(TEAL), run_time=.76)

        self.at("son can carry")
        self.play(Indicate(carried[6], color=TEAL, scale_factor=1.20),
                  carried[2].frame.animate.set_fill(TEAL, .72), run_time=1.22)
        self.at("his sperm usually")
        self.play(FadeOut(VGroup(slots[1], approaches[1])), run_time=.4)
        sp = sperm(2.9, -1.57, .78)
        short = Line(point(2.9, -.18), point(2.9, -.78),
                     color=TEAL, stroke_width=6)
        egg_name = label("egg", -2.9, -2.56, TEAL, 30)
        sp_name = label("sperm", 3.18, -2.56, GOLD, 30)
        sp_frame = board(2.94, 1.25, 3.21, -1.57, GOLD, .31)
        self.play(Create(short), FadeIn(sp_frame), run_time=.9)
        self.play(FadeIn(sp), FadeIn(sp_name), run_time=.85)
        self.play(FadeIn(egg_name), run_time=.48)

        self.at("children can therefore share")
        self.play(carried[1].frame.animate.set_fill(TEAL, .72),
                  *[Indicate(b, color=TEAL, scale_factor=1.16)
                    for b in (carried[5], carried[6])], run_time=1.35)
        self.at("only one sex continues")
        scope = boxed_label("Usual maternal pattern · exceptions occur", TEAL, size=31,
                            box=(9.25, .68), fill_opacity=.25).move_to(point(-.82, -3.25))
        self.play(ShowPassingFlash(route.copy().set_stroke(width=11), time_width=.7),
                  child.frame.animate.set_fill(TEAL, .73),
                  FadeIn(scope), run_time=1.68)
        self.finish()


class S10Compare(SpokenScene):
    def construct(self):
        panels, e, m, p, out, tag = comparison()
        self.at("Now compare the lanes")
        self.play(LaggedStart(Create(panels.left_frame), Create(panels.right_frame),
                              lag_ratio=.32), run_time=1.56)
        self.play(FadeIn(panels.left_head), FadeIn(e.shell), run_time=.92)
        self.add(schematic())

        self.at("Organel inheritance usually")
        guest = organelle(width=.58).move_to(point(-5.45, -.17))
        self.play(FadeIn(e.nucleus), FadeIn(guest), run_time=1.05)
        self.at("filters transmission")
        self.play(Transform(guest, e.contents[0], path_arc=-.33),
                  e.shell.animate.set_fill(TEAL, .46), run_time=1.66)
        self.play(FadeIn(e.contents[1:]), run_time=.68)

        self.at("Imprinting transmits both")
        self.play(FadeIn(panels.right_head), run_time=.58)
        self.play(FadeIn(m, shift=DOWN * .93), FadeIn(p, shift=DOWN * .93), run_time=1.8)
        self.at("filters expression by")
        self.play(FadeIn(tag), GrowArrow(out),
                  m[0].animate.set_fill(TEAL, .60), run_time=1.68)

        self.at("These mechanisms can")
        tr = boxed_label("Transmission", TEAL, size=33, box=(4.30, .61),
                         fill_opacity=.40).move_to(point(-3.3, 2.34))
        ex = boxed_label("Expression", GOLD, size=33, box=(4.30, .61),
                         fill_opacity=.39).move_to(point(3.3, 2.34))
        self.play(swap(panels.left_head, tr), run_time=1.08)
        self.play(swap(panels.right_head, ex), run_time=1.08)
        self.finish()


class S11Scope(SpokenScene):
    def construct(self):
        ledger = Ledger([
            ("allele identity", "which variant?", RED),
            ("chromosome location", "where is it?", GOLD),
            ("parental origin", "which parent?", TEAL),
        ], top_left=(-5.65, 2.83), title="inheritance bookkeeping",
            row_h=.86, key_w=4.05, width=7.15, size=32)
        self.add(board(12.45, 4.55, 0, 1.03, GREY, .24))
        self.at("Inheritance patterns depend")
        self.play(FadeIn(ledger), run_time=1.31)
        self.at("allele identity")
        self.play(ledger.reveal(0), run_time=1.13)
        self.at("chromosome location")
        self.play(ledger.reveal(1), run_time=1.18)
        self.at("and parental origin")
        self.play(ledger.reveal(2), run_time=1.03)
        self.at("parent of origin can decide")
        row_glow = board(7.35, .66, -2.23, .12, TEAL, .42)
        ledger.rows[2].set_z_index(1)
        self.play(FadeIn(row_glow), run_time=1.09)

        tr = boxed_label("transmission", TEAL, size=30,
                         fill_opacity=.36).move_to(point(4.55, .39))
        ex = boxed_label("expression", GOLD, size=30,
                         fill_opacity=.36).move_to(point(4.55, -.62))
        tr_route = arrow(point(1.60, .32), tr.get_left() + LEFT * .17, TEAL, 4)
        ex_route = arrow(point(1.60, .10), ex.get_left() + LEFT * .17, GOLD, 4)
        self.at("which DNA arrives")
        self.play(GrowArrow(tr_route), FadeIn(tr), run_time=1.48)
        self.at("which allele acts")
        self.play(GrowArrow(ex_route), FadeIn(ex), run_time=1.42)

        self.at("Most nuclear genes use")
        general = board(12.45, 1.69, 0, -2.44, GREY, .28)
        both = label("Most nuclear genes use both copies", -1.87, -2.44, TEXT, 31)
        self.play(FadeIn(general), run_time=.86)
        self.play(FadeIn(both), run_time=1.26)
        self.at("imprinting is a special case")
        sub = boxed_label("imprinted subset", GOLD, size=29).move_to(point(4.03, -2.44))
        self.play(FadeIn(sub), run_time=1.34)
        self.finish()


class S12Close(SpokenScene):
    def construct(self):
        carried, _ = lineage_carries()
        self.add(carried, schematic())
        self.at("a pedigree depends")
        self.play(Indicate(carried[4], color=TEAL, scale_factor=1.23), run_time=1.3)
        self.at("ask what is moving")
        panels, e, m, p, out, tag = comparison()
        self.play(FadeOut(carried), run_time=.36)
        self.play(FadeIn(panels.left_frame), FadeIn(e.shell), run_time=.54)
        self.play(Create(panels.right_frame), FadeIn(panels.left_head), run_time=.81)

        self.at("organelle DNA traveling")
        self.play(FadeIn(e.nucleus), run_time=.48)
        show_egg = lens(-3.3, -.17, 1.79)
        moving = organelle(width=.56).move_to(point(-5.48, .11))
        self.play(Create(show_egg), FadeIn(moving), run_time=.54)
        self.play(Transform(moving, e.contents[0], path_arc=-.29), FadeIn(e.contents[1:]), run_time=1.03)
        sent = label("transmitted", -3.3, -2.17, TEAL, 30)
        self.play(FadeOut(show_egg), FadeIn(sent), run_time=.59)

        self.at("both nuclear alleles present")
        self.play(FadeIn(panels.right_head), FadeIn(m, shift=DOWN * .74),
                  FadeIn(p, shift=DOWN * .74), run_time=1.14)
        show_mark = lens(tag.get_x(), tag.get_y(), .48)
        self.at("a parental mark")
        self.play(FadeIn(tag), Create(show_mark), run_time=.71)
        shown = label("expressed", 3.3, -2.17, GREEN, 30)
        self.play(GrowArrow(out), FadeIn(shown), run_time=1.08)
        self.finish()


class S13End(EndCard):
    LINE = "Parent of origin can decide which DNA arrives or which allele acts."
