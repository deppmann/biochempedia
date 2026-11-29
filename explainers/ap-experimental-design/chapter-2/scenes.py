"""Chapter 2 — Ruling Out the Dull Explanations.

Carried geometry: four-device bench at left, tracking/control panel at right.
White subjects; blue stretch; purple additive; orange completed divisions;
teal controls; gold predictions/replicates; green entry; red resting/damage.
All response heights are explicitly qualitative schematic glyphs, not data.
Time coordinates are computed from the chapter's 5, 8, 24 and 48 h anchors.
"""
from bp_style import *

WHITE = "#FFFFFF"
ORANGE = "#F29E4C"
PURPLE = "#B58AF2"
CX = 3.35
ABOUT_EARLY, ABOUT_SUSTAINED, CUTOFF, FOLLOWUP = 5, 8, 24, 48


def label(s, x, y, size=28, color=TEXT, font=FONT):
    return T(s, size=size, color=color, font=font, line_spacing=.8).move_to([x, y, 0])


def panel_border():
    return RoundedRectangle(width=6.35, height=6.75, corner_radius=.18,
                            stroke_color=WHITE, stroke_width=1.2,
                            stroke_opacity=.22).move_to([CX, 0, 0])


def heading(s, color=TEXT):
    return label(s, CX, 3.02, 30, color)


def box(lines, x=CX, y=0, w=5.85, h=1.35, color=TEXT, size=30):
    border = RoundedRectangle(width=w, height=h, corner_radius=.16,
                              stroke_color=color, stroke_width=2.2,
                              fill_color=color, fill_opacity=.055).move_to([x, y, 0])
    words = label(lines, x, y, size, color)
    return VGroup(border, words)


def cell(color=RED, radius=.23):
    outline = Circle(radius, color=WHITE, stroke_width=2.1,
                     fill_color=WHITE, fill_opacity=.035)
    tag = Dot(radius=radius*.47, color=color)
    return VGroup(outline, tag)


def daughters(radius=.27):
    g = VGroup()
    for dx in (-radius*1.16, radius*1.16):
        c = cell(ORANGE, radius).shift(RIGHT*dx)
        c.add(Circle(radius*1.17, color=ORANGE, stroke_width=3).shift(RIGHT*dx))
        g.add(c)
    return g


class Bench:
    """One grouped prop, reconstructed at the same coordinates in every scene."""
    def __init__(self, stage="measured", labels=True, active=None, ambient=True):
        self.devices, self.tags, self.arrows, self.drops = VGroup(), [], VGroup(), VGroup()
        self.positions = [(-4.65, 1.35), (-1.9, 1.35), (-4.65, -1.2), (-1.9, -1.2)]
        self.cells = []
        for i, (x, y) in enumerate(self.positions):
            frame = RoundedRectangle(width=2.28, height=1.76, corner_radius=.12,
                                     stroke_color=WHITE, stroke_width=2.3,
                                     fill_color=WHITE, fill_opacity=.025).move_to([x, y, 0])
            if i >= 2 and stage != "resting":
                frame.set_stroke(BLUE)
            clamps = VGroup(*[Rectangle(width=.19, height=.57, stroke_color=WHITE,
                                       fill_color=BG, fill_opacity=1, stroke_width=2)
                             .move_to([x+dx, y, 0]) for dx in (-1.14, 1.14)])
            cs = VGroup()
            tags = VGroup()
            green = i >= 2 and stage != "resting"  # both stretched arms copy DNA (lesson table)
            for j in range(6):
                c = cell(GREEN if green else RED, .205).move_to([x+(j%3-1)*.58, y+(.5-j//3)*.62, 0])
                cs.add(c)
                tags.add(c[1])
            if i == 3 and stage == "both":
                cs.remove(cs[-1], cs[-2])
                cs.add(daughters(.19).move_to([x+.28, y-.31, 0]))
            self.cells.append(cs)
            self.tags.append(tags)
            self.devices.add(VGroup(frame, clamps, cs))
            if i >= 2:
                for sign in (-1, 1):
                    self.arrows.add(Arrow([x+sign*.92, y-1.08, 0],
                                          [x+sign*1.31, y-1.08, 0], buff=0,
                                          color=BLUE, stroke_width=4,
                                          max_tip_length_to_length_ratio=.36))
            if i%2:
                # Purple lozenge/drop: schematic additive, never a molecular drawing.
                d = VGroup(Circle(.105, color=PURPLE, fill_opacity=1),
                           Triangle(color=PURPLE, fill_opacity=1).scale(.10).shift(UP*.10))
                self.drops.add(d.move_to([x+.87, y+.60, 0]))
        lens = VGroup(Ellipse(width=1.0, height=.22, color=WHITE, stroke_width=2),
                      Line([-.36, .1, 0], [-.36, .35, 0], color=WHITE),
                      Line([.36, .1, 0], [.36, .35, 0], color=WHITE)).move_to([-3.25, 3.48, 0])
        beam = Polygon([-3.7, 3.32, 0], [-2.8, 3.32, 0], [-.7, -2.25, 0], [-5.85, -2.25, 0],
                       stroke_width=0, fill_color=WHITE, fill_opacity=.025).set_z_index(-2)
        self.labels = VGroup(label("control\nmedium", -4.65, 2.91, 26, PURPLE),
                             label("chemical\nsignal", -1.9, 2.91, 26, PURPLE),
                             label("no stretch", -6.3, 1.35, 25, BLUE).rotate(PI/2),
                             label("stretch", -6.3, -1.2, 25, BLUE).rotate(PI/2))
        self.all = VGroup(beam, lens, self.devices)
        if stage != "resting":
            self.all.add(self.arrows)
        if labels:
            self.all.add(self.labels, self.drops)
        self.all.add(label("schematic", -3.4, -3.25, 26))
        self.spot = None
        if active is not None:
            self.spot = self.spotlight(active)
            self.all.add(self.spot)
            for i, d in enumerate(self.devices):
                if i != active:
                    d.set_stroke(opacity=.32)
                    for tag in self.tags[i]:
                        tag.ambient_strength = .32
                        tag.set_opacity(.32)
        if ambient:
            # Soft tag pulse: live-imaging ambience, no changing measurement/count.
            for i, tags in enumerate(self.tags):
                for tag in tags:
                    def pulse(m, dt, phase=i*.6):
                        m.pulse_t = getattr(m, "pulse_t", 0)+dt
                        m.set_opacity(getattr(m, "ambient_strength", 1)*(.82+.18*np.cos(.8*m.pulse_t+phase)))
                    tag.add_updater(pulse)

    def spotlight(self, i):
        x, y = self.positions[i]
        return RoundedRectangle(width=2.5, height=2.0, corner_radius=.16,
                                stroke_color=TEAL, stroke_width=4,
                                fill_opacity=0).move_to([x, y, 0])

    def green(self, i):
        return [t.animate.set_color(GREEN) for t in self.tags[i]]


def world(scene, stage="measured", active=None, labels=True):
    b = Bench(stage, labels=labels, active=active)
    scene.add(b.all, panel_border())
    return b


def entry_strip(y=1.8, completed=True):
    entry = cell(GREEN, .40).move_to([1.75, y+.35, 0])
    entry_label = label("DNA copying:\nentry", 1.75, y-.55, 28, GREEN)
    complete = daughters(.34).move_to([4.9, y+.35, 0]) if completed else cell(RED, .40).move_to([4.9, y+.35, 0])
    complete_label = label("completed division:\ntwo daughters", 4.85, y-.55, 24, ORANGE)
    line = Line([3.3, y+.0, 0], [3.3, y+.9, 0], color=WHITE, stroke_opacity=.25)
    return VGroup(entry, entry_label, complete, complete_label, line,
                  label("schematic", CX, y-1.28, 24))


def trace(kind, x0=.8, x1=6.0, y0=-1.5, height=1.0, end=CUTOFF):
    """Qualitative glyph; x is computed in hours, y is an unnumbered ordering.

    No measured y values are available. Vertices encode only the stated early
    bump, fade, or sustained response. They must never acquire a numeric y-axis.
    """
    if kind == "fade":
        ts = [0, ABOUT_EARLY, ABOUT_SUSTAINED, CUTOFF]
        ys = [0, .62, .39, .04]
    elif kind == "sustain":
        ts = [0, ABOUT_EARLY, ABOUT_SUSTAINED, CUTOFF]
        ys = [0, .34, .65, 1]
    else:  # entry still increasing at the filming cutoff
        ts = [0, ABOUT_EARLY, ABOUT_SUSTAINED, CUTOFF]
        ys = [0, .18, .18, 1]
    color = GREEN if kind == "entry" else ORANGE
    points = [[x0+(x1-x0)*t/end, y0+height*y, 0] for t, y in zip(ts, ys)]
    path = VMobject(color=color, stroke_width=5).set_points_as_corners(points)
    axis = Line([x0, y0, 0], [x1, y0, 0], color=WHITE, stroke_width=1.5, stroke_opacity=.45)
    return VGroup(axis, path)


def response_row(kind, y, title, copying):
    title_m = label(title, CX, y+1.1, 30)
    # Separate the green sentence from both the green bar and orange time glyph.
    h = .25 if kind == "fade" else .82
    bar = Rectangle(width=.55, height=h, stroke_color=GREEN, fill_color=GREEN,
                    fill_opacity=.7).move_to([1.0, y-.7+h/2, 0])
    sentence = "DNA copying: " + copying.split(":\n")[-1]
    bar_label = label(sentence, CX, y+.5, 24, GREEN)
    path = trace(kind, x0=2.0, x1=6.1, y0=y-.7, height=.9)
    time = label("about 5 h" if kind == "fade" else "significant after about 8 h",
                 4.0, y-1.05, 24, ORANGE)
    return VGroup(title_m, bar, bar_label, path, time)


def predict_parts():
    b = Bench("both", active=1)
    q = VGroup(heading("Predict", GOLD),
               box("Stretch + signal\n> stretch alone", y=1.48, color=GOLD, size=32, h=1.5),
               box("Is the signal-alone\nsheet needed?", y=-1.02, size=34, h=2.2))
    return b, q


def comparison_parts():
    return VGroup(heading("Completed divisions", ORANGE),
                  response_row("fade", 1.2, "signal alone", "DNA copying:\nno significant rise"),
                  response_row("sustain", -1.5, "stretch + signal", "DNA copying:\nabove stretch alone"),
                  label("schematic · qualitative summary", CX, -3.08, 24))


class S00Title(TitleCard):
    TITLE = "Ruling Out the Dull Explanations"
    LESSON = "Designing and Reading an Experiment"

    def construct(self):
        b = Bench("resting", labels=False)
        self.add(b.all)
        self.add(panel_border())
        title = label("Ruling Out the\nDull Explanations", CX, .25, 42, font=TITLE_FONT)
        lesson = label("Designing and Reading\nan Experiment", CX, 2.25, 26)
        rule = Line([CX-1.2, -1.5, 0], [CX+1.2, -1.5, 0], color=GOLD, stroke_width=4)
        self.play(FadeIn(title), FadeIn(lesson), GrowFromCenter(rule), run_time=.4)
        self.wait(1.0)
        self.play(FadeOut(VGroup(title, lesson, rule)), run_time=.6)



class S01Question(SpokenScene):
    def construct(self):
        b = world(self, "resting", labels=False)
        # The cells and pull arrows precede their explanation; the tag follows copying.
        self.at("Stretch cells")
        self.play(FadeIn(b.arrows),
                  b.devices[2][0].animate.set_stroke(BLUE),
                  b.devices[3][0].animate.set_stroke(BLUE),
                  b.cells[2].animate(rate_func=there_and_back).stretch(1.07, 0), run_time=.45)
        self.play(*b.green(2), *b.green(3), run_time=.8)
        fact = box("Stretch turns\ncells green.", y=1.55, size=38, h=1.8)
        self.at("their DNA")
        self.play(FadeIn(fact), run_time=.45)
        question = box("Does stretch make\nthem divide?", y=-.85, size=38, h=2.0)
        self.at("Does stretch")
        self.play(FadeIn(question), run_time=.45)
        self.at("Turning green")
        self.play(Indicate(b.devices[2], color=GREEN, scale_factor=1.03), run_time=.6)
        self.at("what you actually measured")
        self.play(question[0].animate.set_stroke(ORANGE, 3), run_time=.45)
        self.finish()


class S02Models(SpokenScene):
    def construct(self):
        b = world(self, "measured", labels=False)
        citation = label("Benham-Pyle et al.\neLife, 2016", CX, -2.85, 25)
        self.at("Blair Benham Pyle")
        self.play(FadeIn(citation), FadeIn(heading("Two proposed models", GOLD)), run_time=.5)
        a = box("Model A\nstretch alone → division", y=1.45, h=1.55, color=GOLD, size=29)
        bcard = box("Model B\nstretch + signal → division", y=-.65, h=1.55, color=GOLD, size=28)
        self.at("Model A")
        self.play(FadeIn(a), run_time=.5)
        self.at("Model B")
        self.play(FadeIn(bcard), run_time=.5)
        self.at("They crossed both factors")
        self.play(FadeIn(b.labels), FadeIn(b.drops), run_time=.7)
        self.at("two -by -two design")
        self.play(Indicate(b.devices, color=WHITE, scale_factor=1.015), run_time=.6)
        self.finish()


class S03Measure(SpokenScene):
    def construct(self):
        b = world(self)
        h = heading("Entry versus completion")
        strip = entry_strip()
        strip[0][1].set_color(RED)
        self.at("A neat grid")
        self.play(FadeIn(h), run_time=.4)
        self.at("These cells carry")
        tracked_one = cell(GREEN, .40).move_to(strip[2].get_center())
        self.play(FadeIn(strip[0]), FadeIn(tracked_one), Create(strip[4]), FadeIn(strip[5]), run_time=.55)
        rest = label("resting", 1.75, 1.15, 28, RED)
        self.at("red while resting")
        self.play(FadeIn(rest), run_time=.35)
        self.at("green once DNA")
        self.play(strip[0][1].animate.set_color(GREEN), ReplacementTransform(rest, strip[1]), run_time=.6)
        summary = box("green up", y=-.65, color=GREEN, h=1.05, size=32)
        self.at("Stretch and control medium")
        self.play(Indicate(b.devices[2], color=BLUE, scale_factor=1.025), run_time=.6)
        self.at("raised green cells clearly")
        self.play(FadeIn(summary), run_time=.45)
        tracked = box("divisions: no change", y=-2.12, color=ORANGE, h=1.05, size=30)
        self.at("live single -cell tracking")
        # Visible track from one cell to two daughters is a measurement example,
        # not a claim that the stretched arm's completed divisions increased.
        targets = [c.get_center().copy() for c in strip[2]]
        for c in strip[2]:
            c.move_to(tracked_one.get_center())
        self.play(FadeOut(tracked_one), FadeIn(strip[2]), run_time=.2)
        self.play(*[c.animate.move_to(pos) for c, pos in zip(strip[2], targets)], run_time=.75)
        self.play(FadeIn(strip[3]), run_time=.35)
        self.at("no rise in completed divisions")
        self.play(FadeIn(tracked), run_time=.5)
        self.finish()


class S04Both(SpokenScene):
    def construct(self):
        b = world(self)
        self.add(label("one resting epithelial cell line · static stretch", CX, 3.05, 22),
                 label("schematic · qualitative summary", CX, -3.08, 24))
        top = response_row("fade", 1.2, "signal alone", "DNA copying:\nno significant rise")
        bot = response_row("sustain", -1.5, "stretch + signal", "DNA copying:\nabove stretch alone")
        self.at("Now look")
        self.play(Create(b.spotlight(1)), run_time=.45)
        self.at("Signal alone")
        self.play(FadeIn(top[0]), GrowFromEdge(top[1], DOWN), run_time=.5)
        self.at("no significant rise")
        self.play(FadeIn(top[2]), run_time=.4)
        self.at("Its mitotic events")
        self.play(Create(top[3]), run_time=.8)
        self.at("about five hours")
        self.play(FadeIn(top[4]), run_time=.4)
        self.at("then faded")
        self.play(Indicate(top[3][1], color=ORANGE, scale_factor=1.025), run_time=.5)
        self.at("Stretch plus signal")
        self.play(FadeIn(bot[0]), GrowFromEdge(bot[1], DOWN), *b.green(3), run_time=.6)
        self.at("DNA copying further")
        self.play(FadeIn(bot[2]), run_time=.4)
        self.at("After an early rise")
        self.play(Create(bot[3]), run_time=.8)
        self.at("a sustained way")
        pair = daughters(.19).move_to([-1.62, -1.51, 0])
        old = VGroup(*list(b.cells[3])[-2:])
        self.play(FadeOut(old), FadeIn(pair), run_time=.55)
        self.at("significant after about eight hours")
        self.play(FadeIn(bot[4]), run_time=.5)
        self.finish()


class S05Idea(SpokenScene):
    def construct(self):
        b = world(self, "both")
        strip = entry_strip(y=1.7)
        self.add(strip, heading("The guiding idea"))
        a = box("Measure the outcome\nyou mean.", y=-.65, color=ORANGE, h=1.35, size=32)
        c = box("Each control rules out\none named rival.", y=-2.38, color=TEAL, h=1.35, size=30)
        self.at("Here is the guiding idea")
        self.play(Indicate(strip[2], color=ORANGE, scale_factor=1.05), run_time=.65)
        self.at("Measure the outcome")
        self.play(FadeIn(a), run_time=.5)
        self.at("make each control")
        self.play(Create(b.spotlight(0)), run_time=.45)
        self.at("one named rival explanation")
        self.play(FadeIn(c), run_time=.5)
        self.at("Every arm")
        self.play(Create(b.spotlight(1)), run_time=.5)
        self.finish()


class S06Question(SpokenScene):
    def construct(self):
        b, q = predict_parts()
        # Dim and spotlight only once the upper-right sheet is called out.
        b = Bench("both")
        self.add(b.all, panel_border())
        self.at("Stretch plus signal")
        self.play(FadeIn(q[0]), FadeIn(q[1]), run_time=.6)
        self.at("look at the upper right sheet")
        for i, tags in enumerate(b.tags):
            for tag in tags:
                tag.ambient_strength = 1 if i == 1 else .32
        self.play(Create(b.spotlight(1)),
                  *[d.animate.set_stroke(opacity=.32) for i, d in enumerate(b.devices) if i != 1], run_time=.65)
        self.at("Is the signal alone sheet needed")
        self.play(FadeIn(q[2]), run_time=.6)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        b, q = predict_parts()
        self.add(b.all, panel_border(), q)
        # Exact preceding question, deliberately still apart from soft tag pulses.
        # No countdown: the requested plain-Scene five-second thinking hold.
        self.wait(5)


class S08Reveal(SpokenScene):
    def construct(self):
        b, q = predict_parts()
        self.add(b.all, panel_border(), q)
        check = label("✓", -1.9, .06, 34, TEAL)
        job = box("Rules out:\nsignal acting alone", y=1.95, color=TEAL, size=30, h=1.45)
        self.at("Yes")
        self.play(FadeOut(q), FadeIn(check), run_time=.5)
        self.at("Without the signal -alone sheet")
        self.play(FadeIn(job), run_time=.6)
        a = trace("fade", y0=-.48, height=.85)
        an = label("signal alone · about 5 h", CX, .68, 27)
        c = trace("sustain", y0=-2.28, height=.85)
        cn = label("both · after about 8 h", CX, -1.18, 27)
        self.at("Seeing its early mitotic bump")
        self.play(FadeIn(an), Create(a), run_time=.65)
        self.at("sustained divisions needed")
        self.play(FadeIn(cn), Create(c), run_time=.7)
        self.add(label("schematic", CX, -3.0, 26))
        self.finish()


class S09Controls(SpokenScene):
    def construct(self):
        b = world(self, "both", active=1)
        head = heading("Give the control a job", TEAL)
        self.add(head)
        device = box("matched device", y=1.85, color=TEAL, h=.95)
        medium = box("matched medium", y=.55, color=TEAL, h=.95)
        microscope = box("same microscope", y=-.75, color=TEAL, h=.95)
        job = box("Rules out: handling,\nhardware, medium, imaging", y=.6, color=TEAL, h=2.05, size=28)
        self.at("A control does not simply")
        for i, tags in enumerate(b.tags):
            for tag in tags:
                tag.ambient_strength = 1 if i == 0 else .32
        self.play(Transform(b.spot, b.spotlight(0)), b.devices[0].animate.set_stroke(opacity=1),
                  b.devices[1].animate.set_stroke(opacity=.32), run_time=.7)
        self.at("Unstretched control sheets")
        self.play(FadeIn(device), run_time=.5)
        self.at("matched medium")
        self.play(FadeIn(medium), run_time=.5)
        self.at("same microscope")
        self.play(FadeIn(microscope), run_time=.5)
        self.at("That rules out")
        self.play(FadeOut(VGroup(device, medium, microscope)), run_time=.27)
        self.play(FadeIn(job), run_time=.34)
        self.at("Likewise")
        self.play(job.animate.move_to([CX, 1.7, 0]), run_time=.5)
        wells = VGroup()
        for x, s, col in [(1.85, "blocker +\nsolvent", PURPLE), (4.85, "solvent\nalone", TEAL)]:
            well = VGroup(Ellipse(width=1.7, height=.40, color=WHITE),
                          Arc(radius=.85, start_angle=PI, angle=PI, color=WHITE).stretch(.6, 1).shift(DOWN*.05),
                          Ellipse(width=1.35, height=.22, stroke_color=col, fill_color=col,
                                  fill_opacity=.38).shift(DOWN*.15)).move_to([x, -.5, 0])
            wells.add(VGroup(well, label(s, x, -1.55, 28, col)))
        self.at("a drug needs a solvent")
        self.play(FadeIn(wells), run_time=.65)
        self.at("a solvent -only group")
        self.play(FadeIn(box("Rules out: solvent effect", y=-2.65, color=TEAL, h=.85, size=28)), run_time=.5)
        self.finish()


class S10Positive(SpokenScene):
    def construct(self):
        b = world(self, "both", active=0)
        self.add(heading("DNA damage?"), label("schematic · positive control assay", CX, -3.18, 24))
        left = label("stretched\nsheet", 1.8, 1.85, 28)
        right = label("DNA-damaging\nchemical\n(other cells)", 4.9, 1.55, 25)
        base = Line([.8, -1.35, 0], [6.05, -1.35, 0], color=WHITE, stroke_width=2)
        low = Rectangle(width=.90, height=.42, stroke_color=RED, fill_color=RED,
                        fill_opacity=.72).move_to([1.8, -1.14, 0])
        high = Rectangle(width=.90, height=2.1, stroke_color=RED, fill_color=RED,
                         fill_opacity=.72).move_to([4.9, -.3, 0])
        positive = RoundedRectangle(width=2.8, height=3.8, corner_radius=.15,
                                    stroke_color=TEAL, stroke_width=3).move_to([4.9, .35, 0])
        marker = label("damage markers", CX, -1.91, 28, RED)
        self.at("could DNA damage")
        # Spotlight leaves the matched control and moves to the stretched sheet in question.
        for i, tags in enumerate(b.tags):
            for tag in tags:
                tag.ambient_strength = 1 if i == 2 else .32
        self.play(Transform(b.spot, b.spotlight(2)), b.devices[2].animate.set_stroke(opacity=1),
                  b.devices[0].animate.set_stroke(opacity=.32),
                  Create(base), FadeIn(left), FadeIn(marker), run_time=.65)
        self.at("Damage markers rose")
        self.play(GrowFromEdge(low, DOWN), run_time=.65)
        self.at("only slightly")
        self.play(FadeIn(label("slight rise", 1.8, -.55, 28, RED)), run_time=.5)
        self.at("In other cells")
        self.play(FadeIn(right), Create(positive), run_time=.6)
        self.at("a positive control")
        self.play(FadeIn(label("positive control", 4.9, 2.52, 25, TEAL)), run_time=.5)
        self.at("raised them far higher")
        self.play(GrowFromEdge(high, DOWN), run_time=.75)
        self.at("So the assay could detect damage")
        self.play(FadeIn(box("Rules out: broken assay", y=-2.55, h=.7, size=28, color=TEAL)), run_time=.5)
        self.finish()


class S11Cer(SpokenScene):
    def construct(self):
        b = world(self, "both")
        self.add(heading("Argument · schematic"))
        claim = box("Claim\nboth inputs act together", y=1.75, h=1.3, size=29)
        evidence = box("Evidence\nsustained divisions with both", y=.15, h=1.3, color=ORANGE, size=28)
        reasoning = box("Reasoning\nmitosis is regulated past entry", y=-1.45, h=1.3, size=28)
        self.at("Now turn controlled data")
        self.play(Create(b.spotlight(3)), run_time=.6)
        self.at("Claim")
        self.play(FadeIn(claim), run_time=.6)
        self.at("Evidence")
        self.play(FadeIn(evidence), run_time=.6)
        self.at("Reasoning")
        self.play(FadeIn(reasoning), run_time=.6)
        strip = VGroup(cell(GREEN, .19), Arrow(LEFT*.1, RIGHT*.5, buff=0, color=ORANGE), daughters(.16))
        strip.arrange(RIGHT, buff=.2).move_to([CX, -2.65, 0])
        self.at("beyond DNA copying")
        self.play(FadeIn(strip), run_time=.6)
        pred_border = RoundedRectangle(width=5.85, height=2.25, corner_radius=.16,
                                       stroke_color=GOLD, stroke_width=2.2,
                                       fill_color=GOLD, fill_opacity=.055).move_to([CX, -1.95, 0])
        pred_bar = Rectangle(width=.55, height=.7, stroke_color=ORANGE,
                             fill_color=ORANGE, fill_opacity=.7).move_to([5.05, -1.95, 0])
        pred = VGroup(pred_border, label("Prediction", CX, -1.12, 28, GOLD),
                      label("block signal", 1.85, -1.85, 28, PURPLE),
                      Arrow([3.0, -1.85, 0], [3.9, -1.85, 0], color=ORANGE, buff=0),
                      label("divisions", 5.05, -1.4, 24, ORANGE), pred_bar,
                      DashedLine([4.4, -2.3, 0], [5.7, -2.3, 0], color=ORANGE, dash_length=.1),
                      label("back toward stretch alone", CX, -2.72, 26, ORANGE))
        self.at("Prediction")
        self.play(FadeOut(reasoning), FadeOut(strip), run_time=.2)
        self.play(FadeIn(pred), run_time=.27)
        self.at("blocking the signal")
        crossed = Cross(b.drops[1], stroke_color=PURPLE, stroke_width=4, scale_factor=1.4)
        crossed.layout_ok = "covered"
        self.play(Create(crossed), run_time=.5)
        self.at("back toward the stretch -alone level")
        lower_bar = Rectangle(width=.55, height=.18, stroke_color=ORANGE,
                              fill_color=ORANGE, fill_opacity=.7).move_to([5.05, -2.21, 0])
        self.play(Transform(pred_bar, lower_bar), run_time=.7)
        self.finish()


class S12Next(SpokenScene):
    def construct(self):
        b = world(self, "both")
        head = heading("What happens later?")
        self.add(head, label("schematic", CX, -3.1, 26))
        # Full-width 24 h window first; follow-up visibly resizes it to 48 h.
        x0, x1, y0 = .8, 6.0, -.55
        curve = trace("entry", x0=x0, x1=x1, y0=y0, height=2.15)
        time_labels = VGroup(*[label(s, x0+(x1-x0)*t/CUTOFF, y0-.5, 26)
                              for t, s in [(0, "0 h"), (ABOUT_SUSTAINED, "8 h"), (CUTOFF, "24 h")]])
        stop = DashedLine([x1, y0, 0], [x1, 1.95, 0], color=TEXT, dash_length=.12)
        entry_title = label("DNA-copying cells", CX, 2.3, 30, GREEN)
        scrub = Dot(radius=.075, color=TEXT).move_to([x0, y0, 0])
        self.at("Every experiment")
        self.play(FadeIn(entry_title), Create(curve[0]), FadeIn(time_labels), FadeIn(scrub), run_time=.65)
        self.at("Green cells kept rising")
        self.play(Create(curve[1]), run_time=1.1)
        self.at("about eight hours")
        self.play(scrub.animate.move_to([x0+(x1-x0)*ABOUT_SUSTAINED/CUTOFF, y0, 0]), run_time=.5)
        self.at("filming stopped at 24 hours")
        self.play(scrub.animate.move_to([x1, y0, 0]), Create(stop), run_time=.65)
        caveat = box("n = 2–3 tracking runs", y=-2.1, color=GOLD, size=29, h=.9)
        self.at("Tracking also used only two or three")
        self.play(FadeIn(caveat), run_time=.65)
        self.at("Stretched cells might divide later")
        self.play(Indicate(stop, color=GOLD, scale_factor=1.03), run_time=.6)
        newcurve = trace("entry", x0=x0, x1=x1, y0=y0, height=2.15, end=FOLLOWUP)
        tx = x0+(x1-x0)*CUTOFF/FOLLOWUP
        newlabels = VGroup(*[label(s, x0+(x1-x0)*t/FOLLOWUP, y0-.5, 26)
                             for t, s in [(0, "0 h"), (CUTOFF, "24 h"), (FOLLOWUP, "48 h")]])
        extension = DashedLine([tx, y0, 0], [x1, y0, 0], color=GOLD, stroke_width=4, dash_length=.15)
        # Dashed time extension has no predicted response curve beyond observation.
        follow = box("Follow-up: 48 h\nmatched unstretched control", y=-2.08, color=TEAL, h=1.35, size=28)
        self.at("A follow -up film")
        self.play(Transform(curve, newcurve), Transform(time_labels, newlabels),
                  stop.animate.shift(LEFT*(x1-tx)), scrub.animate.move_to([tx, y0, 0]),
                  FadeOut(caveat), run_time=.7)
        self.at("matched unstretched sheets")
        self.play(Create(extension), FadeIn(follow), Create(b.spotlight(0)), run_time=.65)
        self.finish()


class S13Recap(SpokenScene):
    def construct(self):
        world(self, "both")
        strip = entry_strip(y=1.8)
        self.add(heading("Two habits"), strip)
        jobs = VGroup(*[box(s, y=y, color=TEAL, h=.82, size=28) for s, y in
                        [("matched device", -.5), ("signal alone", -1.58), ("positive control", -2.66)]])
        self.at("So judge every study")
        self.play(Indicate(strip[2], color=ORANGE, scale_factor=1.04), run_time=.65)
        self.at("measurement answers the question")
        self.play(strip[3].animate.set_color(ORANGE), run_time=.5)
        self.at("which rival explanation")
        self.play(FadeIn(jobs), run_time=.65)
        self.finish()


class S14End(EndCard):
    LINE = "Measure the outcome you mean, and give every control a job."
