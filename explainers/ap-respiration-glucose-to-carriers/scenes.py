"""Follow the Carbons — chapter 1.

House label/stamp idioms follow ap-chi-square/scenes.py. There are no data
curves in this chapter: the circle is a schematic traffic roundabout, never
a molecule. Bead bars are counting devices, never molecular geometry.
All count displays are derived from the per-glucose stoichiometry below.
The shared colour map is already recorded in CHAPTERS.md.
"""
from bp_style import *

config.background_color = "#101522"
BG = "#101522"
CARBON = WHITE
# Order: CO2, direct ATP, NADH, FADH2. Values are per input glucose.
GLY = (0, 4 - 2, 2, 0)
OX = (2, 0, 2, 0)
KREBS = (2 * 2, 2 * 1, 2 * 3, 2 * 1)
AFTER_OX = tuple(a + b for a, b in zip(GLY, OX))
TOTAL = tuple(a + b for a, b in zip(AFTER_OX, KREBS))
NAMES = ("CO₂", "Direct ATP", "NADH", "FADH₂")
COLORS = (RED, GOLD, TEAL, PURPLE)
ROW_Y = (1.65, .85, .05, -.75)
CYTO_X, MATRIX_X = -4.65, -.60


def label(s, x, y, size=28, color=TEXT, mono=False):
    # Review fix: default line spacing let subscripts and descenders touch the next line.
    kw = {"line_spacing": .55} if "\n" in s else {}
    return (M(s, size, color, **kw) if mono else T(s, size, color, **kw)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    box = RoundedRectangle(width=t.width + .34, height=t.height + .26,
                           corner_radius=.12, stroke_color=color,
                           stroke_width=2, fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def heading(s):
    return label(s, -2.15, 3.35, 34)


def foot(s, color=TEXT, size=26):
    return label(s, -2.15, -3.43, size, color)


def beads(n, x, y, color=CARBON, spacing=.45):
    # A straight tally bar; deliberately no bonds or atom geometry.
    return VGroup(*[Circle(radius=.175, stroke_color=color, stroke_width=2.5,
                          fill_color=color, fill_opacity=.94)
                   .move_to([x + (i - (n - 1) / 2) * spacing, y, 0])
                   for i in range(n)])


def fuel(kind="pyruvate", inside=False):
    if kind == "glucose":
        return beads(6, CYTO_X, .65)
    x = MATRIX_X if inside else CYTO_X
    n = 2 if kind == "acetyl" else 3
    return VGroup(beads(n, x, .65), beads(n, x, -.65))


def fuel_name(kind="pyruvate", inside=False):
    x = MATRIX_X if inside else CYTO_X
    if kind == "glucose":
        return label("glucose\n(6 C)", x, -.18, 28, CARBON)
    if kind == "acetyl":
        return label("2 acetyl groups\n(2 C each)", x, 0 if inside else -1.55, 26, CARBON)
    return label("2 pyruvate\n(3 C each)", x, -1.5, 26, CARBON)


def token(s, x, y, color=GOLD, loaded=True):
    text = label(s, x, y, 24, TEXT if loaded else color)
    box = RoundedRectangle(width=max(.82, text.width + .22), height=.50,
                           corner_radius=.10, stroke_color=color, stroke_width=2.4,
                           fill_color=interpolate_color(ManimColor(BG), ManimColor(color), .30) if loaded else BG,
                           fill_opacity=1).move_to(text)
    return VGroup(box, text)


class Cell:
    """Fixed large cell and mitochondrion; foreground labels remain full size."""
    def __init__(self, labels=True, alive=True):
        self.cell = RoundedRectangle(width=8.7, height=5.8, corner_radius=.72,
                                     stroke_color=GREY, stroke_width=2,
                                     fill_color=BLUE, fill_opacity=.035).move_to([-2.15, -.2, 0])
        self.outer = RoundedRectangle(width=5.10, height=4.45, corner_radius=.65,
                                      stroke_color=TEXT, stroke_width=2.5,
                                      fill_color=TEAL, fill_opacity=.045).move_to([MATRIX_X, -.15, 0])
        # Folded membrane is a compartment outline, with clear central space.
        pts = [(-2.91, 1.40), (-2.91, -1.65), (-2.58, -1.92)]
        for x in (-2.18, -1.28, -.38, .52):
            pts.extend([(x-.25, -1.92), (x-.25, -1.58),
                        (x+.12, -1.58), (x+.12, -1.92)])
        pts.extend([(1.36, -1.92), (1.69, -1.65), (1.69, 1.40),
                    (1.36, 1.73), (-2.58, 1.73), (-2.91, 1.40)])
        self.inner = VMobject(stroke_color=TEAL, stroke_width=3).set_points_as_corners(
            [[x, y, 0] for x, y in pts])
        self.shapes = VGroup(self.cell, self.outer, self.inner)
        # These outlines intentionally contain all foreground objects.
        for m in self.shapes:
            m.layout_ok = {"outside", "box_overlap", "overflow"}
        self.labels = VGroup(label("cytosol", CYTO_X, 2.02, 28),
                             label("mitochondrion", MATRIX_X, 2.43, 28),
                             label("matrix", MATRIX_X, 1.38, 26),
                             label("inner membrane", MATRIX_X, -2.65, 24))
        self.leader = Line([MATRIX_X, -2.4, 0], [MATRIX_X, -2.13, 0], color=TEAL, stroke_width=2)
        self.tag = label("schematic", -5.56, -2.72, 22)
        self.motes = VGroup(*[Dot(radius=.022, color=TEAL).set_opacity(.3)
                              .move_to([-6.1 + (i % 3)*.87, -2.35 + (i//3)*1.18, 0])
                              for i in range(12)])
        if alive:
            for i, m in enumerate(self.motes):
                origin = m.get_center().copy()
                m.phase = i*.71
                m.age = 0
                def drift(o, dt, origin=origin):
                    o.age += dt
                    o.move_to(origin + np.array([.045*np.sin(o.age*.4 + o.phase),
                                                .055*np.sin(o.age*.3 + o.phase), 0]))
                m.add_updater(drift)
        self.all = VGroup(self.shapes, self.motes, self.tag)
        if labels:
            self.all.add(self.labels, self.leader)


class Ledger:
    def __init__(self, values=(0, 0, 0, 0), progress=False):
        self.box = RoundedRectangle(width=3.95, height=4.80, corner_radius=.2,
                                    stroke_color=GREY, stroke_width=1.8,
                                    fill_color=BG, fill_opacity=1).move_to([4.58, .60, 0])
        self.header = label("Metabolic Ledger", 4.58, 2.53, 28)
        self.rule = Line([2.9, 2.16, 0], [6.25, 2.16, 0], color=GREY, stroke_width=1)
        self.names = VGroup()
        self.nums = VGroup()
        self.progress = VGroup()
        sequences = ("0 → 2 → 6", "2 → 4", "2 → 4 → 10", "0 → 2")
        for i, (name, color, y, value) in enumerate(zip(NAMES, COLORS, ROW_Y, values)):
            self.names.add(label(name, 4.0, y, 27, color))
            self.nums.add(label(str(value), 5.95, y, 36, color, True))
            if progress:
                self.progress.add(label(sequences[i], 4.58, y-.42, 22, color))
        self.note = label("computed per glucose", 4.58, -1.53, 22)
        self.all = VGroup(self.box, self.header, self.rule, self.names, self.nums,
                          self.progress, self.note)

    def change(self, scene, index, value, duration=.45):
        scene.play(Transform(self.nums[index], label(str(value), 5.95, ROW_Y[index],
                                                   36, COLORS[index], True)), run_time=duration)

    def history(self, scene):
        target = Ledger(TOTAL, True)
        scene.play(FadeIn(target.progress), run_time=.4)
        self.progress = target.progress


def setup_scene(scene, title, values=GLY, kind="pyruvate", inside=False, progress=False):
    c, l = Cell(), Ledger(values, progress)
    h, f, n = heading(title), fuel(kind, inside), fuel_name(kind, inside)
    scene.add(c.all, l.all, h, f, n)
    return c, l, h, f, n


def prediction():
    c, l = Cell(alive=False), Ledger(("?", GLY[1], GLY[2], GLY[3]))
    h, f, n = heading("Glycolysis is complete"), fuel(), fuel_name()
    q = label("Predict:\nHow many carbons left\nas CO₂ in glycolysis?", 4.58, -2.68, 28)
    return c, l, h, f, n, q


def road(y=-.12, radius=1.23):
    ring = Circle(radius=radius, stroke_color=GREY, stroke_width=8).move_to([MATRIX_X, y, 0])
    # A traffic arrow, separate from the carbon tally bar.
    tip = Triangle(color=TEXT, fill_opacity=1, stroke_width=0).scale(.11).rotate(-PI/2)
    tip.move_to([MATRIX_X, y + radius, 0])
    return VGroup(ring, tip)


def gas_cloud(x, y):
    # Review fix: six separate CO₂ dots, loosely scattered, so they never read as a glucose-like bar.
    offsets = ((-.55, .28), (.02, .42), (.55, .22), (-.38, -.22), (.18, -.12), (.62, -.34))
    return VGroup(*[Circle(radius=.16, stroke_color=RED, stroke_width=2.5, fill_color=RED,
                           fill_opacity=.94).move_to([x + dx, y + dy, 0]) for dx, dy in offsets])


def cycle_frame():
    c, l = Cell(), Ledger(AFTER_OX)
    h = heading("Krebs cycle · matrix")
    r, four, second = road(), beads(4, MATRIX_X, -1.1), beads(2, MATRIX_X, .55)
    note = foot("Exiting carbons differ from the arriving pair.", size=24)
    return c, l, h, r, four, second, note


def queue():
    # Twelve counted badges; their group label gives the carrier identities.
    group = VGroup()
    for i in range(TOTAL[2] + TOTAL[3]):
        j = i if i < 10 else i-10
        x, y = (-2.25+(j%5)*.65, -.42-(j//5)*.65) if i < 10 else (1.05, -.42-j*.65)
        color = TEAL if i < 10 else PURPLE
        group.add(RoundedRectangle(width=.45, height=.34, corner_radius=.07,
                                   stroke_color=color, stroke_width=2,
                                   fill_color=color, fill_opacity=.65).move_to([x, y, 0]))
    name = label("10 NADH + 2 FADH₂", MATRIX_X, .10, 26)
    return VGroup(group, name)


class S00Title(TitleCard):
    TITLE = "Follow the Carbons"
    LESSON = "Respiration: From Glucose to Carriers"

    def construct(self):
        c = Cell(labels=False)
        r = road().set_stroke(opacity=.25)
        r[1].set_fill(opacity=.25)
        c.shapes.set_stroke(opacity=.28)
        self.add(c.all, r)
        title = stamp(self.TITLE, -2.15, .35, size=48)
        # This opaque title card deliberately overlays the dim cell backdrop.
        title.layout_ok = "straddle"
        lesson = label("Respiration:\nFrom Glucose to Carriers", 4.58, .35, 26)
        self.play(FadeIn(title), FadeIn(lesson), run_time=.45)
        self.play(c.inner.animate.set_stroke(opacity=.6), Rotate(r, -.12), run_time=.9)
        self.play(FadeOut(title), FadeOut(lesson), run_time=.45)
        self.wait(.2)


class S01Question(SpokenScene):
    def construct(self):
        c = Cell(labels=False)
        g = fuel("glucose").shift(LEFT*1.15)
        self.add(c.all, g)
        self.at("You breathe out")
        self.play(g.animate.shift(RIGHT*1.15), run_time=1.3)
        plume = VGroup(*[Dot([-.8+i*.42, 2.55+(i%2)*.15, 0], radius=.08,
                            color=RED).set_opacity(.6) for i in range(3)])
        self.play(FadeIn(plume), FadeIn(label("CO₂ ?", -.4, 3.05, 30, RED)), run_time=.4)
        self.at("atoms are rearranged")
        tag = foot("Matter is rearranged, never lost.")
        self.play(FadeIn(tag), run_time=.45)
        self.at("Where in your cells")
        q = label("Where do\nfood’s carbons\nleave?", 4.58, .45, 36)
        self.play(FadeIn(q), run_time=.45)
        self.finish()


class S02Scope(SpokenScene):
    def construct(self):
        c = Cell(labels=False)
        g = fuel("glucose")
        self.add(c.all, g, heading("Follow one glucose"))
        self.at("Follow one glucose")
        n = fuel_name("glucose")
        self.play(FadeIn(n), run_time=.45)
        self.at("in a eukaryotic cell")
        self.play(FadeIn(c.labels), FadeIn(c.leader), run_time=.6)
        scope = foot("Eukaryotic cell with O₂ · per glucose", size=24)
        self.play(FadeIn(scope), run_time=.4)
        self.at("Plants respire")
        inset = stamp("Plants respire\nday and night", 4.58, .8, size=28)
        self.play(FadeIn(inset), run_time=.4)
        self.at("and prokaryotes")
        self.play(Transform(inset, stamp("Prokaryotes respire\nwithout mitochondria", 4.58, .8, size=26)), run_time=.45)
        self.at("Here coordinated enzymes")
        self.play(FadeOut(inset), run_time=.3)
        l = Ledger()
        self.play(FadeIn(l.all), run_time=.55)
        self.at("They rebuild")
        self.play(Indicate(l.names[1], color=GOLD, scale_factor=1.04), run_time=.55)
        self.at("and load electron carriers")
        self.play(Indicate(VGroup(l.names[2], l.names[3]), color=TEAL, scale_factor=1.04), run_time=.65)
        self.finish()


class S03GlycolysisSplit(SpokenScene):
    def construct(self):
        c, l, h, g, n = setup_scene(self, "Glycolysis · cytosol", (0, 0, 0, 0), "glucose")
        self.at("Stage 1 is glycolysis")
        self.play(Indicate(c.labels[0], color=TEXT, scale_factor=1.06), run_time=.6)
        self.at("It needs no mitochondrion")
        no = stamp("no O₂ needed", CYTO_X, -1.72, GREEN, 24)
        self.play(FadeIn(no), run_time=.45)
        self.at("Bacteria and mature")
        inset = foot("Bacteria & red blood cells run glycolysis.", size=25)
        self.play(FadeIn(inset), run_time=.45)
        self.at("Enzymes split")
        targets = fuel()
        self.play(FadeOut(n), FadeOut(no), run_time=.25)
        self.play(*[g[i].animate.move_to(targets[i//3][i%3]) for i in range(6)], run_time=1.05)
        self.at("called pyruvate")
        self.play(FadeIn(fuel_name()), run_time=.4)
        self.finish()


class S04GlycolysisEnergy(SpokenScene):
    def construct(self):
        c, l, h, f, n = setup_scene(self, "Glycolysis loads energy", (0, 0, 0, 0))
        n.move_to([CYTO_X, 1.30, 0])
        c.tag.move_to([-2.15, -3.43, 0])
        spend = VGroup(*[token("ATP", x, -2.18) for x in (-5.15, -4.15)])
        self.add(spend)
        self.at("Glycolysis spends")
        self.play(spend.animate.shift(UP*.2).set_opacity(.3), run_time=.7)
        spendnote = label("−2 ATP", CYTO_X, -2.78, 26, GOLD)
        self.play(FadeIn(spendnote), run_time=.3)
        self.at("and makes more later")
        made = VGroup(*[token("ATP", -5.2+(i%2)*1.1, -1.5-(i//2)*.65) for i in range(4)])
        rebuild = label("ADP + Pᵢ", CYTO_X, -1.8, 26, GOLD)
        self.play(FadeOut(spend), FadeOut(spendnote), FadeIn(rebuild), run_time=.3)
        self.play(ReplacementTransform(rebuild, made), run_time=.45)
        note = label("+4 ATP", CYTO_X, -2.78, 26, GOLD)
        self.play(FadeIn(note), run_time=.3)
        self.at("That leaves a small net gain")
        self.play(FadeOut(VGroup(*made[:2])), run_time=.45)
        self.play(Transform(note, label("net +2 ATP", CYTO_X, -2.78, 26, GOLD)), run_time=.35)
        self.play(VGroup(*made[2:]).animate.move_to([4.6, .85, 0]).set_opacity(0), run_time=.7)
        self.remove(made)
        l.change(self, 1, GLY[1])
        self.at("At the same time")
        self.play(FadeOut(note), run_time=.25)
        empties = VGroup(token("NAD⁺", -5.25, -2.18, TEAL, False),
                         token("NAD⁺", -4.05, -2.18, TEAL, False))
        self.play(FadeIn(empties), run_time=.45)
        self.at("oxidation loads")
        electrons = VGroup(*[Dot([x, -1.72, 0], radius=.055, color=TEAL) for x in (-5.25, -4.05)])
        self.play(FadeIn(electrons), run_time=.2)
        self.play(*[e.animate.shift(DOWN*.46) for e in electrons], run_time=.5)
        self.play(FadeOut(electrons), Transform(empties, VGroup(token("NADH", -5.25, -2.18, TEAL),
                                                              token("NADH", -4.05, -2.18, TEAL))), run_time=.45)
        self.at("into NADH")
        self.play(empties.animate.move_to([4.5, .05, 0]).set_opacity(0), run_time=.55)
        self.remove(empties)
        l.change(self, 2, GLY[2])
        self.finish()


class S05Question(SpokenScene):
    def construct(self):
        c, l, h, f, n, q = prediction()
        self.add(c.all, l.all, h, f, n)
        self.at("Glycolysis is now complete")
        self.play(Indicate(f, color=CARBON, scale_factor=1.025), run_time=.65)
        self.at("pause and check the carbons")
        self.play(Indicate(l.nums[0], color=RED, scale_factor=1.10), run_time=.5)
        self.at("How many carbons")
        self.play(FadeIn(q), run_time=.45)
        self.finish()


class S06Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        c, l, h, f, n, q = prediction()
        self.add(c.all, l.all, h, f, n, q)
        # The preceding frame, held for five seconds; a countdown ring keeps it from being a dead frame.
        clock = Circle(radius=.34, color=TEAL, stroke_width=6).move_to([-6.25, 3.45, 0]).rotate(PI/2)
        self.add(clock)
        self.play(Uncreate(clock), run_time=5, rate_func=linear)


class S07Reveal(SpokenScene):
    def construct(self):
        c, l, h, f, n, q = prediction()
        self.add(c.all, l.all, h, f, n, q)
        self.at("None")
        self.play(FadeOut(q), run_time=.25)
        l.change(self, 0, GLY[0])
        answer = label("0 CO₂\nin glycolysis", 4.58, -2.6, 32, RED)
        self.play(FadeIn(answer), run_time=.4)
        self.at("Count the beads")
        self.play(LaggedStart(*[Indicate(b, color=CARBON, scale_factor=1.25)
                                for bar in f for b in bar], lag_ratio=.30), run_time=1.8)
        self.at("Every carbon that entered")
        remain = foot("3 C + 3 C = 6 C remain", size=30)
        self.play(FadeIn(remain), run_time=.5)
        self.at("Glycolysis releases no carbon dioxide")
        self.play(Indicate(answer, color=RED, scale_factor=1.04), run_time=.65)
        self.finish()


class S08PyruvateOx(SpokenScene):
    def construct(self):
        c, l, h, f, n = setup_scene(self, "Into the mitochondrial matrix")
        self.at("With oxygen present")
        self.wait(.35)
        self.at("both pyruvates cross")
        target = fuel(inside=True)
        self.play(FadeOut(n), *[b.animate.move_to(t) for b, t in zip(f, target)], run_time=1.25)
        self.at("There pyruvate oxidation")
        self.play(Transform(h, heading("Pyruvate oxidation · matrix")), run_time=.45)
        self.at("trims one carbon")
        departing = VGroup(f[0][2], f[1][2])
        self.play(*[b.animate.set_color(RED).move_to([.95, .65-i*.8, 0])
                    for i, b in enumerate(departing)], run_time=.65)
        co = label("2 CO₂", .95, -1.05, 26, RED)
        self.play(FadeIn(co), run_time=.35)
        self.play(departing.animate.move_to([4.58, 1.65, 0]).set_opacity(0), FadeOut(co), run_time=.65)
        self.remove(departing)
        l.change(self, 0, AFTER_OX[0])
        remain = VGroup(VGroup(f[0][0], f[0][1]), VGroup(f[1][0], f[1][1]))
        target = fuel("acetyl", True)
        self.play(*[b.animate.move_to(t) for b, t in zip(remain, target)], run_time=.4)
        self.play(FadeIn(fuel_name("acetyl", True)), run_time=.4)
        self.at("Each trim loads")
        carriers = VGroup(token("NAD⁺", -1.4, -1.25, TEAL, False),
                          token("NAD⁺", .2, -1.25, TEAL, False))
        self.play(FadeIn(carriers), run_time=.35)
        self.play(Transform(carriers, VGroup(token("NADH", -1.4, -1.25, TEAL),
                                             token("NADH", .2, -1.25, TEAL))), run_time=.45)
        self.play(carriers.animate.move_to([4.58, .05, 0]).set_opacity(0), run_time=.5)
        self.remove(carriers)
        l.change(self, 2, AFTER_OX[2], .3)
        self.at("with no direct")
        self.play(FadeIn(foot("+0 direct ATP", GOLD, 28)), run_time=.4)
        self.finish()


class S09KrebsLoop(SpokenScene):
    def construct(self):
        c, l, h, f, n = setup_scene(self, "A roundabout in the matrix", AFTER_OX, "acetyl", True)
        self.at("Next each")
        self.play(FadeOut(n), run_time=.3)
        r = road()
        self.play(FadeIn(r), run_time=.5)
        self.at("a roundabout in the matrix")
        # First incoming pair moves onto the upper arc; second waits above it.
        self.play(f[0].animate.move_to([MATRIX_X, .55, 0]),
                  f[1].animate.move_to([1.0, 1.1, 0]), run_time=.6)
        partner = beads(4, MATRIX_X, -1.1)
        self.play(FadeIn(partner), run_time=.45)
        self.at("It joins a four -carbon molecule")
        six = beads(6, MATRIX_X, -.65)
        self.play(*[b.animate.move_to(t) for b, t in zip(partner, six[:4])],
                  *[b.animate.move_to(t) for b, t in zip(f[0], six[4:])], run_time=.8)
        self.at("and two carbons leave")
        leaving = VGroup(partner[0], partner[1])
        # Review fix: exit point clear of the waiting acetyl pair and the ring; label beside the dots.
        self.play(leaving.animate.set_color(RED).move_to([1.1, .2, 0]), run_time=.6)
        co = label("2 CO₂", 1.12, .64, 26, RED)
        self.play(FadeIn(co), run_time=.3)
        self.wait(.5)
        self.play(leaving.animate.shift(RIGHT*.35).set_opacity(0), FadeOut(co), run_time=.6)
        self.remove(leaving)
        self.at("The four -carbon partner")
        rebuilt = VGroup(partner[2], partner[3], *f[0])
        target = beads(4, MATRIX_X, -1.1)
        self.play(*[b.animate.move_to(t) for b, t in zip(rebuilt, target)], run_time=.65)
        self.play(Transform(h, heading("Krebs cycle · matrix")),
                  f[1].animate.move_to([MATRIX_X, .55, 0]), run_time=.4)
        self.play(FadeIn(foot("Exiting carbons differ from the arriving pair.", size=24)), run_time=.4)
        self.finish()


class S10KrebsCarriers(SpokenScene):
    def construct(self):
        c, l, h, r, four, second, note = cycle_frame()
        self.add(c.all, l.all, h, r, four, second, note)
        self.at("One glucose supplies")
        # Review fix: "×2 turns" was parked in the cytosol; it now joins the matrix heading.
        self.play(Transform(h, heading("Krebs cycle · matrix · ×2 turns")), run_time=.4)
        self.at("so the loop turns twice")
        track = Circle(radius=.67).rotate(PI/2).move_to([MATRIX_X, -.12, 0])
        self.play(MoveAlongPath(second, track), run_time=1.0)
        self.play(FadeOut(second), run_time=.25)
        self.at("Together the two turns")
        gas = beads(KREBS[0], MATRIX_X, .55, RED)
        self.play(FadeIn(gas), run_time=.45)
        self.play(gas.animate.move_to([4.58, 1.65, 0]).set_opacity(0), run_time=.8)
        self.remove(gas)
        l.change(self, 0, TOTAL[0])
        self.at("They make only a little")
        atps = VGroup(token("ATP", MATRIX_X, .6), token("ATP", MATRIX_X, -.15))
        self.play(FadeIn(atps), run_time=.4)
        self.play(atps.animate.move_to([4.58, .85, 0]).set_opacity(0), run_time=.55)
        self.remove(atps)
        l.change(self, 1, TOTAL[1], .35)
        self.at("Their real output")
        outputs = VGroup(token("6 NADH", MATRIX_X, .6, TEAL), token("2 FAD", MATRIX_X, -.15, PURPLE, False))
        self.play(FadeIn(outputs), run_time=.4)
        self.play(Transform(outputs[1], token("2 FADH₂", MATRIX_X, -.15, PURPLE)), run_time=.45)
        self.play(outputs[0].animate.move_to([4.58, .05, 0]).set_opacity(0),
                  outputs[1].animate.move_to([4.58, -.75, 0]).set_opacity(0), run_time=.65)
        self.remove(outputs)
        self.play(Transform(l.nums[2], label(str(TOTAL[2]), 5.95, .05, 36, TEAL, True)),
                  Transform(l.nums[3], label(str(TOTAL[3]), 5.95, -.75, 36, PURPLE, True)), run_time=.35)
        l.history(self)
        self.finish()


def count_columns():
    """Each tile is exactly one counted output, with a common base and scale."""
    groups = VGroup()
    for x, count, col in ((-5.2, TOTAL[0], RED), (-2.8, TOTAL[1], GOLD),
                          (-.35, TOTAL[2]+TOTAL[3], TEAL)):
        tiles = VGroup()
        for i in range(count):
            color = PURPLE if x == -.35 and i >= TOTAL[2] else col
            tiles.add(RoundedRectangle(width=.9, height=.32, corner_radius=.06,
                                       stroke_color=color, stroke_width=1.5,
                                       fill_color=color, fill_opacity=.7)
                      .move_to([x, -1.55 + (i+.5)*.35, 0]))
        groups.add(tiles)
    names = VGroup(label("6 CO₂", -5.2, -2.05, 30, RED),
                   label("4 direct\nATP", -2.8, -2.23, 28, GOLD),
                   label("12 loaded\ncarriers", -.35, -2.23, 28))
    return groups, names


class S11GuidingIdea(SpokenScene):
    def construct(self):
        c, l, h, r, four, second, note = cycle_frame()
        l = Ledger(TOTAL, True)
        h = heading("Krebs cycle · matrix · ×2 turns")   # matches the end of s10
        old = VGroup(c.all, r, four, note)
        self.add(old, l.all, h)
        columns, names = count_columns()
        self.at("Now read the full ledger")
        self.play(FadeOut(old), Transform(h, heading("Computed per glucose")),
                  FadeIn(columns), FadeIn(names), run_time=.7)
        self.at("Glucose's carbons leave")
        self.play(Indicate(columns[0], color=RED, scale_factor=1.04), run_time=.6)
        self.at("inside the mitochondrion")
        location = label("CO₂ leaves in mitochondria", -3.2, 2.85, 24, RED)
        self.play(FadeIn(location), run_time=.4)
        self.at("Most of its usable energy")
        bracket = VGroup(Line([.4, -1.55, 0], [.65, -1.55, 0], color=TEXT),
                          Line([.65, -1.55, 0], [.65, 2.65, 0], color=TEXT),
                          Line([.4, 2.65, 0], [.65, 2.65, 0], color=TEXT))
        self.play(Create(bracket), run_time=.6)
        energy = foot("Most usable energy: 10 NADH + 2 FADH₂", size=26)
        self.play(FadeIn(energy), run_time=.4)
        self.at("Only a little ATP forms directly")
        self.play(Indicate(columns[1], color=GOLD, scale_factor=1.04), run_time=.65)
        self.at("even in the Krebs cycle")
        self.play(FadeIn(label("Krebs cycle:\n2 direct ATP\n8 carriers", 4.58, -2.63, 27)), run_time=.45)
        self.finish()


class S12Oxygen(SpokenScene):
    def construct(self):
        c, l = Cell(), Ledger(TOTAL, True)
        h = heading("Where oxygen waits")
        o = token("O₂", 1.26, .65, GREEN)   # review fix: against the inner membrane wall
        self.add(c.all, l.all, h, o)
        self.at("Notice what none of these reactions")
        tag = foot("O₂ is not used directly in these stages.", GREEN, 26)
        self.play(FadeIn(tag), run_time=.45)
        self.at("Inhaled oxygen does not become")
        gas = beads(TOTAL[0], -.9, .65, RED)
        self.play(FadeIn(gas), run_time=.35)
        # Review fix: CO₂ leaves the matrix as six separate gas dots heading out, not a parked bar.
        cloud = gas_cloud(CYTO_X, .75)
        self.play(*[b.animate.move_to(t) for b, t in zip(gas, cloud)], run_time=.8)
        self.play(FadeIn(label("6 CO₂ → out", CYTO_X, -.05, 28, RED)), run_time=.35)
        self.at("Instead loaded carriers")
        q = queue()
        moving = q[0].copy().move_to([4.58, -2.45, 0])
        self.play(FadeIn(moving), run_time=.3)
        self.play(Transform(moving, q[0]), run_time=1.0)
        self.play(FadeIn(q[1]), run_time=.4)
        self.at("where oxygen waits")
        self.play(Indicate(o, color=GREEN, scale_factor=1.08), run_time=.65)
        self.finish()


class S13Pool(SpokenScene):
    def construct(self):
        c, l = Cell(), Ledger(TOTAL, True)
        h, q = heading("Carriers must be emptied"), queue()[0]
        # Review fix: a smaller roundabout above the carrier queue (the full-size ring crossed every badge).
        r = road(.5, .55)
        r.add_updater(lambda m, dt: m.rotate(-.2*dt, about_point=[MATRIX_X, .5, 0]))
        self.add(c.all, l.all, h, r, q)
        self.at("A cell holds only a small pool")
        # Review fix: the empty pool sits in the matrix (FAD is not a cytosolic carrier here).
        empty = VGroup(token("NAD⁺", -2.35, .85, TEAL, False),
                       token("FAD", -2.35, .25, PURPLE, False))
        self.play(FadeIn(empty), run_time=.5)
        self.at("If the chain stops emptying them")
        block = VGroup(Line([1.25, .27, 0], [1.75, .77, 0], color=RED, stroke_width=5),
                       Line([1.25, .77, 0], [1.75, .27, 0], color=RED, stroke_width=5))
        self.play(Create(block), run_time=.35)
        self.play(FadeOut(empty), run_time=.6)
        r.clear_updaters()
        self.at("the Krebs cycle stalls")
        stalled = label("Krebs cycle\nstalls", -2.03, .18, 22, RED)
        self.play(FadeIn(stalled), run_time=.4)
        self.at("Glycolysis stalls")
        f = fuel()
        self.play(FadeIn(f), FadeIn(label("glycolysis\nstalls", CYTO_X, -1.6, 28, RED)), run_time=.45)
        self.at("and less fermentation recycles")
        exception = foot("Unless fermentation recycles NAD⁺", size=26)
        self.play(FadeIn(exception), run_time=.4)
        recycled = token("NAD⁺", -3.95, -2.42, TEAL, False)
        self.at("NAD+")
        self.play(FadeIn(recycled), run_time=.45)
        # Fermentation recycles cytosolic NAD+; it does not restart Krebs.
        self.finish()


class S14Return(SpokenScene):
    def construct(self):
        c, l = Cell(), Ledger(TOTAL)
        h, q = heading("Follow the carbons. Follow the energy."), queue()
        g = fuel("glucose")
        self.add(c.all, l.all, h, q[0], g, token("O₂", 1.26, .65, GREEN))
        self.at("So the carbon you breathe out")
        halves = fuel()
        self.play(*[b.animate.move_to(halves[i//3][i%3]) for i, b in enumerate(g)], run_time=.65)
        self.at("left your food")
        target = fuel(inside=True)
        target[0].move_to([MATRIX_X, .9, 0])
        target[1].move_to([MATRIX_X, .4, 0])
        self.play(*[b.animate.move_to(target[i//3][i%3]) for i, b in enumerate(g)], run_time=.75)
        self.at("inside the mitochondria")
        # Review fix: carbons turn to CO₂ inside the matrix first, then leave as separate gas dots.
        self.play(g.animate.set_color(RED), run_time=.35)
        gas = gas_cloud(CYTO_X, .75)
        self.play(*[b.animate.move_to(t) for b, t in zip(g, gas)], run_time=.65)
        self.play(FadeIn(label("6 CO₂ → out", CYTO_X, -.05, 28, RED)), run_time=.35)
        self.at("Most of glucose's usable energy")
        # Review fix: the 4 direct ATP split by place: 2 from glycolysis (cytosol), 2 from the Krebs cycle (matrix).
        a = VGroup(token("2 ATP", CYTO_X, -1.45, GOLD), token("2 ATP", -.6, .85, GOLD))
        self.play(FadeIn(a), FadeIn(q[1]), run_time=.45)
        self.play(Indicate(q[0], color=TEAL, scale_factor=1.025), run_time=.6)
        self.at("waiting at the inner membrane")
        self.play(FadeIn(foot("Carbons out as CO₂ · energy on carriers", size=28)), run_time=.45)
        self.finish()


class S15End(EndCard):
    LINE = "Carbons leave as CO₂ in mitochondria; most energy rides on carriers."

    def construct(self):
        # A two-line statement keeps the complete takeaway comfortably readable.
        mascot = hex_mascot(1.45).move_to([0, 1.65, 0])
        line = label("Carbons leave as CO₂ in mitochondria;\nmost energy rides on carriers.", 0, -.25, 36)
        self.add(mascot)
        self.play(FadeIn(line), run_time=.5)
        self.play(Rotate(mascot.arm, -.5, about_point=mascot.arm.get_start()),
                  rate_func=there_and_back, run_time=.65)
        self.wait(2.35)
