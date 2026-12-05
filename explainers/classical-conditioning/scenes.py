"""Classical conditioning, from the pantry click to Pavlov's prediction test."""

from bp_parts import *

# Colour map: slate-white = neutral cues; orange = automatic trigger/response;
# blue = learned cues; gold = learned responses; muted grey = non-predictive cues.
NEUTRAL = TEXT
AUTOMATIC = "#FF9E57"
CUE = BLUE
LEARNED = GOLD
MUTED = GREY
SLATE = "#2B3749"
PROFILE = "#4B5D75"
PROFILE_EDGE = "#8295AF"
TITLE = "Classical Conditioning: Learning by Prediction"
LESSON = "Classical Conditioning"

CUE_SPOT = (-4.66, 0.64, 0)
MOUTH = (-1.08, 0.39, 0)
FOOD_SPOT = (-2.12, 0.36, 0)
RING = (0.93, 1.42, 0)
GLASS = (-1.08, -1.22, 0)


def point(x, y):
    return np.array([x, y, 0.0])


def contour(start, segments, fill, outline=None, width=2):
    shape = VMobject(fill_color=fill, fill_opacity=1, stroke_color=outline or fill,
                     stroke_width=width if outline else 0)
    shape.start_new_path(point(*start))
    for control_a, control_b, end in segments:
        shape.add_cubic_bezier_curve_to(point(*control_a), point(*control_b), point(*end))
    return shape.close_path()


def dog():
    """The dog, its jaw and its link stay in these coordinates between cuts."""
    body = contour((-1.33, 0.94), [
        ((-1.68, 1.03), (-1.64, 1.42), (-1.19, 1.48)),
        ((-0.82, 1.53), (-0.59, 1.55), (-0.32, 1.65)),
        ((-0.12, 2.26), (0.52, 2.72), (1.34, 2.66)),
        ((2.24, 2.71), (2.77, 2.04), (2.87, 1.37)),
        ((3.01, 0.34), (3.55, 0.18), (4.33, -0.42)),
        ((5.06, -0.98), (5.57, -1.60), (5.64, -2.44)),
        ((4.47, -2.50), (2.84, -2.48), (1.53, -2.43)),
        ((0.78, -1.87), (0.54, -1.02), (0.47, -0.16)),
        ((0.21, 0.40), (-0.10, 0.47), (-0.79, 0.43)),
        ((-1.09, 0.42), (-1.32, 0.52), (-1.33, 0.94)),
    ], PROFILE, PROFILE_EDGE, 3)
    ear = contour((1.92, 2.38), [
        ((2.56, 2.36), (2.80, 1.80), (2.73, 1.24)),
        ((2.71, 0.74), (2.40, 0.36), (2.07, 0.60)),
        ((1.78, 0.83), (1.73, 1.32), (1.68, 1.80)),
        ((1.63, 2.12), (1.72, 2.32), (1.92, 2.38)),
    ], "#38485E", PROFILE_EDGE, 1.8)
    nose = Ellipse(width=0.44, height=0.28, color=SLATE, fill_opacity=1, stroke_width=0)
    nose.move_to((-1.35, 1.23, 0))
    eye = Dot(point(-0.20, 1.77), radius=0.075, color=NEUTRAL)
    mouth = CubicBezier(point(-1.38, 0.83), point(-1.12, 0.70), point(-0.77, 0.71),
                        point(-0.53, 0.75)).set_stroke(SLATE, 3.5)
    ring = Circle(radius=0.56, color="#B7C7DA", stroke_width=2.5).move_to(RING)
    ring.set_fill(SLATE, opacity=1)
    return VGroup(body, ear, nose, eye, mouth, ring)


def bridge(strength=1.0, color=LEARNED):
    x, y, _ = RING
    return CubicBezier(point(x - 0.38, y + 0.12), point(x - 0.14, y + 0.40),
                       point(x + 0.06, y - 0.32), point(x + 0.38, y - 0.13)
                       ).set_stroke(color, 2.5 + 5.5 * strength, opacity=0.38 + 0.62 * strength)


def cue_panel():
    return RoundedRectangle(width=3.62, height=5.12, corner_radius=0.30,
                            stroke_color="#64748B", stroke_width=2.2,
                            fill_color=SLATE, fill_opacity=1).move_to((-4.57, 0.06, 0))


def lab_panel():
    frame = cue_panel()
    inner = RoundedRectangle(width=3.35, height=4.84, corner_radius=0.23,
                             stroke_color="#465771", stroke_width=1.6).move_to(frame)
    return VGroup(frame, inner)


def gauge():
    return RoundedRectangle(width=0.96, height=2.12, corner_radius=0.24,
                            stroke_color=PROFILE_EDGE, stroke_width=3.0,
                            fill_color=SLATE, fill_opacity=1).move_to(GLASS)


def level(amount, color=LEARNED):
    height = max(0.018, 1.87 * amount)
    return RoundedRectangle(width=0.70, height=height, corner_radius=min(0.14, height / 2),
                            stroke_width=0, fill_color=color, fill_opacity=1
                            ).move_to(point(GLASS[0], -2.155 + height / 2))


def drop(color=LEARNED):
    return contour((0, 0.23), [
        ((-0.03, 0.11), (-0.16, 0.01), (-0.16, -0.09)),
        ((-0.16, -0.29), (0.16, -0.29), (0.16, -0.09)),
        ((0.16, 0.01), (0.03, 0.11), (0, 0.23)),
    ], color)


def fill_gauge(scene, liquid, amount, color=LEARNED, run_time=1.7):
    """A drop runs from the jaw into the gauge, followed by the rising level."""
    bead = drop(color).scale(0.92).move_to(MOUTH)
    destination = point(GLASS[0], level(amount, color).get_top()[1] + 0.09)
    scene.play(FadeIn(bead, run_time=0.16))
    scene.play(bead.animate.move_to(destination), rate_func=rate_functions.ease_in_quad,
               run_time=run_time * 0.47)
    scene.play(FadeOut(bead), Transform(liquid, level(amount, color)), run_time=run_time * 0.53)


def world():
    return dog(), gauge(), scope_tag(size=28, color=TEXT)


def door():
    frame = RoundedRectangle(width=1.75, height=2.92, corner_radius=0.11,
                             stroke_color=NEUTRAL, fill_color=PROFILE, fill_opacity=1,
                             stroke_width=3).move_to(CUE_SPOT)
    inner = RoundedRectangle(width=1.41, height=2.54, corner_radius=0.08,
                             stroke_color=PROFILE_EDGE, stroke_width=2).move_to(frame)
    latch = RoundedRectangle(width=0.25, height=0.31, corner_radius=0.05,
                             stroke_width=0, fill_color=NEUTRAL, fill_opacity=1)
    latch.move_to(frame.get_center() + RIGHT * 0.55)
    return VGroup(frame, inner, latch)


def metronome(color=NEUTRAL, angle=-25 * DEGREES):
    shell = Polygon(point(-0.97, -1.18), point(0.97, -1.18), point(0.51, 1.37),
                    point(-0.51, 1.37), stroke_color=color, stroke_width=3.2,
                    fill_color=interpolate_color(ManimColor(SLATE), ManimColor(color), 0.45),
                    fill_opacity=1)
    rail = RoundedRectangle(width=0.92, height=1.80, corner_radius=0.22,
                            stroke_width=0, fill_color=SLATE, fill_opacity=1).shift(UP * 0.10)
    arm = VGroup(Line(point(0, -0.74), point(0, 0.88), color=color, stroke_width=4),
                 RoundedRectangle(width=0.29, height=0.34, corner_radius=0.06,
                                  stroke_width=0, fill_color=color, fill_opacity=1).shift(UP * 0.38),
                 Dot(point(0, -0.74), color=color, radius=0.10))
    arm.rotate(angle, about_point=point(0, -0.74))
    group = VGroup(shell, rail, arm).move_to(CUE_SPOT)
    group.arm = arm
    return group


def dish(at=FOOD_SPOT, size=0.72):
    bowl = contour((-0.78, 0.04), [
        ((-0.68, -0.56), (-0.43, -0.56), (0, -0.56)),
        ((0.43, -0.56), (0.68, -0.56), (0.78, 0.04)),
        ((0.34, 0.04), (-0.34, 0.04), (-0.78, 0.04)),
    ], "#935737", AUTOMATIC)
    mound = contour((-0.64, 0.04), [
        ((-0.46, 0.13), (-0.32, 0.37), (-0.09, 0.36)),
        ((0.24, 0.36), (0.33, 0.17), (0.63, 0.04)),
        ((0.26, 0.00), (-0.25, 0.00), (-0.64, 0.04)),
    ], AUTOMATIC)
    return VGroup(bowl, mound).scale(size).move_to(at)


def bag(color=CUE):
    package = Polygon(point(-0.86, -1.03), point(-0.94, -0.72), point(-0.72, 0.77),
                      point(-0.84, 1.12), point(0.84, 1.12), point(0.72, 0.77),
                      point(0.94, -0.72), point(0.86, -1.03), color=color,
                      stroke_width=3, fill_color=PROFILE, fill_opacity=1)
    seam = Line(point(-0.70, 0.84), point(0.70, 0.84), color=color, stroke_width=2.5)
    mark = Dot(radius=0.35, color=color)
    return VGroup(package, seam, mark).move_to(CUE_SPOT)


def treat(at=FOOD_SPOT):
    return RoundedRectangle(width=0.95, height=0.52, corner_radius=0.22,
                            stroke_width=0, fill_color=AUTOMATIC, fill_opacity=1
                            ).rotate(18 * DEGREES).move_to(at)


def coat(color=NEUTRAL):
    shell = Polygon(point(-0.37, 1.0), point(-0.87, 0.79), point(-1.10, -0.35),
                    point(-0.71, -0.45), point(-0.64, -0.16), point(-0.63, -1.0),
                    point(0.63, -1.0), point(0.64, -0.16), point(0.71, -0.45),
                    point(1.10, -0.35), point(0.87, 0.79), point(0.37, 1.0),
                    color=color, stroke_width=3.3, fill_color=PROFILE, fill_opacity=1)
    lapels = VMobject().set_points_as_corners([point(-0.37, 1.0), point(0, 0.17),
                                               point(0.37, 1.0)]).set_stroke(color, 3)
    seam = Line(point(0, 0.17), point(0, -0.94), color=color, stroke_width=2)
    return VGroup(shell, lapels, seam)


def bulb():
    lamp = Circle(radius=0.41, color=NEUTRAL, fill_color=PROFILE,
                  fill_opacity=1, stroke_width=3.2).shift(UP * 0.18)
    base = RoundedRectangle(width=0.34, height=0.30, corner_radius=0.07,
                            stroke_width=0, fill_color=NEUTRAL, fill_opacity=1).shift(DOWN * 0.28)
    rays = VGroup(*[Line(UP * 0.54, UP * 0.70, color=NEUTRAL, stroke_width=2.5)
                    .rotate(i * 45 * DEGREES, about_point=ORIGIN) for i in (-2, -1, 0, 1, 2)])
    return VGroup(lamp, base, rays)


def footprint(at, angle):
    sole = Ellipse(width=0.36, height=0.57, fill_color=NEUTRAL, fill_opacity=1, stroke_width=0)
    heel = Ellipse(width=0.24, height=0.20, fill_color=NEUTRAL, fill_opacity=1, stroke_width=0)
    heel.next_to(sole, DOWN, buff=0.08)
    return VGroup(sole, heel).rotate(angle).move_to(at)


def sound_wave(color, at):
    arcs = VGroup(*[Arc(radius=r, start_angle=-PI / 3, angle=2 * PI / 3,
                         stroke_width=14.0, color=color) for r in (0.30, 0.59, 0.88)])
    return arcs.move_to(at)


def sound(scene, color=CUE, run_time=1.25):
    signal = sound_wave(color, (-3.28, 1.25, 0))
    scene.play(FadeIn(signal), run_time=0.2)
    scene.play(signal.animate.move_to(point(-0.21, 1.62)), rate_func=linear, run_time=run_time * 0.74)
    scene.play(FadeOut(signal, shift=RIGHT * 0.12), run_time=max(0.13, run_time * 0.26 - 0.2))


def link_path(color):
    """An activation trace from the link to the jaw, separate from the cue wave."""
    return CubicBezier(point(0.52, 1.34), point(0.30, 0.94), point(0.02, 0.70),
                       point(-0.86, 0.78)).set_stroke(color, 8)


def tick(scene, metro, run_time=0.65):
    swing = Rotate(metro.arm, 46 * DEGREES, about_point=metro.arm[-1].get_center())
    scene.play(swing, rate_func=there_and_back, run_time=run_time)


def heading(words, color=TEXT):
    return fit_text(words, max_w=10.5, size=36, min_size=28, color=color).move_to((-0.75, 3.20, 0))


def cue_label(words, color=TEXT):
    return T(words, 30, color, line_spacing=0.86).move_to((-4.57, -1.67, 0))


def metronome_label():
    return cue_label("CS: metronome\nalone", CUE)


def response_label(words, color=TEXT):
    return T(words, 30, color).move_to((0.63, -3.10, 0))


def trial_ribbon():
    return Line(point(-5.95, -3.28), point(3.97, -3.28), color=PROFILE_EDGE, stroke_width=2.5)


def event(x, color):
    return Dot(point(x, -3.28), color=color, radius=0.133)


def pantry():
    pet, tube, tag = world()
    return pet, tube, tag, cue_panel(), door(), trial_ribbon()


class S00Hook(SpokenScene, TitleCard):
    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        pet, tube, tag, panel, latch, ribbon = pantry()
        liquid = level(0)
        question = heading("Why drool at a click?", LEARNED)
        click_mark, saliva_mark = event(-4.65, CUE), event(-0.90, LEARNED)
        self.add(panel, latch, pet, tube, liquid, tag, ribbon, question)
        self.at("pantry door click", lead=0.07)
        self.play(latch[0].animate.set_fill("#798DA9"), FadeIn(click_mark), run_time=0.53)
        sound(self, run_time=1.18)
        self.at("starts drooling", lead=-0.07)
        link = bridge()
        self.play(Create(link), latch[0].animate.set_fill(PROFILE), run_time=0.55)
        self.add(saliva_mark)
        fill_gauge(self, liquid, 0.64, run_time=2.1)
        self.at("door latch has")
        self.play(latch[0].animate.set_fill("#8196B2"), latch[-1].animate.set_fill(CUE),
                  run_time=0.75)
        self.play(latch[0].animate.set_fill(PROFILE), latch[-1].animate.set_fill(NEUTRAL),
                  run_time=0.75)
        self.at("a plane sound")
        sound(self, run_time=1.75)
        self.at("automatic body reaction")
        fill_gauge(self, liquid, 0.85, run_time=1.53)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        pet, tube, tag, panel, latch, ribbon = pantry()
        self.add(panel, latch, ribbon, event(-4.65, CUE), event(-0.90, LEARNED),
                 pet, tube, level(0.85), bridge(), tag)
        title = T("Classical Conditioning:", 49, font=TITLE_FONT)
        subtitle = T("Learning by Prediction", 32, color=NEUTRAL)
        title.move_to((-0.75, 3.25, 0))
        subtitle.move_to((-0.70, -2.90, 0))
        self.play(FadeIn(title), FadeIn(subtitle), run_time=0.40)
        self.wait(self.narration_s - self.elapsed())


class S02PavlovLab(SpokenScene):
    def construct(self):
        pet, tube, tag, panel, latch, ribbon = pantry()
        liquid = level(0.85)
        link = bridge()
        metro = metronome()
        chamber = lab_panel()
        name = heading("Ivan Pavlov")
        self.add(panel, latch, pet, tube, liquid, link, tag)
        self.at("russian physiologist", lead=0)
        self.play(FadeOut(latch), FadeOut(link), FadeIn(name), run_time=0.65)
        self.play(ReplacementTransform(panel, chamber), Transform(liquid, level(0)),
                  run_time=1.50)
        self.at("studying digestion")
        self.play(FadeOut(chamber), run_time=1.0)
        measure = Dot(point(-0.80, 0.37), radius=0.064, color=AUTOMATIC)
        self.at("in awake dogs")
        self.play(FadeIn(measure), run_time=0.55)
        self.at("through a small opening")
        measure_trace = CubicBezier(point(-0.82, 0.33), point(-0.83, 0.03), point(-1.07, 0.15),
                                    point(-1.08, -0.09)).set_stroke(AUTOMATIC, 8)
        specimen = drop(AUTOMATIC).scale(3.6).move_to(CUE_SPOT)
        self.play(Create(measure_trace), GrowFromCenter(specimen), run_time=1.32)
        self.at("counted saliva drops")
        count = response_label("Drops and time to first")
        self.play(FadeOut(name), FadeIn(count), FadeOut(measure_trace), run_time=0.43)
        fill_gauge(self, liquid, 0.36, AUTOMATIC, run_time=1.18)
        self.at("timed the first")
        fill_gauge(self, liquid, 0.65, AUTOMATIC, run_time=1.5)
        self.at("dogs drooled at", lead=0.30)
        self.play(FadeOut(count), FadeOut(measure), FadeOut(specimen),
                  Transform(liquid, level(0)), run_time=0.50)
        tracks = VGroup(footprint((-5.05, -0.26, 0), -0.33),
                        footprint((-4.28, 0.55, 0), -0.42))
        lab_coat = coat().scale(0.82).move_to((-4.58, 0.40, 0))
        self.at("footsteps and")
        self.play(LaggedStart(*[FadeIn(print_) for print_ in tracks], lag_ratio=0.65),
                  run_time=0.94)
        self.at("lab coats", lead=0)
        self.play(swap(tracks, lab_coat, 0.65))
        fill_gauge(self, liquid, 0.47, run_time=1.40)
        self.at("built soundproof rooms")
        self.play(FadeOut(lab_coat), Transform(liquid, level(0)), run_time=0.64)
        self.play(FadeIn(chamber), run_time=1.15)
        self.at("tested a metronome")
        self.play(FadeIn(metro), run_time=0.47)
        tick(self, metro, 0.60)
        self.at("with meat powder", lead=0.1)
        food = dish((-4.57, -1.02, 0))
        meat = T("Meat powder", 30, AUTOMATIC).move_to((-4.57, -1.95, 0))
        self.play(FadeIn(food), run_time=0.33)
        self.play(FadeIn(meat), run_time=0.35)
        self.finish()


class S03Unconditioned(SpokenScene):
    def construct(self):
        pet, tube, tag = world()
        metro, chamber = metronome(), lab_panel()
        food = dish((-4.57, -1.02, 0))
        meat = T("Meat powder", 30, AUTOMATIC).move_to((-4.57, -1.95, 0))
        liquid = level(0, AUTOMATIC)
        self.add(chamber, metro, food, meat, pet, tube, liquid, tag)
        self.at("name the two parts")
        self.play(FadeOut(metro), FadeOut(meat), food.animate.move_to((-4.57, 0.30, 0)),
                  run_time=1.03)
        trigger = cue_label("Stimulus · trigger", AUTOMATIC)
        reaction = response_label("Response · reaction", AUTOMATIC)
        self.at("stimulus is the trigger")
        self.play(FadeIn(trigger), run_time=0.55)
        self.play(food.animate.move_to(FOOD_SPOT), run_time=1.30)
        self.at("response is the reaction")
        self.play(FadeIn(reaction), run_time=0.48)
        fill_gauge(self, liquid, 0.30, AUTOMATIC, run_time=1.76)
        self.at("unconditioned means automatic")
        note = heading("Automatic and unlearned", AUTOMATIC)
        self.play(FadeIn(note), run_time=0.70)
        reflex = bridge(1, AUTOMATIC)
        self.play(Create(reflex), run_time=1.05)
        self.play(food.animate.move_to((-4.35, -0.03, 0)), FadeOut(reflex),
                  Transform(liquid, level(0, AUTOMATIC)), run_time=0.73)
        self.at("meat powder in the mouth")
        self.play(FadeOut(note), food.animate.move_to(FOOD_SPOT), run_time=1.02)
        self.play(Create(reflex), pet[-1].animate.set_fill("#9B542C"), run_time=0.45)
        self.at("unconditioned stimulus or", lead=0)
        us = cue_label("US: meat\npowder", AUTOMATIC)
        self.play(swap(trigger, us, 0.68))
        self.at("stimulus or us", lead=0)
        self.play(pet[-1].animate.set_fill(SLATE), run_time=0.67)
        self.at("drooling to that food")
        fill_gauge(self, liquid, 0.82, AUTOMATIC, run_time=1.80)
        self.at("unconditioned response or", lead=0.02)
        ur = response_label("UR: automatic saliva", AUTOMATIC)
        self.play(swap(reaction, ur, 0.75))
        self.at("before pairing", lead=0.35)
        self.play(FadeOut(food), FadeOut(us), FadeOut(ur), FadeOut(reflex),
                  Transform(liquid, level(0)), FadeIn(metro), run_time=0.82)
        self.at("the metronome draws")
        self.play(metro[0].animate.set_fill("#C1CDDE"), run_time=0.56)
        sound(self, NEUTRAL, run_time=0.68)
        self.at("no saliva", lead=0)
        self.play(FadeIn(response_label("No drooling from sound")),
                  metro[0].animate.set_fill(metronome()[0].get_fill_color()), run_time=0.71)
        self.finish()


def acquisition_ribbon():
    """Qualitative response ranks, derived from successively stronger narrated trials."""
    starts = [-4.68, -1.46, 1.76]
    pairs = [VGroup(event(x, NEUTRAL), event(x + 0.48, AUTOMATIC)) for x in starts]
    response = [point(x + 0.70, -3.02 + 0.22 * rank) for rank, x in enumerate(starts)]
    rise = [Line(a, b, color=LEARNED, stroke_width=4) for a, b in zip(response, response[1:])]
    dots = [Dot(p, color=LEARNED, radius=0.082) for p in response]
    return trial_ribbon(), pairs, rise, dots


class S04Acquisition(SpokenScene):
    def construct(self):
        pet, tube, tag = world()
        metro, chamber = metronome(), lab_panel()
        none = response_label("No drooling from sound")
        liquid = level(0)
        ribbon, pairs, rise, dots = acquisition_ribbon()
        self.add(chamber, metro, pet, tube, tag, liquid, none)
        self.at("next comes acquisition")
        self.play(FadeOut(none), FadeIn(heading("Acquisition", LEARNED)), run_time=0.65)
        self.play(Create(ribbon), run_time=0.70)
        link = bridge(0.18)
        for index, (phrase, target, strength) in enumerate([
            ("repeated pairings build", 0.25, 0.18),
            ("pavlov sounded the metronome", 0.46, 0.53),
            ("strengthening the reaction", 0.74, 1.0),
        ]):
            self.at(phrase, lead=0.42)
            tick(self, metro, 0.47)
            self.play(FadeIn(pairs[index][0]), run_time=0.19)
            sound(self, NEUTRAL if index == 0 else CUE, run_time=0.68)
            food = dish()
            self.play(FadeIn(food, shift=RIGHT * 0.94),
                      FadeIn(pairs[index][1]), run_time=0.52)
            marks = [FadeIn(dots[index])]
            if index:
                marks.append(Create(rise[index - 1]))
            self.play(Create(link) if index == 0 else Transform(link, bridge(strength)),
                      Transform(liquid, level(target, AUTOMATIC)), *marks, run_time=0.65)
            self.play(FadeOut(food), run_time=0.36)
            if index == 0:
                self.at("conditioned means learned")
                self.play(Transform(metro, metronome("#A7DBE6")), run_time=1.48)
            elif index == 1:
                self.play(Transform(metro, metronome(CUE)), run_time=0.65)
        self.at("a puppy learns", lead=0.0)
        excitement = response_label("Excitement", LEARNED)
        bag_icon = bag()
        self.play(FadeOut(ribbon), *[FadeOut(m) for m in [*pairs, *rise, *dots]],
                  ReplacementTransform(metro, bag_icon), Transform(liquid, level(0.28)),
                  run_time=0.79)
        self.play(FadeIn(excitement), run_time=0.34)
        self.at("bag's rustle", lead=0.30)
        sound(self, run_time=0.88)
        self.play(Transform(liquid, level(0.76)), run_time=0.55)
        self.at("a treat", lead=0.14)
        snack = treat()
        self.play(FadeIn(snack), run_time=0.27)
        self.play(FadeOut(snack), FadeOut(excitement), ReplacementTransform(bag_icon, metronome(CUE)),
                  Transform(liquid, level(0)), run_time=0.55)
        self.finish()


class S05CueAloneAndRule(SpokenScene):
    def construct(self):
        pet, tube, tag = world()
        metro, link, liquid = metronome(CUE), bridge(), level(0)
        self.add(lab_panel(), metro, pet, tube, tag, liquid, link)
        self.at("tested the metronome", lead=0.50)
        self.play(metro[0].animate.set_fill("#64AFC3"), run_time=0.43)
        tick(self, metro, 0.45)
        sound(self, run_time=1.48)
        self.at("no food in sight")
        # The wave reaches the existing link without an orange food event.
        trace = link_path(LEARNED)
        self.play(Create(trace), pet[-1].animate.set_fill("#568496"), run_time=1.04)
        self.play(Transform(liquid, level(0.32)), run_time=0.95)
        self.at("now that sound")
        cue_text = metronome_label()
        self.play(FadeIn(cue_text), metro[0].animate.set_fill("#386275"), run_time=1.28)
        self.at("the saliva it triggered", lead=0.45)
        fill_gauge(self, liquid, 0.66, run_time=1.76)
        self.at("conditioned response or", lead=0.08)
        self.play(FadeIn(response_label("CR: learned saliva", LEARNED)), run_time=0.66)
        self.at("response or cr", lead=0)
        self.play(FadeOut(trace), Transform(liquid, level(0.77)),
                  pet[-1].animate.set_fill(SLATE), run_time=0.86)
        self.at("neutral cue reliably")
        rule = heading("Reliable prediction → early response", LEARNED)
        self.play(FadeIn(rule), run_time=0.78)
        self.at("predicts an automatic trigger")
        self.play(metro[0].animate.set_fill(metronome(CUE)[0].get_fill_color()), run_time=1.34)
        self.at("the brain learns")
        self.play(pet[-1].animate.set_fill("#A97539"), run_time=0.87)
        self.at("respond in advance")
        self.play(Transform(liquid, level(0.91)), run_time=0.95)
        self.finish()


MEALS = (-4.13, -2.75)


def prediction_diagram():
    """Two cue tracks and a shared meal track, from left to right."""
    frame = RoundedRectangle(width=4.66, height=4.73, corner_radius=0.25,
                             fill_color=SLATE, fill_opacity=1, stroke_color=PROFILE_EDGE,
                             stroke_width=2).move_to((-4.13, 0.21, 0))
    top = Line(point(-4.77, 1.35), point(-2.12, 1.35), color=PROFILE_EDGE, stroke_width=2)
    bottom = RoundedRectangle(width=2.68, height=0.26, corner_radius=0.13,
                              stroke_width=0, fill_opacity=1, fill_color=NEUTRAL
                              ).move_to((-3.44, 0.18, 0))
    meal_line = Line(point(-4.77, -1.05), point(-2.12, -1.05), color=PROFILE_EDGE, stroke_width=2)
    meals = VGroup(*[dish((x, -1.05, 0), size=0.47) for x in MEALS])
    coat_icon = coat().scale(0.46).move_to((-5.58, 1.35, 0))
    light_icon = bulb().scale(0.78).move_to((-5.58, 0.18, 0))
    food_icon = dish((-5.58, -1.05, 0), size=0.49)
    coat_marks = VGroup(*[RoundedRectangle(width=0.30, height=0.48, corner_radius=0.10,
                                            stroke_width=0, fill_opacity=1, fill_color=NEUTRAL)
                          .move_to((x - 0.24, 1.35, 0)) for x in MEALS])
    alignments = VGroup(*[DashedLine(point(x, 1.09), point(x, -0.76), dash_length=0.10,
                                    stroke_width=4, color=PROFILE_EDGE) for x in MEALS])
    return frame, VGroup(top, coat_icon, coat_marks), VGroup(light_icon, bottom), VGroup(
        meal_line, food_icon, meals), alignments


def predict_card():
    card = question_card("Which becomes a CS?", ["Lab coat", "Room light"],
                         y=3.18, size=36, chip_size=30, color=LEARNED)
    card.chips.move_to((-3.99, -3.10, 0))
    for chip_ in card.chips:
        chip_[0].stretch_to_fit_height(0.91).set_fill("#536D89", opacity=1)
    return card


class S06Predict(SpokenScene):
    def construct(self):
        pet, tube, tag = world()
        chamber, metro, link, liquid = lab_panel(), metronome(CUE), bridge(), level(0.91)
        pet[-1].set_fill("#A97539")
        cue_text = metronome_label()
        response_text = response_label("CR: learned saliva", LEARNED)
        rule = heading("Reliable prediction → early response", LEARNED)
        frame, top, bottom, food, align = prediction_diagram()
        self.add(chamber, metro, pet, tube, tag, link, liquid, cue_text, response_text, rule)
        self.at("test what drives")
        self.play(FadeOut(metro), FadeOut(link), FadeOut(cue_text), FadeOut(response_text),
                  FadeOut(rule), Transform(liquid, level(0)), pet[-1].animate.set_fill(SLATE),
                  run_time=0.70)
        self.play(ReplacementTransform(chamber, frame), run_time=0.60)
        self.at("imagine a lab coat", lead=0.50)
        self.play(FadeIn(top[1]), Create(top[0]), run_time=0.95)
        self.at("only right before")
        self.play(FadeIn(top[2][0]), run_time=0.39)
        self.play(FadeIn(food[2][0]), FadeIn(food[1]), Create(food[0]), run_time=0.56)
        self.play(FadeIn(top[2][1]), run_time=0.32)
        self.play(FadeIn(food[2][1]), run_time=0.35)
        self.at("room light stays on", lead=0.45)
        self.play(FadeIn(bottom[0]), run_time=0.45)
        full_light = bottom[1].copy()
        bottom[1].stretch_to_fit_width(0.06, about_edge=LEFT)
        self.add(bottom[1])
        self.play(Transform(bottom[1], full_light), rate_func=linear, run_time=1.95)
        self.at("all day without food")
        no_food_gap = RoundedRectangle(width=0.63, height=1.36, corner_radius=0.10,
                                        fill_color=NEUTRAL, fill_opacity=0.76, stroke_width=0
                                        ).move_to((-3.45, -0.65, 0))
        no_food = T("No food", 30, TEXT).move_to((-3.45, -1.73, 0))
        self.play(FadeIn(no_food_gap), FadeIn(no_food), run_time=0.78)
        self.at("both appear at")
        self.play(FadeOut(no_food_gap), FadeOut(no_food), run_time=0.36)
        meal_windows = VGroup(*[Rectangle(width=0.56, height=1.89, color=AUTOMATIC,
                                          stroke_width=0, fill_opacity=0.58
                                          ).move_to((x, 0.08, 0)) for x in MEALS])
        self.play(Create(align), FadeIn(meal_windows), run_time=0.66)
        self.play(FadeOut(meal_windows), run_time=0.40)
        self.at("which cue becomes", lead=0.75)
        card = predict_card()
        self.play(FadeIn(card.question), run_time=0.59)
        self.at("conditioned stimulus for")
        self.play(FadeIn(card.chips[0]), run_time=0.68)
        self.at("for salivation", lead=-1.40)
        self.play(FadeIn(card.chips[1]), rate_func=linear, run_time=0.60)
        self.finish()


class S07PredictPause(NarratedScene):
    def construct(self):
        self.add(*prediction_diagram(), *world(), level(0), predict_card())
        self.wait(self.narration_s)


def timing_marks():
    rail = Line(point(-5.82, -3.19), point(3.70, -3.19), color=PROFILE_EDGE, stroke_width=2.7)
    cue = Dot(point(-1.28, -3.19), radius=0.12, color=CUE)
    trigger = Dot(point(0.36, -3.19), radius=0.12, color=AUTOMATIC)
    return rail, cue, trigger


class S08RevealContingency(SpokenScene):
    def construct(self):
        pet, tube, tag = world()
        liquid = level(0)
        frame, top, bottom, food, align = prediction_diagram()
        card = predict_card()
        self.add(frame, top, bottom, food, align, pet, tube, tag, liquid, card.question, card.chips)
        self.at("the coat predicts food", lead=0)
        selected = boxed_label("Lab coat", CUE, size=30, fill_opacity=0.33)
        selected.move_to(card.chips[0])
        self.play(swap(card.chips[0], selected, 0.46),
                  Transform(top[1], coat(CUE).scale(0.46).move_to(top[1])),
                  top[2].animate.set_fill(CUE), run_time=0.60)
        link = bridge()
        self.play(Create(link), run_time=0.49)
        fill_gauge(self, liquid, 0.58, run_time=1.18)
        self.at("the steady light")
        lamp, base, rays = bottom[0]
        self.play(lamp.animate.set_stroke(MUTED), base.animate.set_fill(MUTED),
                  rays.animate.set_stroke(MUTED), bottom[1].animate.set_fill(MUTED),
                  run_time=1.27)
        self.at("it gives no warning")
        no_warning = T("No warning", 29, TEXT).move_to((-4.19, -0.47, 0))
        self.play(FadeOut(align), run_time=0.37)
        self.play(FadeIn(no_warning), card.chips[1][0].animate.set_fill(SLATE), run_time=0.82)
        self.at("sharing a moment")
        briefly_shared = VGroup(*[RoundedRectangle(width=0.43, height=1.05, corner_radius=0.11,
                                                   fill_color=MUTED, fill_opacity=0.64,
                                                   stroke_width=0).move_to((x, -0.39, 0))
                                  for x in MEALS])
        self.play(FadeOut(no_warning), run_time=0.29)
        self.play(FadeIn(briefly_shared), run_time=0.98)
        self.at("learning depends on")
        coat_icon = coat(CUE).move_to(CUE_SPOT)
        chamber = lab_panel()
        self.play(FadeOut(card.question), FadeOut(selected), FadeOut(card.chips[1]),
                  FadeOut(top), FadeOut(bottom), FadeOut(food), FadeOut(briefly_shared),
                  ReplacementTransform(frame, chamber), run_time=0.79)
        self.play(FadeIn(coat_icon), FadeIn(heading("Contingency: reliable prediction", CUE)),
                  run_time=0.56)
        rail, cue, trigger = timing_marks()
        self.at("how reliably a cue")
        self.play(Create(rail), run_time=1.08)
        self.at("predicts an outcome")
        self.play(FadeIn(cue), coat_icon[0].animate.set_fill("#1F3448"), run_time=0.94)
        self.play(FadeIn(trigger), run_time=0.51)
        self.at("timing follows prediction")
        pulse = Dot(point(-3.20, -3.19), radius=0.25, color=CUE)
        self.play(FadeIn(pulse), coat_icon[0].animate.set_fill(PROFILE), run_time=0.96)
        self.at("cues work best")
        self.play(pulse.animate.move_to(cue), rate_func=linear, run_time=0.68)
        self.at("just before the trigger")
        next_food = dish()
        self.play(Indicate(trigger, color=AUTOMATIC, scale_factor=1.45),
                  FadeIn(next_food), FadeOut(pulse), run_time=0.77)
        self.finish()


def human(tense=False):
    shoulder = -0.45 if tense else -0.82
    throat, under_chin = (-0.41, -0.33) if tense else (-0.56, -0.47)
    nape, back_of_neck = (-0.26, -0.39) if tense else (-0.37, -0.54)
    body = contour((3.54, -2.30), [
        ((3.58, -1.34), (4.00, shoulder), (4.55, shoulder)),
        ((4.68, throat), (4.75, under_chin), (4.76, -0.26)),
        ((4.40, -0.37), (4.17, -0.17), (4.19, 0.18)),
        ((3.82, 0.22), (3.90, 0.40), (4.12, 0.68)),
        ((4.01, 1.43), (4.39, 2.00), (5.12, 1.95)),
        ((5.86, 1.96), (6.11, 1.32), (5.99, 0.84)),
        ((5.95, 0.47), (5.62, 0.14), (5.56, -0.12)),
        ((5.56, nape), (5.56, back_of_neck), (5.62, shoulder)),
        ((6.19, shoulder), (6.46, -1.38), (6.49, -2.30)),
        ((5.60, -2.42), (4.46, -2.42), (3.54, -2.30)),
    ], "#596B85" if tense else PROFILE, PROFILE_EDGE, 2.7)
    eye = Dot(point(4.36, 0.91), radius=0.061, color=NEUTRAL)
    return VGroup(body, eye)


class S09ScopeAndHumans(SpokenScene):
    def construct(self):
        pet, tube, tag = world()
        link, liquid = bridge(), level(0.58)
        coat_icon = coat(CUE).move_to(CUE_SPOT)
        rail, cue, trigger = timing_marks()
        contingency = heading("Contingency: reliable prediction", CUE)
        food = dish()
        self.add(lab_panel(), coat_icon, pet, tube, tag, link, liquid, rail, cue, trigger,
                 contingency, food)
        self.at("classical conditioning builds")
        self.play(FadeOut(rail), FadeOut(cue), FadeOut(trigger),
                  FadeOut(food), FadeOut(contingency), run_time=0.58)
        self.at("automatic advance reaction")
        reaction = heading("Automatic advance reaction", LEARNED)
        self.play(FadeIn(reaction), run_time=0.60)
        fill_gauge(self, liquid, 0.83, run_time=1.64)
        self.at("reaches far beyond")
        person = human()
        paired_dog = pet.copy().scale(0.68).move_to((0.83, 0.15, 0))
        self.play(Transform(pet, paired_dog), FadeOut(link), FadeOut(reaction), run_time=0.94)
        self.play(FadeIn(person), run_time=0.63)
        self.at("people also feel")
        food_icon = bag(CUE)
        self.play(ReplacementTransform(coat_icon, food_icon), Transform(liquid, level(0.39)),
                  run_time=0.60)
        self.at("mouths water")
        human_drop = drop().scale(0.62).move_to((4.11, -0.12, 0))
        self.play(FadeIn(human_drop), Transform(liquid, level(0.70)), run_time=1.16)
        self.at("at sounds linked", lead=1.10)
        neutral_sound = sound_wave(CUE, CUE_SPOT).scale(2.1)
        self.play(swap(food_icon, neutral_sound, 0.64), FadeOut(human_drop), run_time=0.64)
        self.play(Transform(liquid, level(0)), run_time=0.38)
        self.at("sounds linked with discomfort")
        wave = sound_wave(CUE, (2.91, 0.93, 0))
        self.play(FadeIn(wave, shift=RIGHT * 0.20), run_time=0.47)
        self.play(Transform(person, human(tense=True)), FadeOut(wave, shift=RIGHT * 0.18),
                  run_time=0.95)
        self.at("modern psychology emphasizes")
        self.play(Transform(person, human()), run_time=0.73)
        self.at("how reliably cues signal")
        prediction = heading("What the cue predicts", CUE)
        self.play(FadeIn(prediction), run_time=0.61)
        junction = point(-0.55, 2.23)
        path = VGroup(CubicBezier(point(-3.77, 1.48), point(-2.60, 2.17),
                                  point(-1.74, 2.23), junction),
                      CubicBezier(junction, point(0.08, 2.26), point(0.74, 2.42),
                                  point(1.03, 2.18)),
                      CubicBezier(junction, point(1.11, 2.42), point(3.52, 2.50),
                                  point(4.56, 2.12))).set_stroke(CUE, 3.7)
        self.play(Create(path.set_stroke(width=7)), run_time=1.85)
        self.finish()


class S10Return(SpokenScene):
    def construct(self):
        pet, tube, tag, panel, latch, ribbon = pantry()
        liquid = level(0)
        click, drool, kibble = event(-4.65, CUE), event(-0.90, LEARNED), event(2.92, AUTOMATIC)
        self.add(panel, latch, pet, tube, liquid, tag, ribbon)
        self.at("pantry click makes", lead=0.42)
        wave = sound_wave(CUE, (-3.43, 1.25, 0))
        self.play(FadeIn(click), latch[-1].animate.set_fill(CUE),
                  latch[0].animate.set_fill("#7799B5"), run_time=0.60)
        self.play(Create(wave), run_time=0.88)
        click_label = cue_label("CS: pantry click", CUE).shift(DOWN * 0.23)
        self.at("by reliably signaling")
        self.play(wave.animate.move_to((-0.23, 1.57, 0)), FadeIn(click_label),
                  rate_func=linear, run_time=1.50)
        self.at("a plain sound")
        link = bridge()
        signal_path = link_path(LEARNED)
        self.play(Create(link), FadeOut(wave), latch[0].animate.set_fill(PROFILE),
                  pet[-1].animate.set_fill("#376070"), run_time=0.79)
        self.play(Create(signal_path), run_time=0.63)
        self.at("makes the dog drool", lead=0.52)
        self.play(FadeIn(drool), run_time=0.21)
        fill_gauge(self, liquid, 0.78, run_time=1.54)
        early = T("CR: early drooling", 30, LEARNED).move_to((1.04, -2.79, 0))
        self.play(FadeIn(early), run_time=0.49)
        self.at("across animals and people")
        food = dish()
        self.play(FadeIn(food, shift=RIGHT * 0.78), FadeIn(kibble), FadeOut(signal_path),
                  run_time=0.72)
        self.at("predictive cues prepare")
        arc = ArcBetweenPoints(point(-4.48, -3.18), point(-1.07, -3.18), angle=-PI / 6,
                               color=LEARNED, stroke_width=11)
        self.play(Create(arc), Transform(liquid, level(0.93)),
                  pet[-1].animate.set_fill(SLATE), run_time=1.25)
        self.at("ahead of time")
        self.play(FadeOut(arc), run_time=0.56)
        self.at("dog reflexes alone", lead=0.35)
        self.play(FadeOut(early), FadeOut(click_label), FadeOut(food),
                  FadeOut(ribbon), FadeOut(click), FadeOut(drool), FadeOut(kibble), run_time=0.67)
        self.at("explain complex human choices", lead=0.68)
        limit = heading("Limits of dog reflexes")
        self.play(FadeIn(limit), FadeOut(link), FadeOut(tube), FadeOut(liquid),
                  Transform(pet, pet.copy().scale(0.68).move_to((0.83, -0.37, 0))), run_time=0.85)
        self.play(FadeIn(human()), run_time=0.66)
        self.finish()


class S11End(EndCard):
    LINE = "When a neutral cue predicts an automatic trigger, reactions start early."
