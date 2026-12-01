"""Move It, Mutate It, Block It, the second nuclear transport chapter.

Chapter 1's cutaway and color map carry through this film: YELLOW cargo,
BLUE NLS/importins, ORANGE NES, PURPLE CRM1, GREEN RanGTP, GREY envelope
and RanGDP, and TEAL FG repeats/RanGAP1/RanBP1. RED marks inhibition.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from bp_parts import *
from bp_style import EndCard

spec = spec_from_file_location("nuclear_transport_chapter_one", Path(__file__).resolve().parents[1] / "scenes.py")
chapter_one = module_from_spec(spec)
spec.loader.exec_module(chapter_one)

PURPLE, ORANGE = chapter_one.PURPLE, chapter_one.ORANGE
ran = chapter_one.ran
LESSON_TITLE = "The Nuclear Envelope and Nuclear Transport"
QUESTION = "Where do they end up?"
TAG = "PKKKRKV"
MUTANT_TAG = "PKTKRKV"
BARE_POSITIONS = [(-1.60, 1.55), (-1.75, 0.40)]
ONE_LANDING = (4.15, -1.10)
FIVE_LANDING = (4.15, 0.97)
STALLED_EXPORT_X = 2.14


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=30):
    return T(text, size=size, color=color, weight=BOLD).move_to(p(x, y))


def scope():
    return scope_tag("SCHEMATIC", size=28, color=TEAL).move_to(p(4.45, 3.24))


def cutaway(scene, micrograph=False):
    """Keep the pore, envelope and compartments in chapter 1's coordinates."""
    world = chapter_one.world(scene)
    world.clear_updaters(recursive=True)
    world.remove(world[6])
    if micrograph:
        world[0].set_fill("#25282C", 1)
        world[1].set_fill("#565A5F", 1)
        world[2].set_fill("#B6B9BE", 0.85)
        world.rims.set_stroke("#C4C7CA")
        world.add(micrograph_grain(), scope())
    else:
        world.add(scope())
    return world


def micrograph_grain():
    rng = np.random.default_rng(1984)
    grain = VGroup()
    for x, y in rng.uniform((-6.65, -3.42), (6.65, 3.42), (580, 2)):
        dot = Dot(p(x, y), radius=rng.uniform(0.014, 0.045),
                  color=TEXT if rng.random() > 0.44 else BLACK)
        grain.add(dot.set_opacity(rng.uniform(0.035, 0.115)))
    return grain


def fg_contact(world, amount=0.07):
    """Bend the FG cartoons locally during a cargo contact."""
    chains = world.chains
    return chains.animate(rate_func=there_and_back).stretch(1 + amount / 1.44, 0)


def ran_field(scene):
    field = chapter_one.ran_field(scene, labelled=False)
    field.clear_updaters(recursive=True)
    return field


def cup(x, y, color=BLUE, side=LEFT, scale=1.0):
    """The unlabeled cup from chapter 1, with names placed outside the crossing."""
    return chapter_one.receptor("", ORIGIN, color, side, scale)[0].move_to(p(x, y))


def cargo(pos, tag=None, tag_color=BLUE, scale=1.0):
    body = chapter_one.cargo(pos, tag, tag_color, scale)
    if tag:
        body.tag.shift(UP * 0.11)
    return body


def import_complex(x, y):
    return VGroup(cargo(p(x, y), "NLS", BLUE, 0.84),
                  cup(x + 0.78, y - 0.13, side=RIGHT, scale=0.79))


def export_complex(x, y, with_ran=True):
    complex_ = VGroup(cargo(p(x, y), "NES", ORANGE, 0.84),
                      cup(x - 0.82, y - 0.13, PURPLE, LEFT, 0.84))
    if with_ran:
        complex_.add(ran(p(x - 0.85, y - 0.70), scale=0.8, text=False))
    return complex_


def hook_focus(enlarged=True):
    focal_cargo = cargo(p(-2.38, 1.89), "NLS", BLUE, 1.12)
    if enlarged:
        focal_cargo.scale(1.30).shift(p(0.21, 0.07))
    ring = Circle(radius=0.89 if enlarged else 0.73, color=TEXT, stroke_width=5).move_to(focal_cargo.tag)
    end = ring.point_at_angle(-PI / 6)
    handle = Line(end, end + p(0.35, -0.24), color=TEXT, stroke_width=8)
    return focal_cargo, VGroup(ring, handle), label("?", -0.97, 2.98, YELLOW, 64)


def pentamer(x, y, radius=0.66, tails=0):
    body = RegularPolygon(5, radius=radius, start_angle=PI / 2, stroke_width=3,
                          stroke_color=YELLOW, fill_color=YELLOW, fill_opacity=0.94).shift(p(x, y))
    arms = VGroup()
    for i in range(tails):
        angle = PI / 2 + i * TAU / 5
        vector = p(np.cos(angle), np.sin(angle))
        start = p(x, y) + vector * radius * 0.89
        end = start + vector * 0.42
        arms.add(VGroup(Line(start, end, color=BLUE, stroke_width=7),
                        Dot(end, radius=0.085, color=BLUE)))
    g = VGroup(body, arms)
    g.body, g.tails = body, arms
    return g


def needle(x, y, direction, length=2.25):
    d = p(*direction)
    d /= np.linalg.norm(d)
    tip = p(x, y)
    neck = tip + d * 0.63
    return VGroup(Line(tip, neck, color=TEXT, stroke_width=3),
                  Line(neck, tip + d * length, color=GREY, stroke_width=11))


def scissors():
    blades = VGroup()
    for y in (-1, 1):
        joint = p(0.28, y * 0.21)
        line = Line(p(-0.42, -y * 0.16), joint, color=GREY, stroke_width=5)
        loop = Circle(radius=0.105, color=TEXT, stroke_width=3).move_to(joint + RIGHT * 0.105)
        blades.add(VGroup(line, loop))
    return blades


def tail_results():
    return (label("NO TAILS: OUT", -3.85, 1.93), label("ONE TAIL: IN", 4.15, -2.05),
            VGroup(*[pentamer(x, y, 0.43) for x, y in BARE_POSITIONS]),
            pentamer(*ONE_LANDING, 0.66, tails=1))


COATED_START = [(-4.8, 0.65), (-4.1, -0.64), (-3.6, 1.5), (-2.7, 0.3), (-3.15, -1.43), (-5.1, -1.65)]
COATED_END = [(-0.38, 1.25), (0.3, -0.92), (2.20, 0.50), (3.65, 1.22), (3.15, -1.36), (0.25, 0.10)]
GRAIN_RADII = [0.15, 0.24, 0.27, 0.12, 0.23, 0.17]
INERT_POSITIONS = [(-4.9, 0.85), (-4.3, 1.33), (-3.7, 0.56), (-3.25, 1.48), (-2.55, 0.72), (-1.56, 1.03)]
INERT_RADII = [0.15, 0.20, 0.19, 0.13, 0.18, 0.14]


def gold_grain(x, y, radius, coat=YELLOW, intact=True, patch=True):
    r = radius + 0.12
    if intact:
        halo = Circle(radius=r, stroke_color=coat, stroke_width=4,
                      fill_color=coat, fill_opacity=0.30)
    else:
        halo = Arc(radius=r, start_angle=1.20, angle=5.12, color=coat, stroke_width=4)
    grain = VGroup(halo, Dot(radius=radius, color=GOLD))
    if patch and coat == YELLOW:
        grain.add(Dot(halo.point_at_angle(PI / 4), color=BLUE, radius=0.062))
    return grain.shift(p(x, y))


def coated_grains(positions):
    return VGroup(*[gold_grain(x, y, r) for (x, y), r in zip(positions, GRAIN_RADII)])


def inert_experiment():
    batch = VGroup(*[gold_grain(x, y, r, GREY) for (x, y), r in zip(INERT_POSITIONS, INERT_RADII)])
    coat = boxed_label("INERT COAT", TEXT).move_to(p(-3.7, 2.2))
    question = question_card(QUESTION.upper(), y=3.12, left=-6.43, size=32, color=YELLOW)
    return batch, coat, question


def block(text, x, y, width, height, color=YELLOW):
    outline = RoundedRectangle(corner_radius=0.17, width=width, height=height, stroke_width=0,
                               fill_color=color, fill_opacity=1).move_to(p(x, y))
    return VGroup(outline, label(text, x, y, BG, 28))


def t_antigen(x=-3.75, y=2.04):
    return block("SV40 LARGE T", x, y, 3.05, 0.76)


def sequence_tab(text, x, y, color=BLUE):
    glyphs = M(text, size=30, color=BG, weight=BOLD).move_to(p(x, y))
    tab = RoundedRectangle(corner_radius=0.08, width=glyphs.width + 0.32, height=0.49,
                           stroke_width=0, fill_color=color, fill_opacity=1).move_to(glyphs)
    return VGroup(tab, glyphs)


def method_icons(blocked=False):
    mv = Arrow(LEFT * 0.32, RIGHT * 0.32, buff=0, color=BLUE, stroke_width=5, tip_length=0.19)
    mu = T("K → T", 28, TEXT, weight=BOLD)
    sign = RegularPolygon(8, radius=0.25, start_angle=PI / 8, color=RED, stroke_width=4,
                          fill_color=RED, fill_opacity=0.95 if blocked else 0)
    items = VGroup()
    for icon, name, color, x in ((mv, "MOVE", BLUE, -5.35), (mu, "MUTATE", TEXT, -2.45),
                                 (sign, "BLOCK", RED, 1.84)):
        pair = VGroup(icon, T(name, 28, color, weight=BOLD)).arrange(RIGHT, buff=0.15)
        items.add(pair.move_to(p(x, 3.22)))
    items.sign = sign
    return items


def stop(x, y, radius=0.28):
    c = Circle(radius=radius, color=RED, stroke_width=5).move_to(p(x, y))
    slash = Line(c.point_at_angle(3 * PI / 4), c.point_at_angle(-PI / 4), color=RED, stroke_width=5)
    return VGroup(c, slash)


def crm_panels():
    panels = TwoPanel("MORE CRM1", "LEPTOMYCIN B", colors=(PURPLE, RED),
                      top=0.10, bottom=-2.66, gap=0.28, width=12.85, size=30)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_fill(BG, 1)
    return panels


def collapsed_label():
    return boxed_label("GRADIENT COLLAPSED", RED, size=28, pad=0.16).move_to(p(3.53, -2.46))


class S00Link(SpokenScene):
    def construct(self):
        world, field = cutaway(self), ran_field(self)
        key, glass, question = hook_focus()
        small, _, _ = hook_focus(enlarged=False)
        self.add(world, field, small)
        self.at("How did anyone")
        self.play(ReplacementTransform(small, key), Create(glass), run_time=2.12)
        self.at("or prove what")
        self.play(FadeIn(question, shift=UP * 0.16), run_time=0.95)
        inward = import_complex(-5.10, 0.34)
        inward[1].shift(UP * 0.28)
        outward = export_complex(4.99, -0.87)
        self.at("Chapter 1 showed")
        self.play(FadeIn(inward), FadeIn(outward), run_time=0.8)
        self.play(inward.animate.shift(RIGHT * 3.85), outward.animate.shift(LEFT * 3.78),
                  run_time=1.95, rate_func=linear)
        self.at("with RAN controlling")
        self.play(inward.animate.shift(RIGHT * 5.45), outward.animate.shift(LEFT * 5.23),
                  fg_contact(world), run_time=1.82, rate_func=linear)
        self.at("loads and unloads")
        self.play(inward[0].animate.shift(UP * 0.60), outward[0].animate.shift(DOWN * 0.48),
                  FadeOut(outward[2]), run_time=0.80)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = "Move It, Mutate It, Block It"

    def construct(self):
        world, field = cutaway(self), ran_field(self)
        key, glass, _ = hook_focus()
        world.remove(world[5], world[6])
        self.add(world, field, key.body, glass)
        veil = Rectangle(width=13.6, height=7, stroke_width=0, fill_color=BG, fill_opacity=0.76)
        lesson = T(self.LESSON.upper(), size=26, color=TEXT)
        title = fit_text(self.TITLE, max_w=11.4, size=56, min_size=48, font=TITLE_FONT)
        rule = Line(LEFT * 1.25, RIGHT * 1.25, color=GOLD, stroke_width=4)
        words = VGroup(lesson, title, rule).arrange(DOWN, buff=0.28)
        plate = RoundedRectangle(corner_radius=0.18, width=words.width + 0.8, height=words.height + 0.7,
                                 stroke_width=0, fill_color=BG, fill_opacity=1).move_to(words)
        self.play(FadeIn(veil), FadeIn(plate), run_time=0.28)
        self.play(FadeIn(words), run_time=0.24)
        self.wait(0.65)
        self.play(FadeOut(words), run_time=0.13)
        self.play(FadeOut(plate), FadeOut(veil), run_time=0.20)


class S02Tails(SpokenScene):
    def construct(self):
        world = cutaway(self)
        start = (-3.55, 0.10)
        protein = pentamer(*start, 1.01, tails=5)
        oocyte = label("FROG OOCYTE", -3.72, 3.10, TEAL)
        name = label("NUCLEOPLASMIN", -3.55, 2.07, YELLOW)
        self.add(world, protein.body)
        self.at("Start with nucleoplasmin")
        self.play(FadeIn(name), run_time=0.65)
        self.at("frog oocyte protein")
        self.play(FadeIn(oocyte), run_time=0.65)
        self.at("five copies")
        self.play(LaggedStart(*[GrowFromCenter(tail) for tail in protein.tails], lag_ratio=0.32),
                  run_time=1.8)
        shears = scissors().move_to(p(-5.6, 0.95))
        self.at("In 1982")
        self.play(FadeOut(name), FadeIn(shears), run_time=0.65)
        self.play(shears.animate.move_to(protein.tails[0].get_center() + p(0.38, 0.16)), run_time=2.45)
        self.at("clipped the tails")
        for tail in protein.tails:
            self.play(shears.animate.move_to(tail.get_center() + p(0.38, 0.08)), run_time=0.15)
            self.play(FadeOut(tail, shift=UP * 0.20), run_time=0.25)
        self.play(FadeOut(shears), FadeOut(protein.body), run_time=0.45)
        no_tails, one_tail, bare, _ = tail_results()
        first_tip = p(-4.65, 0.55)
        first = needle(*first_tip[:2], (-1, 0.19), length=1.95)
        bare_start = VGroup(*[pentamer(*first_tip[:2], 0.43) for _ in bare])
        self.at("Bare cores injected")
        self.play(FadeIn(first), run_time=0.36)
        self.add(bare_start)
        self.play(*[m.animate.move_to(n.get_center()) for m, n in zip(bare_start, bare)],
                  FadeOut(first), run_time=1.65)
        self.at("stayed out")
        self.play(fg_contact(world), FadeIn(no_tails), run_time=1.22)
        second_tip = p(-4.68, -1.30)
        second = needle(*second_tip[:2], (-1, -0.30), length=1.95)
        entered = pentamer(*second_tip[:2], 0.66, tails=1)
        self.at("A larger pentamer")
        self.play(FadeIn(second), run_time=0.35)
        self.add(entered)
        approach = p(-2.13, second_tip[1])
        self.play(entered.animate.shift(approach - second_tip), FadeOut(second), run_time=1.00)
        self.at("one tail")
        self.play(entered.animate(run_time=1.00).shift(p(*ONE_LANDING) - approach),
                  Succession(Wait(0.58), FadeIn(one_tail, run_time=0.37)))
        self.wait(1.60)
        self.finish()


class S02bTailNumber(SpokenScene):
    def construct(self):
        world = cutaway(self)
        _, previous, _, arrived = tail_results()
        suffices = label("ONE TAIL: SUFFICIENT", 3.89, -2.05, YELLOW)
        one = pentamer(-4.65, -0.80, 0.66, tails=1)
        five = pentamer(-4.65, 0.97, 0.66, tails=5)
        self.add(world, arrived, previous)
        self.at("One attached tail")
        self.play(swap(previous, suffices, run_time=1.20), run_time=1.20)
        self.at("for final accumulation")
        self.play(FadeOut(arrived), FadeOut(suffices), run_time=0.65)
        self.play(FadeIn(one), FadeIn(five), run_time=1.10)
        faster = label("MORE TAILS: FASTER", 3.88, 2.42, BLUE)
        self.at("More tails changed")
        self.play(AnimationGroup(
            five.animate(run_time=1.76, rate_func=linear).shift(RIGHT * 8.8),
            FadeIn(faster, run_time=0.6),
            one.animate(run_time=3.05, rate_func=linear).shift(RIGHT * 8.8),
        ))
        self.at("reached the nucleus")
        self.play(FadeIn(suffices), run_time=0.65)
        self.finish()


class S03ThirdInjection(SpokenScene):
    def construct(self):
        world = cutaway(self)
        no_tails, _, _, _ = tail_results()
        prior = VGroup(no_tails.move_to(p(-3.35, 1.35)), pentamer(-5.55, 1.35, 0.29),
                       label("ONE TAIL: IN", -3.8, -1.2), pentamer(-5.55, -1.31, 0.38, 1))
        prior.set_opacity(0.54)
        self.add(world, prior)
        injection = needle(4.2, 0, (1, 0), length=2.4)
        cores = VGroup(*[pentamer(4.2, 0, 0.43) for _ in range(3)])
        self.at("One more injection")
        self.play(FadeIn(injection, shift=RIGHT * 0.75), run_time=1.95)
        self.at("straight into the nucleus")
        self.add(cores)
        for i, pos in enumerate([(3.54, 0.75), (3.24, -0.56), (4.37, -1.11)]):
            self.play(cores[i].animate.shift(p(pos[0] - 4.2, pos[1])), run_time=0.64)
        self.at("They remained there")
        self.play(cores.animate.shift(LEFT * 0.07), run_time=1.45)
        ellipse = DashedVMobject(Ellipse(width=2.64, height=0.89, color=YELLOW, stroke_width=4)
                                 .move_to(p(5.38, 0)), num_dashes=19)
        self.at("Why that injection matters")
        self.play(Create(ellipse), run_time=1.7)
        self.play(FadeIn(label("?", 5.44, 0.99, YELLOW, 60)), run_time=0.78)
        self.finish()


class S04Gold(SpokenScene):
    def construct(self):
        color_world = cutaway(self)
        micrograph = cutaway(self, micrograph=True)
        self.add(color_world)
        inquiry = label("Which route?", 3.74, 1.14, YELLOW, 47)
        self.at("Which route")
        self.play(FadeIn(inquiry), run_time=0.7)
        self.play(color_world[0].animate.set_fill("#25282C", 1),
                  color_world[1].animate.set_fill("#565A5F", 1),
                  color_world[2].animate.set_fill("#B6B9BE", 0.85),
                  color_world.rims.animate.set_stroke("#C4C7CA"), run_time=1.75)
        self.remove(color_world)
        self.add(micrograph)
        self.bring_to_front(inquiry)
        injector = needle(-4.58, 0.46, (-1, 0.52), length=2.27)
        self.at("In 1984")
        self.play(FadeOut(inquiry), FadeIn(injector, shift=LEFT * 0.24), run_time=1.78)
        samples = coated_grains([(-4.58, 0.46)] * 6)
        self.at("injected gold grains")
        self.add(samples)
        self.play(*[grain.animate.shift(p(x + 4.58, y - 0.46))
                    for grain, (x, y) in zip(samples, COATED_START)], FadeOut(injector),
                  run_time=1.74)
        coat_name = label("NUCLEOPLASMIN COAT", -3.65, 2.6, YELLOW)
        self.at("coated with")
        self.play(FadeIn(coat_name), run_time=1.15)
        size = label("ABOUT 5–20 nm", -3.65, 2.6, TEXT)
        inset = RoundedRectangle(corner_radius=0.18, width=5.42, height=4.36, stroke_width=2.5,
                                 stroke_color=GREY, fill_color=BG, fill_opacity=1).move_to(p(-3.80, -0.05))
        small = gold_grain(-5.24, -0.05, 0.16)
        large = gold_grain(-2.88, -0.05, 1.00)
        self.at("The coated grains")
        self.play(FadeIn(inset), run_time=0.49)
        self.play(GrowFromCenter(small), GrowFromCenter(large), run_time=1.16)
        self.at("about 5 to 20")
        self.play(swap(coat_name, size, run_time=0.85))
        self.at("They entered")
        self.play(FadeOut(VGroup(inset, small, large, size)), run_time=0.45)
        self.play(*[samples[i].animate.shift(p(COATED_END[i][0] - COATED_START[i][0],
                                               COATED_END[i][1] - COATED_START[i][1]))
                    for i in (2, 3, 4)], run_time=2.20, rate_func=smooth)
        self.at("Electron microscopy")
        self.play(*[samples[i].animate.shift(p(COATED_END[i][0] - COATED_START[i][0],
                                               COATED_END[i][1] - COATED_START[i][1]))
                    for i in (0, 1, 5)], fg_contact(micrograph), run_time=2.30)
        self.at("at the pores")
        self.play(FadeIn(label("TRANSPORT AT PORES", -3.55, 2.6, YELLOW)), run_time=0.68)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        last = coated_grains(COATED_END)
        previous = label("TRANSPORT AT PORES", -3.55, 2.6, YELLOW)
        self.add(cutaway(self, micrograph=True), last, previous)
        start = p(-4.87, 0.18)
        injector = needle(*start[:2], (-1, 0.19), length=1.82)
        batch, coat, question = inert_experiment()
        self.at("Now predict")
        self.play(FadeOut(last), FadeOut(previous), run_time=1.1)
        self.play(FadeIn(injector, shift=LEFT * 0.29), run_time=1.08)
        self.at("Coat the same gold")
        starting_batch = VGroup(*[gold_grain(*start[:2], r, GREY) for r in INERT_RADII])
        step = p(1.13, 0)
        self.add(starting_batch)
        self.play(*[m.animate.shift(b[0].get_center() - step - start) for m, b in zip(starting_batch, batch)],
                  FadeOut(injector), run_time=1.30)
        self.at("inert polymer")
        self.play(FadeIn(coat), run_time=0.65)
        self.at("Where will most")
        self.play(Write(question), starting_batch.animate.shift(step),
                  run_time=2.86, rate_func=linear)
        self.finish()


class S06Pause(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        self.add(cutaway(self, micrograph=True), *inert_experiment())
        self.wait(4.5)


class S07Reveal(SpokenScene):
    def construct(self):
        batch, coat, query = inert_experiment()
        self.add(cutaway(self, micrograph=True), batch, coat, query)
        outside = label("MOSTLY OUTSIDE", -3.65, 3.04, TEXT)
        self.at("mostly outside")
        self.play(FadeOut(query), batch[-1].animate.shift(LEFT * 0.34), run_time=0.21)
        self.play(FadeIn(outside), batch[-1].animate.shift(LEFT * 0.32), run_time=0.54)
        self.play(batch[-2].animate.shift(LEFT * 0.20 + DOWN * 0.18), run_time=1.25)
        weak = VGroup(*[gold_grain(x, y, 0.20, intact=False, patch=False)
                        for x, y in [(-5.15, -0.70), (-4.00, -1.07), (-3.04, -0.45), (-2.11, -0.83)]])
        weak_coat = label("NO TRANSPORT PART", -3.67, -1.9, YELLOW)
        self.at("Gold coated with")
        self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.25) for g in weak], lag_ratio=0.35), run_time=1.82)
        self.at("its transport part")
        self.play(FadeIn(weak_coat), run_time=0.75)
        self.at("also largely kept out")
        self.play(weak[-1].animate.shift(RIGHT * 0.66), run_time=1.55)
        full = coated_grains(COATED_END)
        self.at("So the coat")
        self.play(FadeOut(outside), LaggedStart(*[FadeIn(g) for g in full], lag_ratio=0.11), run_time=1.42)
        self.at("decided entry")
        self.play(FadeIn(label("THE COAT DECIDES", 3.43, 2.22, YELLOW, 36)), run_time=0.9)
        self.finish()


class S08Move(SpokenScene):
    def construct(self):
        world = cutaway(self)
        original = t_antigen()
        tag = sequence_tab(TAG, -3.75, 2.85)
        self.add(world)
        self.at("Next a label")
        self.play(FadeIn(original, shift=RIGHT * 0.35), run_time=1.15)
        self.play(FadeIn(tag, shift=DOWN * 0.26), run_time=1.38)
        self.at("traced the address")
        original_width, original_height = tag[0].width, tag[0].height
        self.play(tag[0].animate.stretch_to_fit_width(3.7).stretch_to_fit_height(0.56),
                  tag[1].animate.scale(1.24), run_time=1.27)
        trace = SurroundingRectangle(tag, color=BLUE, buff=0.11, corner_radius=0.11, stroke_width=4)
        self.play(Create(trace), run_time=1.11)
        self.at("a short stretch")
        self.play(FadeOut(trace), tag[0].animate.stretch_to_fit_width(original_width)
                  .stretch_to_fit_height(original_height), tag[1].animate.scale(1 / 1.24),
                  run_time=0.82)
        coordinates = ((-4.72, 0.65), (-4.72, -1.24))
        names = ("β-Galactosidase", "Pyruvate kinase")
        reporters = [block(name, x, y, 3.08, 0.73, TEXT) for name, (x, y) in zip(names, coordinates)]
        self.at("normally cytoplasmic")
        self.play(FadeIn(reporters[0][0], shift=RIGHT * 0.3), run_time=0.78)
        self.play(FadeIn(reporters[1][0], shift=RIGHT * 0.3), run_time=0.81)
        self.at("beta galactosidase")
        self.play(FadeIn(reporters[0][1]), run_time=0.74)
        self.at("pyruvate kinase")
        self.play(FadeIn(reporters[1][1]), run_time=0.74)
        transfer = []
        for reporter, (_, y) in zip(reporters, coordinates):
            body = reporter[0].copy().set_x(-1.52)
            badge = sequence_tab(TAG, -1.52, y + 0.59)
            transfer.append((body, badge))
        self.at("Attached to either")
        self.play(FadeOut(original), FadeOut(tag[1]), run_time=0.29)
        first_body, first_badge = transfer[0]
        second_body, second_badge = transfer[1]
        self.play(FadeIn(first_body), ReplacementTransform(tag[0], first_badge[0]), run_time=0.49)
        self.play(FadeIn(first_badge[1]), FadeIn(second_body),
                  FadeIn(second_badge[0], shift=RIGHT * 1.06), run_time=0.55)
        self.play(FadeIn(second_badge[1]), run_time=0.27)
        self.at("the stretch caused")
        for body, badge in transfer:
            badge.set_z_index(2)
            body.set_z_index(1)
        self.play(*[VGroup(body, badge).animate.shift(RIGHT * 5.28) for body, badge in transfer],
                  fg_contact(world), run_time=1.76, rate_func=smooth)
        self.play(*[FadeIn(label(name, 3.76, y, BG, 28).set_z_index(3)) for name, (_, y) in zip(names, coordinates)],
                  run_time=0.48)
        self.finish()


def large_sequence():
    cells = VGroup(*[M(letter, size=75, color=BG, weight=BOLD) for letter in TAG])
    # Fixed positions ensure the single substitution leaves its neighbors in place.
    for i, cell in enumerate(cells):
        cell.move_to(p(-5.79 + i * 0.75, 0.72))
    panel = RoundedRectangle(corner_radius=0.16, width=5.54, height=1.34, stroke_width=0,
                             fill_color=BLUE, fill_opacity=1).move_to(p(-3.53, 0.72))
    return panel, cells


class S09Mutate(SpokenScene):
    def construct(self):
        world = cutaway(self)
        original = t_antigen()
        badge = sequence_tab(TAG, -3.75, 2.70)
        panel, letters = large_sequence()
        self.add(world, original, badge)
        self.at("Next change it")
        self.play(FadeOut(original), FadeOut(badge[1]), run_time=0.30)
        self.play(ReplacementTransform(badge[0], panel), run_time=0.64)
        self.play(FadeIn(letters), run_time=0.72)
        residue = label("LYSINE 128", -4.28, -0.43, YELLOW)
        self.at("Swapping lysine")
        selected = SurroundingRectangle(letters[2], color=BG, stroke_width=3, buff=0.10,
                                        corner_radius=0.08)
        self.play(Create(selected), FadeIn(residue), run_time=1.12)
        self.at("for threonine")
        replacement = M("T", size=75, color=BG, weight=BOLD).move_to(letters[2])
        threonine = label("THREONINE", -4.28, -0.43, GREY)
        self.play(swap(letters[2], replacement, run_time=0.50),
                  swap(residue, threonine, run_time=0.68), panel.animate.set_fill(GREY), run_time=0.76)
        self.at("abolished nuclear accumulation")
        mutant = sequence_tab(MUTANT_TAG, -3.75, 2.70, GREY)
        other_letters = VGroup(*[glyph for i, glyph in enumerate(letters) if i != 2])
        self.play(FadeOut(VGroup(panel, other_letters, replacement, selected, threonine)), run_time=0.62)
        self.play(FadeIn(original), FadeIn(mutant), run_time=0.47)
        mutation_result = label("STAYS IN CYTOPLASM", -3.80, 0.47, TEXT, 29)
        self.play(FadeIn(mutation_result), run_time=0.72)
        icons = method_icons()
        self.at("Moving mutating")
        self.play(FadeIn(icons[0]), run_time=0.54)
        self.at("mutating and blocking")
        self.play(FadeIn(icons[1]), run_time=0.49)
        self.at("blocking are complementary")
        self.play(FadeIn(icons[2]), run_time=0.61)
        self.at("Each result supports")
        self.play(FadeOut(original), FadeOut(mutant), FadeOut(mutation_result), run_time=0.55)
        summary = fit_text("EACH TEST SUPPORTS\nONE CLAIM", size=30, min_size=28, max_w=5.4, max_lines=2,
                           weight=BOLD).move_to(p(3.76, -0.67))
        self.play(FadeIn(summary), run_time=0.92)
        self.finish()


class S10Readers(SpokenScene):
    def construct(self):
        world = cutaway(self)
        icons = method_icons()
        self.add(world, icons)
        tagged = cargo(p(-2.97, 0.10), "NLS", BLUE, 1.10).set_z_index(1)
        alpha = cup(-5.85, 0.80, side=LEFT, scale=0.75)
        alpha_name = label("IMPORTIN α", -3.74, 2.26, BLUE, 29)
        self.at("By 1995")
        self.play(FadeIn(tagged), run_time=0.83)
        self.play(FadeIn(alpha, shift=RIGHT * 0.19), run_time=0.73)
        self.at("important alpha")
        self.play(alpha.animate.set_x(-3.21), run_time=2.15)
        self.play(FadeIn(alpha_name), run_time=0.62)
        beta = cup(-1.25, 0.59, side=RIGHT, scale=1.01)
        beta_name = label("IMPORTIN β", -2.19, -1.28, BLUE, 29)
        self.at("important beta")
        self.play(FadeIn(beta), run_time=0.43)
        self.play(beta.animate.set_x(-2.31), run_time=0.42)
        self.play(VGroup(tagged, alpha, beta).animate.shift(p(2.58, -0.38)), FadeOut(alpha_name),
                  run_time=1.17)
        self.at("at the pore")
        self.play(fg_contact(world), FadeIn(beta_name), run_time=1.16)
        nes = cargo(p(4.25, 0.80), "NES", ORANGE, 1.13)
        nes_name = label("LEUCINE-RICH NES", 4.35, 1.97, ORANGE, 29)
        self.at("Loosen rich export")
        self.play(FadeIn(nes, shift=LEFT * 0.47), run_time=0.75)
        self.play(FadeIn(nes_name), run_time=0.65)
        self.at("no known reader")
        self.play(FadeIn(label("?", 2.48, 0.62, YELLOW, 66)), run_time=0.82)
        self.finish()


def panel_cargo(name, x, y):
    return block(name, x, y, 2.04, 0.56, ORANGE)


def crm_trial_contents():
    more = VGroup(*[cup(x, -0.88, PURPLE, LEFT, 0.42) for x in (-4.14, -3.25, -2.36)])
    stimulating = VGroup()
    blocked = VGroup()
    for name, y in (("Rev", -1.60), ("U snRNA", -2.28)):
        stimulating.add(VGroup(cup(-5.81, y, PURPLE, LEFT, 0.48), panel_cargo(name, -4.46, y)))
        blocked.add(VGroup(cup(2.81, y, PURPLE, LEFT, 0.54), panel_cargo(name, 4.24, y),
                           stop(2.81, y, radius=0.30)))
    return more, stimulating, blocked


class S11Crm1(SpokenScene):
    def construct(self):
        world = cutaway(self)
        icons = method_icons()
        self.add(world, icons)
        unknown = label("?", 2.48, 0.62, YELLOW, 66)
        tagged = cargo(p(4.25, 0.80), "NES", ORANGE, 1.13)
        export_name = label("LEUCINE-RICH NES", 4.35, 1.97, ORANGE, 29)
        crm = cup(2.52, 0.91, PURPLE, LEFT, 1.13)
        crm_name = label("CRM1", 1.81, 1.98, PURPLE, 30)
        self.add(tagged, unknown, export_name)
        self.at("In 1997")
        self.play(FadeOut(export_name), run_time=0.85)
        self.at("and colleagues tested")
        self.play(swap(unknown, crm, run_time=0.78))
        self.play(crm.animate.shift(RIGHT * 0.64), FadeIn(crm_name), run_time=1.27)

        panels = crm_panels()
        left = VGroup(panels.left_frame, panels.left_head)
        right = VGroup(panels.right_frame, panels.right_head)
        more, exported, blocked = crm_trial_contents()
        path = VGroup(crm, tagged)
        self.at("extra CRM1")
        self.play(FadeOut(crm_name), FadeIn(left, shift=UP * 0.22),
                  path.animate.shift(DOWN * 0.05), run_time=0.70)
        self.play(LaggedStart(*[FadeIn(piece) for piece in more], lag_ratio=0.28), run_time=0.69)
        first = exported[0].copy().shift(RIGHT * 2.05)
        self.at("export of rev")
        self.play(FadeIn(first), run_time=0.4)
        self.play(first.animate.shift(LEFT * 2.05), path.animate.shift(LEFT * 2.25),
                  run_time=1.65, rate_func=linear)
        self.at("also stimulated export")
        second = exported[1].copy().shift(RIGHT * 2.05)
        self.play(FadeIn(second), run_time=0.60)
        self.play(second.animate.shift(LEFT * 2.05), path.animate.shift(LEFT * 4.82),
                  fg_contact(world), run_time=2.18, rate_func=linear)
        self.at("Leptomycin B inhibited")
        self.play(FadeOut(path), FadeIn(right, shift=UP * 0.22), run_time=0.66)
        self.play(FadeIn(blocked[0][:2]), FadeIn(blocked[1][:2]), run_time=0.56)
        self.at("both export pathways")
        self.play(Create(blocked[0][2]), Create(blocked[1][2]),
                  icons.sign.animate.set_fill(RED, 0.95), run_time=1.12)
        self.finish()


def test_tube_panel():
    shape = RoundedRectangle(corner_radius=0.22, width=10.85, height=4.63, stroke_width=3,
                             stroke_color=TEAL, fill_color=BG, fill_opacity=1).move_to(p(0, -0.10))
    name = label("TEST TUBE", 0, 1.80, TEAL, 31)
    return VGroup(shape, name)


def assembly_parts():
    receptor = cup(-3.20, 0.22, PURPLE, LEFT, 1.62)
    token = ran(p(-1.66, -1.30), True, 1.72, text=False)
    tagged = cargo(p(3.05, 0.34), "NES", ORANGE, 1.23)
    return receptor, token, tagged


class S12Binding(SpokenScene):
    def construct(self):
        world, icons = cutaway(self), method_icons(blocked=True)
        panels = crm_panels()
        inputs = crm_trial_contents()
        old = VGroup(panels, *inputs)
        self.add(world, icons, old)
        plate = test_tube_panel()
        receptor, token, tagged = assembly_parts()
        self.at("CRM1 ran GTP")
        self.play(FadeOut(old), run_time=0.38)
        self.play(FadeIn(plate[0]), FadeIn(receptor), run_time=0.45)
        self.play(FadeIn(token), FadeIn(plate[1]), run_time=0.49)
        token_name = label("RanGTP", -1.66, -1.97, GREEN, 28)
        self.play(FadeIn(token_name), run_time=0.37)
        self.at("and an export signal")
        self.play(FadeIn(tagged), run_time=0.78)
        self.at("formed a complex")
        self.play(receptor.animate.shift(RIGHT * 2.41), token.animate.shift(p(1.78, 0.23)), FadeOut(token_name),
                  tagged.animate.shift(LEFT * 2.47), run_time=0.95)
        summary_panel = RoundedRectangle(corner_radius=0.22, width=10.85, height=4.63, stroke_width=0,
                                         fill_color=BG, fill_opacity=1)
        summary_panel.move_to(plate[0])
        big = VGroup(cup(0, 0.73, PURPLE, LEFT, 1.20), label("CRM1", 0, 1.82, PURPLE, 32))
        plus = VGroup(*[cup(x, -1.34, PURPLE, LEFT, 0.63) for x in (-3.75, -2.91)])
        lmb = stop(1.12, -1.36, 0.33)
        small = VGroup(cup(3.01, -1.33, PURPLE, LEFT, 0.53),
                       ran(p(3.21, -1.58), text=False, scale=0.59),
                       cargo(p(3.50, -1.36), scale=0.56))
        items = VGroup(plus, lmb, small, label("MORE CRM1", -3.33, -2.02, PURPLE, 28),
                       label("LMB", 1.12, -2.02, RED, 28), label("COMPLEX", 3.33, -2.02, TEXT, 28))
        self.at("All three results")
        self.play(FadeOut(plate[1]), run_time=0.24)
        self.add(summary_panel)
        self.remove(plate[0], receptor, token, tagged)
        self.play(FadeIn(items), FadeIn(big), run_time=0.81)
        arrows = VGroup(*[Arrow(p(x, -0.82), p(x / 8, 0.02), buff=0.14,
                                 color=PURPLE, stroke_width=5, tip_length=0.18)
                          for x in (-3.30, 1.12, 3.30)])
        self.at("pointed at CRM1")
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.32), run_time=2.10)
        self.at("Together they made")
        highlight = SurroundingRectangle(big, color=PURPLE, stroke_width=4,
                                         corner_radius=0.15, buff=0.18)
        self.play(Create(highlight), run_time=1.18)
        self.at("than any one result")
        self.play(FadeOut(items), FadeOut(arrows), FadeOut(highlight), run_time=0.54)
        self.play(big.animate.shift(RIGHT * 3.11), run_time=0.63)
        self.play(FadeOut(summary_panel), run_time=0.36)
        self.finish()


def mutant_ran():
    circle = Circle(radius=0.35, color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.84)
    crack = VMobject(stroke_color=BG, stroke_width=4).set_points_as_corners(
        [p(-0.03, 0.31), p(-0.13, 0.07), p(0.06, 0.12), p(-0.05, -0.15), p(0.06, -0.31)])
    return VGroup(circle, crack)


class S13RanBlock(SpokenScene):
    def construct(self):
        world, field = cutaway(self), ran_field(self)
        green = field.nuclear
        self.add(world, field)
        high = label("NUCLEAR RanGTP", 3.77, 2.77, GREEN, 29)
        self.at("The same year")
        self.play(FadeIn(high), run_time=1.15)
        self.at("collapsed the RAN gradient")
        self.play(LaggedStart(*[g.animate.set_fill(GREEN, 0.15).set_stroke(GREEN, 2, 0.24)
                                for g in green], lag_ratio=0.18), run_time=2.18)
        injection = needle(4.36, 0.25, (1, 0), length=2.30)
        self.at("They injected")
        self.play(FadeIn(injection, shift=RIGHT * 0.22), FadeOut(high), run_time=0.52)
        names = ("RanGAP1", "RanBP1", "MUTANT RAN")
        phrases = ("rang a p1", "ranb p1", "or a defective")
        materials = (RoundedRectangle(corner_radius=0.1, width=0.62, height=0.51, stroke_width=0,
                                      fill_color=TEAL, fill_opacity=1),
                     RegularPolygon(5, radius=0.34, color=TEAL, stroke_width=0, fill_color=TEAL, fill_opacity=1),
                     mutant_ran())
        last_name = None
        for index, (name, phrase, material) in enumerate(zip(names, phrases, materials)):
            self.at(phrase)
            tag = label(name, 3.58, 0.94, TEAL if index < 2 else TEXT, 29)
            material.move_to(p(4.37, 0.25))
            self.add(material)
            self.play(material.animate.move_to(p(3.57, 0.25)), FadeIn(tag), run_time=0.49)
            self.play(LaggedStart(*[g.animate.set_fill(opacity=0).set_stroke(opacity=0)
                                    for g in green], lag_ratio=0.09), run_time=0.58)
            if index < 2:
                self.play(FadeOut(material), FadeOut(tag), run_time=0.28)
                for g in green:
                    g.set_fill(GREEN, 0.82).set_stroke(GREEN, 3, 1)
            last_name = tag
        self.at("could not stably hold")
        gtp = ran(p(3.58, -0.54), True, scale=0.84, text=False)
        self.play(FadeIn(gtp), run_time=0.32)
        self.play(gtp.animate.shift(p(1.10, -0.53)).set_opacity(0), run_time=0.90)
        self.play(FadeOut(injection), FadeOut(last_name), FadeOut(materials[-1]),
                  FadeIn(collapsed_label()), run_time=0.57)
        self.finish()


def stalled_complexes():
    return import_complex(-1.67, 0.69), export_complex(STALLED_EXPORT_X, -0.69, with_ran=False)


class S13bRanResults(SpokenScene):
    def construct(self):
        world, field = cutaway(self), ran_field(self)
        depleted = collapsed_label()
        self.add(world, field.cytoplasmic, depleted)
        self.at("All three treatments")
        lost = label("NUCLEAR RanGTP", 3.69, 2.72, GREEN, 35)
        self.play(FadeIn(lost), run_time=0.7)
        self.at("depleted nuclear")
        empty = VGroup(*[Circle(radius=0.37, color=GREEN, stroke_width=4)
                         .move_to(token).set_stroke(opacity=0.88)
                         for token in field.nuclear if -1.8 < token.get_y() < 2.0])
        self.play(LaggedStart(*[Create(slot) for slot in empty], lag_ratio=0.18), run_time=1.47)
        self.at("ran GTP")
        low = label("RanGTP DEPLETED", 3.69, 2.72, GREEN, 35)
        self.play(swap(lost, low, run_time=1.25))
        export_start_x = 5.12
        start_imp = import_complex(-5.18, 0.69)
        start_exp = export_complex(export_start_x, -0.69, with_ran=False)
        self.at("Major import and export")
        self.play(FadeOut(low), FadeOut(empty), FadeIn(start_imp), FadeIn(start_exp), run_time=0.53)
        self.play(start_imp.animate.shift(RIGHT * 3.51),
                  start_exp.animate.shift(LEFT * (export_start_x - STALLED_EXPORT_X)),
                  run_time=1.10, rate_func=smooth)
        self.at("pathways stopped")
        marks = VGroup(stop(-0.83, 1.50), stop(1.16, -1.80, radius=0.25))
        self.play(Create(marks), run_time=0.75)
        self.at("Export was more readily")
        sensitivity = boxed_label("EXPORT MORE SENSITIVE", PURPLE, size=28).move_to(p(3.76, 1.49))
        self.play(FadeIn(sensitivity), run_time=0.65)
        trace = SurroundingRectangle(start_exp, color=PURPLE, stroke_width=3,
                                     buff=0.14, corner_radius=0.16)
        self.play(Create(trace), run_time=0.94)
        self.finish()


class S14Return(SpokenScene):
    def construct(self):
        world, field = cutaway(self), ran_field(self)
        icons = method_icons(blocked=True)
        inward, outward = stalled_complexes()
        status = collapsed_label()
        self.add(world, field.cytoplasmic, inward, outward, status)
        self.at("None of these results")
        self.play(FadeOut(status), LaggedStart(*[FadeIn(g) for g in field.nuclear], lag_ratio=0.13),
                  run_time=1.18)
        token = ran(p(STALLED_EXPORT_X - 0.85, -1.39), scale=0.8, text=False)
        self.play(FadeIn(token), run_time=0.30)
        self.remove(token)
        outward.add(token)
        self.play(inward.animate.shift(RIGHT * 5.15 + DOWN * 0.33), outward.animate.shift(LEFT * 5.40),
                  fg_contact(world), run_time=1.90)
        self.at("Move it mutate it")
        self.play(FadeIn(icons[0]), run_time=0.40)
        self.at("mutate it block")
        self.play(FadeIn(icons[1]), run_time=0.43)
        self.at("block its reader")
        self.play(FadeIn(icons[2]), run_time=0.60)
        self.at("Each supports one claim")
        self.play(FadeOut(inward), FadeOut(outward), run_time=0.62)
        self.play(LaggedStart(*[Indicate(icon, scale_factor=1.04, color=YELLOW) for icon in icons],
                              lag_ratio=0.33), run_time=1.45)
        body = cargo(p(-4.20, -0.15), scale=1.38)
        puzzle = VGroup(body, label("?", -4.17, -0.20, BG, 51))
        plug = stop(-2.52, -0.13, 0.42)
        lmb = label("LMB", -2.52, -0.83, RED, 28)
        self.at("page's drug puzzle")
        self.play(FadeIn(puzzle), Create(plug), run_time=0.94)
        self.play(FadeIn(lmb), FadeIn(label("DRUG PUZZLE", -3.38, -2.62, YELLOW, 34)), run_time=0.64)
        self.finish()


class S15End(EndCard):
    LINE = "MOVE IT, MUTATE IT, BLOCK ITS READER: EACH SUPPORTS ONE CLAIM."
