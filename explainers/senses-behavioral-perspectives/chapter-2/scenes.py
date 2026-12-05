"""How Hearing, Body Senses, and Flavor Work.

Color map shared with the vision film: dark slate theater and slate anatomy,
gold external inputs, cyan incoming neural signals, violet perception and
reports, mint guided movement. Anatomy and wave motion are schematic.
"""
from bp_parts import *


CYAN = BLUE
VIOLET = "#A888E0"
MINT = "#83DFC0"
DARK_SLATE = "#252D3B"
FLOOR = "#353F50"
SLATE = "#4B596F"
EDGE = "#8292AC"
INSET = "#303B50"
SHADOW = "#19212D"
QUESTION = "What moves inside?"


def point(x, y):
    return np.array([x, y, 0.0])


def shape(vertices, fill=SLATE, edge=EDGE, stroke=3, smooth=False):
    if smooth:
        outline = VMobject()
        outline.set_points_smoothly([point(*v) for v in [*vertices, vertices[0]]])
        return outline.set_fill(fill, 1).set_stroke(edge, stroke)
    return Polygon(*(point(*v) for v in vertices), fill_color=fill, fill_opacity=1,
                   stroke_color=edge, stroke_width=stroke)


def route(vertices, color=EDGE, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(
        [point(*vertex) for vertex in vertices]
    )


def oval(x, y, w, h, fill=SLATE, edge=EDGE, stroke=3):
    return Ellipse(width=w, height=h, fill_color=fill, fill_opacity=1,
                   stroke_color=edge, stroke_width=stroke).move_to(point(x, y))


def box(x, y, w, h, fill=SLATE, edge=EDGE, stroke=3, radius=0.18):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            fill_color=fill, fill_opacity=1, stroke_color=edge,
                            stroke_width=stroke).move_to(point(x, y))


def heading(text, color=TEXT):
    return fit_text(text, max_w=11.4, min_size=28, size=35, color=color).move_to(point(-0.35, 3.22))


def foot(text, color=TEXT):
    return caption(text, color=color, y=-3.2)


def diagram_tag():
    return scope_tag(size=28, color=TEXT)


def theater(dim=False, floor=False, slot=True):
    """The same aisle, side walls and slot in each cutaway and return."""
    wall = DARK_SLATE if dim else "#30394A"
    aisle = DARK_SLATE if dim else FLOOR
    if floor:
        return VGroup(shape([(-6.68, -2.63), (6.68, -2.63), (6.68, 2.60), (-6.68, 2.60)], aisle, wall, 0),
                      route([(-6.60, -2.30), (-1.8, -1.55), (3.0, -0.9), (6.59, -0.30)], EDGE, 2),
                      route([(-6.60, 0.68), (-1.8, 1.15), (3.0, 1.89), (6.59, 2.52)], EDGE, 2))
    room = VGroup(
        shape([(-6.68, -2.70), (6.68, -2.70), (6.68, 2.67), (-6.68, 2.67)], wall, wall, 0),
        shape([(-6.68, -2.70), (6.68, -2.70), (3.54, -0.20), (-3.54, -0.20)], aisle, aisle, 0),
        shape([(-6.68, -1.55), (-3.54, -0.20), (-3.54, 2.67), (-6.68, 2.67)], DARK_SLATE, DARK_SLATE, 0),
        shape([(6.68, -1.55), (3.54, -0.20), (3.54, 2.67), (6.68, 2.67)], DARK_SLATE, DARK_SLATE, 0),
    )
    if slot:
        room.add(box(4.62, 0.49, 1.44, 2.03, INSET, SLATE),
                 box(4.62, 0.51, 0.17, 1.10, SHADOW, EDGE, 2, 0.06).rotate(-24 * DEGREES))
    return room


def visitor(turn=0.0, arm=0.0, stride=0.0):
    """Visitor at the entrance plate. Positive turn faces the voice on the left."""
    left_leg = route([(-0.45, -0.85), (-0.50-stride, -1.71), (-0.60-stride, -2.42)], EDGE, 18)
    right_leg = route([(0.43, -0.85), (0.47+stride, -1.70), (0.64+stride, -2.42)], SLATE, 20)
    shoes = VGroup(oval(-0.68-stride, -2.43, 0.59, 0.24), oval(0.57+stride, -2.43, 0.59, 0.24))
    torso = shape([(-1.03, 0.59), (-0.75, 0.93), (0.48, 0.95), (0.94, 0.50),
                   (0.71, -1.02), (-0.75, -1.06)], SLATE, EDGE, smooth=True)
    face = oval(-0.32*turn, 1.56, 1.49, 1.89, SLATE)
    hair = Arc(radius=0.69, start_angle=0.05, angle=2.94, color=SHADOW, stroke_width=13,
               arc_center=point(-0.32*turn, 1.71))
    nose = shape([(-0.29-0.43*turn, 1.56), (-0.47-0.55*turn, 1.32), (-0.20-0.43*turn, 1.30)], SLATE, EDGE, 2)
    eye = Dot(point(-0.34-0.40*turn, 1.65), radius=0.055, color=TEXT)
    ear = oval(0.62-0.38*turn, 1.48, 0.26, 0.39, INSET)
    hanging_arm = route([(-0.86, 0.55), (-1.04, -0.20), (-1.02, -0.91)], EDGE, 11)
    reach = route([(0.74, 0.60), (1.35-0.19*arm, 0.04), (2.46-0.90*arm, 0.40-1.26*arm)], EDGE, 14)
    card = box(2.69-0.90*arm, 0.42-1.26*arm, 0.67, 0.43, "#D6C6A6", "#F3E5C7", 2, 0.06)
    card.rotate((-11-27*arm) * DEGREES)
    return VGroup(left_leg, right_leg, shoes, torso, hanging_arm, reach, card, face, hair, nose, eye, ear)


def fronts(x, y, *, spacing=0.59, count=4, height=2.45, width=11, opacity=1.0):
    """Bow fronts, spaced qualitatively, advancing from the aisle."""
    waves = VGroup()
    for i in range(count):
        start = x - i*spacing
        waves.add(route([(start-0.23, y-height/2), (start, y-height*0.22),
                         (start+0.10, y), (start, y+height*0.22), (start-0.23, y+height/2)],
                        GOLD, width).set_stroke(opacity=opacity))
    return waves


def signal(scene, path, color=CYAN, duration=1.6, count=3, span=0.43, radius=0.18):
    """A short pulse train traverses one narrated route and clears at its end."""
    dots = VGroup(*(Dot(path.get_start(), radius=radius, color=color) for _ in range(count)))
    dots.set_z_index(6)

    def propagate(group, alpha):
        for i, token in enumerate(group):
            progress = float(np.clip(alpha*(1+span)-i*span/max(1, count-1), 0, 1))
            token.move_to(path.point_from_proportion(progress))
            token.set_opacity(min(1, 16*progress, 16*(1-progress)))

    scene.play(UpdateFromAlphaFunc(dots, propagate), run_time=duration, rate_func=linear)
    scene.remove(dots)


class S00Hook(SpokenScene):
    def construct(self):
        person = visitor()
        self.add(theater(), person)
        self.at("Vision splits signals")
        self.play(Indicate(person[6], color=GOLD, scale_factor=1.09), run_time=1.10)
        self.at("How do ears locate sound")
        question = heading("How do ears locate sound?", GOLD)
        waves = fronts(-4.42, 1.46, spacing=0.53)
        self.play(Create(waves), FadeIn(question), run_time=1.58)
        self.at("Someone calls from the aisle")
        self.play(waves.animate.shift(RIGHT*3.57), run_time=3.65, rate_func=linear)
        self.at("You turn toward the voice", lead=0)
        turned_head = visitor(0.82)[7:]
        self.play(Transform(person[7:], turned_head), FadeOut(question), FadeOut(waves), run_time=0.97)
        self.at("follow the sound into")
        approach = fronts(-3.72, 1.22, height=2.32, width=17)
        self.play(Create(approach), run_time=0.64)
        self.play(approach.animate.shift(RIGHT*2.68), run_time=1.80)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Vision, Hearing and the Other Senses: Behavioral Perspectives"
    TITLE = "How Hearing, Body Senses, and Flavor Work"

    def construct(self):
        person = visitor(0.82)
        waves = fronts(-1.04, 1.22, height=2.32, width=17)
        title = fit_text(self.TITLE, max_w=12.0, size=43, min_size=32, font=TITLE_FONT).move_to(point(-0.24, 3.24))
        self.add(theater(), person, waves, title)
        self.play(Transform(person, visitor(1.0)), waves.animate.shift(RIGHT*1.2).set_stroke(opacity=0.0),
                  run_time=self.narration_s)


def ear_cutaway():
    outer = shape([(-5.76, -1.49), (-6.08, 0.72), (-5.50, 2.10), (-4.19, 2.21),
                   (-3.78, 1.48), (-4.23, 0.62), (-3.91, 0.41), (-2.04, 0.36),
                   (-2.00, -0.40), (-3.88, -0.49), (-4.54, -1.86), (-5.31, -2.05)],
                  SLATE, EDGE, smooth=True)
    middle = oval(-0.95, 0.07, 2.34, 2.68, INSET)
    canal = route([(-5.68, 0.83), (-5.18, 0.37), (-4.44, 0.03), (-3.40, 0.04), (-2.05, 0.00)],
                  SHADOW, 24)
    drum = route([(-2.20, 0.56), (-2.03, 0.05), (-1.88, -0.53)], TEXT, 18)
    bones = VGroup(route([(-2.08, 0.03), (-1.81, 0.65), (-1.48, 0.70)], EDGE, 12),
                   route([(-1.43, 0.70), (-1.18, 0.86), (-0.84, 0.42)], EDGE, 12),
                   route([(-0.78, 0.38), (-0.53, 0.10), (-0.17, 0.08)], EDGE, 12))
    shell = oval(1.92, 0.16, 3.91, 3.67)
    angles = np.linspace(PI, PI+2.23*TAU, 120)
    coil = VMobject(stroke_color=SHADOW, stroke_width=22).set_points_as_corners(
        [point(1.93+(1.95-1.80*i/119)*np.cos(a), 0.12+(1.62-1.46*i/119)*np.sin(a))
         for i, a in enumerate(angles)]
    )
    return VGroup(middle, outer, canal, drum, bones, shell, coil)


def cochlea_duct():
    """The same unrolled section for the transduction and pitch scenes."""
    return box(0, 0.47, 11.20, 3.78, "#758298", EDGE, 3, 0.74)


def membrane(peak, phase, cycles, amplitude, color=GOLD):
    """A qualitative traveling wave and envelope. Position and scale carry no measurements."""
    samples = np.linspace(0, 1, 146)
    taper = np.sin(PI*samples)**0.55
    envelope = np.exp(-((samples-peak)/0.24)**2)
    curve = amplitude*taper*envelope*np.sin(TAU*(cycles*samples-phase))
    crest = [point(-5.41+10.82*u, 0.02+y) for u, y in zip(samples, curve)]
    lower_fluid = Polygon(*crest, point(5.41, -1.25), point(-5.41, -1.25),
                          stroke_width=0, fill_color=SHADOW, fill_opacity=1)
    upper_edge = VMobject(stroke_color=color, stroke_width=10).set_points_as_corners(crest)
    return VGroup(lower_fluid, upper_edge)


def hair_cells(bend=0.0):
    cells = VGroup()
    for x in (-0.9, -0.30, 0.30, 0.90):
        cell = oval(x, -0.74, 0.35, 0.56, INSET, TEXT, 2)
        tuft = VGroup(*(route([(x+offset, -0.51), (x+offset+bend*0.35, -0.30),
                               (x+offset+bend, -0.16)], TEXT, 3)
                       for offset in (-0.09, 0, 0.09)))
        cells.add(VGroup(cell, tuft))
    return cells


def wave_motion(scene, wave, peak, phase, cycles, amplitude, seconds, advance):
    scene.play(UpdateFromAlphaFunc(
        wave, lambda m, t: m.become(membrane(peak, phase+advance*t, cycles, amplitude))),
        run_time=seconds, rate_func=linear)


class S02EarToNerve(SpokenScene):
    def construct(self):
        backdrop = theater(dim=True, slot=False)
        ear = ear_cutaway()
        person = visitor(1.0)
        self.add(backdrop, person, diagram_tag())
        self.at("The outer ear")
        self.play(FadeOut(person), FadeIn(ear, scale=0.36, shift=LEFT*0.6), run_time=0.79)
        canal = route([(-5.68, 0.83), (-5.18, 0.37), (-4.44, 0.03), (-3.40, 0.04), (-2.05, 0.00)], GOLD, 16)
        self.play(Create(canal), run_time=1.26)
        self.at("the eardrum")
        label = heading("Eardrum")
        self.play(FadeIn(label), Succession(
            Transform(ear[3], route([(-2.20, 0.56), (-1.71, 0.09), (-1.88, -0.53)], GOLD, 25)),
            Transform(ear[3], route([(-2.20, 0.56), (-2.03, 0.05), (-1.88, -0.53)], TEXT, 18)),
        ), FadeOut(canal), run_time=1.47)
        self.at("Middle ear bones")
        bones = heading("Middle ear bones")
        vibrations = route([(-2.05, 0.14), (-1.77, 0.71), (-1.38, 0.74), (-0.91, 0.56), (-0.19, 0.11)], GOLD, 14)
        self.play(swap(label, bones), Create(vibrations), run_time=1.36)
        self.at("to the fluid inside")
        lit_coil = ear[6].copy().set_stroke(GOLD, 13)
        self.play(FadeOut(vibrations), Create(lit_coil), run_time=1.24)
        self.at("the cochlea")
        cochlea = heading("Cochlea")
        self.play(swap(bones, cochlea), Indicate(ear[5], color=GOLD, scale_factor=1.06), run_time=0.90)
        duct = cochlea_duct()
        wave = membrane(0.53, 0.10, 1.55, 0.68)
        self.at("Fluid waves move")
        self.play(ReplacementTransform(ear[5], duct), ReplacementTransform(lit_coil, wave),
                  FadeOut(ear[:5]), FadeOut(ear[6]), FadeOut(cochlea), run_time=1.22)
        self.at("basilar membrane")
        basilar = heading("Basilar membrane")
        self.play(FadeIn(basilar), run_time=0.44)
        wave_motion(self, wave, 0.53, 0.10, 1.55, 0.68, 1.17, 0.66)
        self.at("The motion bends")
        cells = hair_cells()
        self.play(FadeOut(basilar), FadeIn(cells), run_time=0.45)
        cells_label = heading("Hair cells")
        self.play(Transform(cells, hair_cells(0.23)), FadeIn(cells_label), run_time=0.93)
        self.at("signal to the brain")
        nerve = route([(0.73, -1.02), (1.51, -1.54), (2.78, -1.97), (4.98, -2.00)], CYAN, 4)
        self.play(Create(nerve), swap(cells_label, heading("Auditory nerve")), run_time=0.95)
        signal(self, nerve, duration=1.76)
        self.finish()


class S03PitchPlaceAndTiming(SpokenScene):
    def construct(self):
        wave = membrane(0.53, 0.76, 1.55, 0.68)
        nerve = route([(0.73, -1.02), (1.51, -1.54), (2.78, -1.97), (4.98, -2.00)], CYAN, 4)
        cells = hair_cells(0.23)
        title = heading("Auditory nerve")
        self.add(theater(dim=True, slot=False), cochlea_duct(), diagram_tag(), wave, nerve, cells, title)
        self.at("Pitch depends partly")
        placement = heading("Where the membrane vibrates", GOLD)
        self.play(swap(title, placement), FadeOut(nerve), FadeOut(cells), run_time=0.83)
        wave_motion(self, wave, 0.53, 0.76, 1.55, 0.68, 2.92, 1.22)
        self.at("High notes peak")
        self.play(Transform(wave, membrane(0.23, 0.08, 3.45, 1.12)), FadeOut(placement), run_time=0.76)
        self.at("stiff base")
        high = foot("High note · Stiff base", GOLD)
        self.play(FadeIn(high), run_time=0.34)
        wave_motion(self, wave, 0.23, 0.08, 3.45, 1.12, 1.39, 0.94)
        self.at("Low notes peak")
        self.play(Transform(wave, membrane(0.77, 0.10, 1.55, 1.31)), FadeOut(high), run_time=0.77)
        self.at("flexible tip")
        low = foot("Low note · Flexible tip", GOLD)
        self.play(FadeIn(low), run_time=0.36)
        wave_motion(self, wave, 0.77, 0.10, 1.55, 1.31, 1.47, 0.65)
        self.at("Timing also matters")
        phase = 0.75
        fibers = VGroup(route([(2.35, -0.94), (2.87, -1.25), (3.84, -1.64), (5.07, -1.68)], CYAN, 9),
                        route([(2.64, -1.08), (3.11, -1.60), (3.99, -2.03), (5.07, -2.09)], CYAN, 9))
        self.play(FadeOut(low), Create(fibers), FadeIn(heading("Timing of low notes", CYAN)), run_time=1.40)
        wave_motion(self, wave, 0.77, phase, 1.55, 1.31, 1.66, 0.83)
        self.at("Auditory neurons take turns")
        sparks = VGroup(Dot(radius=0.27, color=CYAN), Dot(radius=0.27, color=CYAN))
        phase += 0.83

        def firing(group, alpha):
            membrane_wave, nerve_fibers, pulses = group
            cycle = 5*alpha
            membrane_wave.become(membrane(0.77, phase+cycle, 1.55, 1.31))
            for i, (fiber, spark) in enumerate(zip(nerve_fibers, pulses)):
                progress = ((cycle-i) % 2)
                spark.move_to(fiber.point_from_proportion(min(progress, 1)))
                spark.set_opacity(max(0, min(1, 14*progress, 9*(1-progress))))
                fiber.set_stroke(opacity=1.0 if progress < 1 else 0.36)

        self.play(UpdateFromAlphaFunc(VGroup(wave, fibers, sparks), firing), run_time=6.0, rate_func=linear)
        self.finish()


def head_above(turn=0.0):
    head = oval(0, -0.01, 2.75, 3.02)
    nose = shape([(-0.32, 1.32), (0, 1.86), (0.32, 1.32)])
    ears = VGroup(oval(-1.39, -0.05, 0.43, 0.78, INSET), oval(1.39, -0.05, 0.43, 0.78, INSET))
    hair = Arc(radius=1.08, start_angle=3.27, angle=2.82, color=SHADOW, stroke_width=13,
               arc_center=point(0, 0.01))
    return VGroup(nose, head, ears, hair).rotate(turn, about_point=ORIGIN)


class S04TwoEarComparison(SpokenScene):
    def construct(self):
        head = head_above()
        near_ear, far_ear = head[2]
        room = theater(floor=True)
        person = visitor(1.0)
        self.add(theater(dim=True), person, diagram_tag())
        self.at("To locate a sound")
        self.play(FadeIn(room), FadeOut(person), FadeIn(head, scale=0.52, shift=UP*0.66), run_time=1.50)
        self.at("your brain compares")
        inputs = VGroup(route([(-1.42, -0.05), (-0.81, 0.01), (-0.21, 0.37)], CYAN, 10),
                        route([(1.42, -0.05), (0.81, 0.01), (0.21, 0.37)], CYAN, 10))
        self.play(LaggedStart(*(Create(line) for line in inputs), lag_ratio=0.28), run_time=1.25)
        self.play(FadeOut(inputs), run_time=0.44)
        self.at("Long waves from low notes")
        long_waves = fronts(-3.4, -0.14, spacing=0.91, count=3, height=3.58)
        bending = route([(-2.32, -0.16), (-1.98, -1.23), (-0.76, -1.73),
                         (0.68, -1.77), (1.65, -1.09), (1.68, -0.21)], GOLD, 13)
        self.play(FadeIn(long_waves, shift=RIGHT*1.20), run_time=1.18)
        self.play(Create(bending), run_time=1.48)
        self.at("The nearer ear gets")
        timing = heading("Arrival time", GOLD)
        self.play(FadeIn(timing), run_time=0.35)
        self.play(Indicate(near_ear, color=GOLD, scale_factor=1.29), run_time=0.57)
        signal(self, bending, color=GOLD, duration=1.24, count=1, radius=0.13)
        self.play(Indicate(far_ear, color=GOLD, scale_factor=1.29), run_time=0.68)
        self.at("Your head blocks")
        short = fronts(-1.98, -0.07, spacing=0.36, count=6, height=2.92)
        self.play(FadeOut(long_waves), FadeOut(bending), FadeOut(timing), run_time=0.50)
        self.play(Create(short), run_time=1.32)
        weak = fronts(3.68, -0.11, spacing=0.39, count=4, height=1.67, opacity=0.36)
        self.play(FadeIn(weak, shift=RIGHT*0.55), run_time=1.43)
        self.at("That sound's shadow")
        shadow = heading("Sound shadow", GOLD)
        self.play(FadeIn(shadow), weak.animate.shift(RIGHT*1.32).set_stroke(opacity=0.22),
                  run_time=1.64)
        self.at("at the far ear")
        trail = Arc(radius=1.92, start_angle=1.57, angle=0.90, arc_center=ORIGIN, color=MINT, stroke_width=6)
        self.play(Rotate(head, angle=0.90, about_point=ORIGIN), Create(trail), FadeOut(short),
                  run_time=1.21)
        self.finish()


def spine_view():
    silhouette = shape([(-2.33, -2.53), (-2.23, -1.22), (-2.85, -0.22), (-2.59, 0.30),
                        (-1.03, 0.62), (-0.92, 1.02), (-1.23, 1.65), (-0.92, 2.46),
                        (0.01, 2.61), (0.92, 2.42), (1.24, 1.73), (0.93, 1.00),
                        (1.06, 0.60), (2.56, 0.28), (2.86, -0.17), (2.18, -1.25), (2.37, -2.53)],
                       SLATE, EDGE, smooth=True)
    cord = box(0, -0.59, 0.93, 3.05, INSET, EDGE, 3, 0.39)
    brain = oval(0, 1.78, 1.71, 1.13, INSET)
    lobes = route([(-0.64, 1.84), (-0.38, 1.96), (-0.18, 1.75), (0.08, 1.93),
                   (0.29, 1.74), (0.58, 1.83)], EDGE, 2)
    return VGroup(silhouette, cord, brain, lobes)


def spinal_aperture(gap):
    return VGroup(box(-0.72-gap/2, -0.45, 1.44, 0.66, EDGE, TEXT, 2, 0.09),
                  box(0.72+gap/2, -0.45, 1.44, 0.66, EDGE, TEXT, 2, 0.09))


class S05PainGate(SpokenScene):
    def construct(self):
        self.add(theater(dim=True, slot=False))
        person = visitor(1.0)
        spine = spine_view()
        self.add(person)
        self.at("Senses compare")
        self.play(FadeOut(person, scale=1.1), FadeIn(spine, scale=0.62), run_time=2.26)
        self.add(diagram_tag())
        self.play(Indicate(spine[1], color=CYAN, scale_factor=1.04), run_time=1.10)
        self.at("For pain")
        gate = spinal_aperture(0.57)
        pain = route([(-5.35, -1.85), (-3.51, -1.85), (-0.93, -1.34), (0, -0.72),
                      (0, 0.4), (0, 1.51)], CYAN, 5)
        self.play(Create(pain), FadeIn(gate), run_time=1.03)
        label = heading("Spinal gate")
        self.play(FadeIn(label), run_time=0.39)
        signal(self, pain, duration=1.92)
        self.at("Signals from large touch fibers")
        touch = route([(5.30, -1.82), (3.18, -1.78), (2.18, -1.48), (1.29, -0.78), (0.93, -0.46)], CYAN, 13)
        touch_name = heading("Touch input", CYAN)
        self.play(Create(touch), swap(label, touch_name), run_time=0.80)
        signal(self, touch, duration=0.61, radius=0.31)
        self.at("can reduce pain transmission")
        self.play(Transform(gate, spinal_aperture(0.14)), run_time=0.57)
        incoming = route([(-5.35, -1.85), (-3.51, -1.85), (-0.93, -1.34), (0, -0.72)], CYAN, 5)
        outgoing = route([(0, -0.34), (0, 0.40), (0, 1.51)], CYAN, 5)
        signal(self, incoming, duration=0.94, radius=0.28)
        self.play(pain.animate.set_stroke(opacity=0.27), run_time=0.27)
        signal(self, outgoing, duration=0.66, count=1, radius=0.28)
        self.play(FadeOut(touch), FadeOut(touch_name), Transform(gate, spinal_aperture(0.57)), pain.animate.set_stroke(opacity=1),
                  run_time=0.54)
        self.at("Expectations can also")
        expectation = heading("Expecting relief", VIOLET)
        self.play(FadeIn(expectation), spine[2].animate.set_fill(VIOLET, 0.78), run_time=1.45)
        self.at("change reported pain")
        self.play(spine[2].animate.set_fill(INSET, 1), run_time=1.45)
        self.at("through pathways descending")
        descending = route([(0.52, 1.72), (1.12, 1.12), (0.98, 0.54), (0.56, -0.41)], VIOLET, 24)
        self.play(Create(descending), run_time=1.17)
        self.play(Transform(gate, spinal_aperture(0.25)), pain.animate.set_stroke(opacity=0.35), run_time=0.64)
        self.finish()


def vestibular_view(turn=0.0):
    anchor = visitor(turn, arm=1)
    anchor[7:].rotate(turn*0.61, about_point=point(-0.05, 1.14))
    anchor.scale(0.83).shift(LEFT*3.55)
    canal = oval(2.22, 0.06, 5.40, 4.73, SLATE)
    lumen = oval(2.22, 0.20, 3.83, 3.21, SHADOW, EDGE, 2)
    ampulla = oval(2.28, -1.86, 2.21, 1.19, SLATE, EDGE, 3)
    canal_diagram = VGroup(canal, lumen, ampulla)
    guide = Line(point(-2.41, 1.34), point(-0.54, 1.15), color=EDGE, stroke_width=2)
    return VGroup(anchor, guide, canal_diagram)


def prediction_world():
    return VGroup(theater(dim=True, slot=False), vestibular_view(0.83), diagram_tag())


def prediction_card():
    prompt = question_card(QUESTION, y=-3.14, size=36, color=BG)
    backing = box(-0.50, -3.14, 6.25, 0.86, "#E9C87B", GOLD, 2)
    return VGroup(backing, prompt)


class S06PredictTurn(SpokenScene):
    def construct(self):
        spine = spine_view()
        person = visitor(1.0)
        self.add(theater(dim=True, slot=False), spine, diagram_tag())
        self.at("Body signals also")
        self.play(FadeOut(spine), FadeIn(person, scale=0.85), run_time=1.10)
        self.play(Transform(person, visitor(1.0, arm=1)), run_time=2.06)
        self.at("Receptors in muscles")
        muscle = shape([(1.57, 1.81), (2.18, 2.03), (3.26, 1.24), (3.86, 0.15),
                        (3.67, -0.31), (2.97, -0.11), (2.10, 0.76)], SLATE, EDGE, smooth=True)
        tendon = route([(3.65, -0.02), (3.86, -0.51), (4.09, -0.76)], EDGE, 15)
        joint = oval(4.23, -1.02, 0.77, 0.76, INSET)
        upper = route([(1.49, 1.72), (3.05, 0.19), (4.18, -1.02)], SLATE, 30)
        lower = route([(4.25, -0.94), (4.81, -1.45), (5.83, -1.65)], SLATE, 30)
        arm_detail = VGroup(upper, lower, muscle, tendon, joint)
        self.play(FadeIn(VGroup(upper, lower, muscle), scale=0.57), run_time=0.67)
        self.play(muscle.animate.set_fill(CYAN, 0.70), run_time=0.63)
        self.at("tendons and joints")
        self.play(Succession(muscle.animate.set_fill(SLATE), Create(tendon), FadeIn(joint)),
                  run_time=0.75)
        self.at("where your limbs are")
        arm_signal = route([(4.23, -1.02), (3.79, -0.33), (2.88, 0.65), (1.54, 1.64)], CYAN, 4)
        self.play(lower.animate.rotate(0.33, about_point=point(4.23, -1.02)), run_time=0.55)
        signal(self, arm_signal, duration=1.23, count=2)
        self.at("is called proprioception")
        prop = heading("Proprioception", CYAN)
        self.play(FadeIn(prop), joint.animate.set_fill(CYAN, 0.84), run_time=0.53)
        self.play(lower.animate.rotate(-0.48, about_point=point(4.23, -1.02)), run_time=1.0)
        self.at("Your inner ear tracks")
        view = vestibular_view(0.0)
        self.play(FadeOut(arm_detail), FadeOut(prop),
                  Transform(person, view[0]), FadeIn(view[1]), FadeIn(view[2], scale=0.28),
                  run_time=1.93)
        self.at("head starts to turn")
        self.play(Transform(person, vestibular_view(0.31)[0]), run_time=0.65)
        self.at("what moves inside")
        self.play(Transform(person, vestibular_view(0.55)[0]), run_time=1.24)
        self.play(FadeIn(prediction_card()), Transform(person, vestibular_view(0.83)[0], rate_func=linear),
                  run_time=1.41)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(prediction_world(), prediction_card())
        self.wait(float(os.environ["KX_DURATION"]))


def vestibular_hairs(bend=0.0):
    return VGroup(*(route([(x, -2.11), (x+0.40*bend, -1.83), (x+bend, -1.53)], TEXT, 4)
                    for x in (1.87, 2.06, 2.25, 2.44, 2.63)))


def otoliths():
    organs = VGroup()
    layers = VGroup()
    for x, angle in ((1.10, -0.08), (3.99, 0.91)):
        cavity = oval(x, -0.02, 2.76, 2.92, SLATE)
        bed = box(x, -0.34, 1.98, 0.45, INSET, TEXT, 2)
        marks = VGroup(*(Dot(point(x+offset, -0.34), color=GOLD, radius=0.076)
                         for offset in (-0.68, -0.35, 0.01, 0.36, 0.69)))
        layer = VGroup(bed, marks).rotate(angle, about_point=point(x, -0.34))
        organs.add(cavity)
        layers.add(layer)
    return organs, layers


class S08BalanceReveal(SpokenScene):
    def construct(self):
        view = vestibular_view(0.83)
        question = prediction_card()
        self.add(theater(dim=True, slot=False), view, diagram_tag(), question)
        self.at("Fluid shifts inside")
        fluid = route([(3.89, 1.18), (4.54, 0.22), (4.25, -0.84), (3.45, -1.45), (2.83, -1.57)],
                      GOLD, 22)
        self.remove(question)
        self.play(Create(fluid), run_time=1.15)
        canal_name = heading("Semicircular canal")
        self.play(FadeIn(canal_name), run_time=0.47)
        signal(self, fluid, color=GOLD, duration=1.51, count=3)
        self.at("moving across hair cells")
        hairs = vestibular_hairs()
        sweep = route([(3.87, -1.25), (3.02, -1.50), (2.22, -1.55), (1.47, -1.50)], GOLD, 15)
        self.play(FadeIn(hairs), view[2][2].animate.set_fill("#596D7A"), run_time=0.56)
        self.play(Transform(hairs, vestibular_hairs(-0.28)), Create(sweep), run_time=1.08)
        self.at("head starts turning")
        self.play(Transform(view[0], vestibular_view(1.0)[0]), FadeOut(fluid),
                  view[2][2].animate.set_fill(SLATE), run_time=1.33)
        self.at("Nearby otolith organs")
        cavities, layers = otoliths()
        self.play(FadeOut(VGroup(view[2], hairs, sweep, canal_name)),
                  FadeIn(cavities, scale=0.72), FadeIn(layers), run_time=0.96)
        self.at("straight -line acceleration")
        straight = heading("Straight-line acceleration", MINT)
        self.play(FadeIn(straight), view[0].animate.shift(LEFT*0.64), layers[0].animate.shift(RIGHT*0.22),
                  run_time=1.60)
        self.at("head tilt relative")
        tilt = heading("Head tilt", MINT)
        self.play(swap(straight, tilt), Rotate(view[0][7:], angle=0.20, about_point=view[0][7].get_center()),
                  layers[1].animate.shift(DOWN*0.18), run_time=1.83)
        gravity = Arrow(point(5.73, 0.65), point(5.73, -0.80), buff=0, color=TEXT, stroke_width=4)
        self.play(GrowArrow(gravity), run_time=0.52)
        self.at("Together with signals")
        full = visitor(1.0, arm=1, stride=0.17)
        self.play(FadeOut(VGroup(view, cavities, layers, gravity, tilt)), FadeIn(full, scale=0.71),
                  run_time=1.07)
        self.at("help steady your posture")
        gaze = Line(point(-2.12, 1.65), point(-0.90, 1.65), color=MINT, stroke_width=4)
        self.play(Transform(full, visitor(1.0, arm=1, stride=-0.19).shift(LEFT*0.62)),
                  Create(gaze), run_time=1.06)
        self.play(Transform(full, visitor(1.0, arm=1, stride=0.27).shift(LEFT*1.18)),
                  gaze.animate.shift(LEFT*0.74), run_time=1.34)
        self.finish()


def profile():
    head = shape([(-3.33, -2.37), (-2.69, -1.75), (-3.51, -1.45), (-4.02, -1.07),
                  (-4.03, -0.77), (-3.75, -0.60), (-4.63, -0.37), (-4.83, -0.02), (-4.13, 0.39),
                  (-4.10, 0.94), (-3.60, 1.98), (-2.33, 2.57), (-0.63, 2.53), (0.68, 1.66),
                  (1.21, 0.36), (0.86, -0.94), (0.16, -1.75), (0.45, -2.38)], SLATE, EDGE, smooth=True)
    air = route([(-4.13, -0.19), (-3.49, 0.19), (-2.58, 0.42), (-1.89, 0.23),
                 (-1.68, -0.25), (-1.75, -0.79), (-2.52, -0.95), (-3.27, -0.99), (-3.97, -0.90)],
                SHADOW, 27)
    palate = route([(-3.96, -0.51), (-3.39, -0.36), (-2.72, -0.32), (-2.13, -0.43)], TEXT, 4)
    tongue = shape([(-3.94, -1.08), (-3.25, -1.14), (-2.55, -1.08), (-2.10, -1.05),
                    (-2.42, -1.37), (-3.32, -1.38)], INSET, EDGE, 3, smooth=True)
    ear = oval(-0.20, 0.37, 0.68, 1.02, INSET)
    eye = oval(-3.85, 0.67, 0.36, 0.14, TEXT)
    taste = VGroup(*(Dot(point(x, y), color=CYAN, radius=0.080)
                     for x, y in ((-3.4, -1.03), (-3.06, -1.01), (-2.73, -0.99))))
    smell = VGroup(*(Dot(point(x, y), color=CYAN, radius=0.080)
                     for x, y in ((-3.37, 0.40), (-3.08, 0.52), (-2.80, 0.58))))
    return VGroup(head, ear, eye, air, palate, tongue, taste, smell)


def aroma_route(blocked=False):
    mouth = [(-3.81, -0.87), (-3.08, -0.83), (-2.43, -0.78), (-1.90, -0.59)]
    nose = [(-1.85, -0.15)] if blocked else [(-1.82, -0.09), (-2.05, 0.28), (-2.65, 0.41), (-3.20, 0.36)]
    return route(mouth+nose, GOLD, 17)


def taste_route():
    return route([(-2.69, -1.02), (-1.82, -1.52), (-0.22, -1.35), (1.02, -0.96), (2.22, -0.52)], CYAN, 9)


def smell_route():
    return route([(-2.81, 0.58), (-1.64, 1.19), (-0.19, 1.20), (0.91, 0.76), (2.22, 0.52)], CYAN, 9)


def flavor_label(text):
    return boxed_label(text, box=(3.95, 1.04), size=31, min_size=28, color=VIOLET,
                       fill_opacity=0.29).move_to(point(4.57, 0))


class S09TasteAndSmell(SpokenScene):
    def construct(self):
        face = profile()
        taste, smell = face[6:]
        person = visitor(1.0, arm=1, stride=0.27).shift(LEFT*1.18)
        self.add(theater(dim=True, slot=False), person)
        self.at("Your senses work together")
        anatomy = face[:6]
        self.play(FadeOut(person), FadeIn(anatomy, scale=0.47), run_time=1.26)
        self.add(diagram_tag())
        bite = oval(-5.08, -0.90, 0.79, 0.41, GOLD, GOLD)
        self.at("when you eat")
        self.play(FadeIn(bite), run_time=0.24)
        self.play(bite.animate.shift(RIGHT*1.19).scale(0.60).set_opacity(0), run_time=1.28)
        self.remove(bite)
        self.at("Taste buds detect")
        self.add(taste)
        path = taste_route().set_stroke(opacity=0.38)
        self.play(Create(path), face[5].animate.set_fill(CYAN, 0.76), run_time=0.40)
        gust = Dot(path.get_start(), radius=0.40, color=CYAN)
        taste_trace = VGroup()
        old = None
        for i, (cue, name, seconds) in enumerate((
                ("sweet", "Sweet", 0.49), ("sour", "Sour", 0.50), ("salty", "Salty", 0.42),
                ("bitter", "Bitter", 0.41), ("umami", "Umami", 0.54))):
            self.at(cue, lead=0.06)
            new = heading(name, CYAN)
            segment = path.get_subcurve(i/5, (i+1)/5).set_stroke(CYAN, 22, opacity=1)
            taste_trace.add(segment)
            self.play(FadeIn(new) if old is None else swap(old, new), Create(segment),
                      MoveAlongPath(gust, segment), run_time=seconds)
            old = new
        self.remove(gust)
        signal(self, path, duration=0.92, count=3, radius=0.28)
        self.at("Food aromas can travel")
        aroma = aroma_route()
        self.play(FadeOut(old), FadeOut(taste_trace), path.animate.set_stroke(opacity=1),
                  face[5].animate.set_fill(INSET), Create(aroma), run_time=1.15)
        signal(self, aroma, color=GOLD, duration=1.20, count=3, radius=0.25)
        self.at("into your nose")
        self.play(FadeIn(smell), face[3].animate.set_stroke("#8E7036", 34), run_time=0.39)
        signal(self, aroma, color=GOLD, duration=1.48, count=3, radius=0.27)
        self.at("retronasal smell joins")
        smell_path = smell_route()
        smell_name = heading("Retronasal smell", GOLD)
        self.play(Create(smell_path), FadeIn(smell_name), run_time=1.17)
        self.at("build flavor")
        self.play(FadeOut(smell_name), FadeIn(flavor_label("Flavor")),
                  face[3].animate.set_stroke(SHADOW, 27), run_time=0.87)
        self.finish()


class S10FlavorTest(SpokenScene):
    def construct(self):
        face = profile()
        taste_path, smell_path = taste_route(), smell_route()
        aroma = aroma_route()
        flavor = flavor_label("Flavor")
        self.add(theater(dim=True, slot=False), diagram_tag(), face, aroma, taste_path, smell_path, flavor)
        self.at("Blocking that airflow")
        sample = shape([(-6.46, -1.45), (-4.53, -1.45), (-4.89, -2.48), (-6.10, -2.48)], SLATE)
        mixture = oval(-5.51, -1.45, 1.92, 0.46, GOLD, GOLD, 2)
        self.play(FadeIn(sample), run_time=0.58)
        self.play(FadeIn(mixture, shift=RIGHT*0.24), run_time=0.64)
        clip = route([(-4.52, 0.15), (-4.73, 0.01), (-4.51, -0.17), (-4.20, -0.18)], TEXT, 19)
        self.play(FadeIn(clip, shift=RIGHT*0.63), run_time=0.83)
        self.play(Transform(aroma, aroma_route(blocked=True).set_stroke(opacity=0.42)),
                  FadeOut(smell_path), run_time=1.30)
        self.at("In one test")
        title = heading("Blended food sample")
        self.play(FadeIn(title), Indicate(mixture, color=GOLD, scale_factor=1.13), run_time=0.86)
        self.at("identified fewer blended foods")
        result = flavor_label("Harder to identify")
        self.play(swap(flavor, result), run_time=1.08)
        self.at("with nasal airflow blocked")
        gold = aroma_route(blocked=True)
        signal(self, gold, color=GOLD, duration=1.89, count=3, radius=0.29)
        self.at("The drop depends")
        depends = heading("Depends on the food", VIOLET)
        self.play(swap(title, depends), run_time=0.76)
        self.play(Indicate(VGroup(sample, mixture), color=VIOLET, scale_factor=1.12), run_time=1.38)
        self.at("Taste signals still arrive")
        self.play(FadeOut(depends), face[5].animate.set_fill(CYAN, 0.76), run_time=0.40)
        signal(self, taste_path, duration=1.32, count=3, radius=0.43)
        self.at("fewer aromas reach")
        stalled = VGroup(*(Dot(point(x, y), radius=0.11, color=GOLD).set_opacity(0.63)
                           for x, y in ((-5.00, 0.15), (-5.18, -0.11), (-4.89, -0.33))))
        residual_path = aroma_route()
        residual = Dot(residual_path.get_start(), radius=0.11, color=GOLD).set_opacity(0.72)
        taste_pulse = Dot(taste_path.get_start(), radius=0.39, color=CYAN)
        self.play(FadeIn(stalled, shift=RIGHT*0.62+UP*0.21), FadeIn(residual),
                  FadeIn(taste_pulse), face[5].animate.set_fill(INSET), run_time=0.34)
        self.play(MoveAlongPath(residual, residual_path),
                  MoveAlongPath(taste_pulse, taste_path.get_subcurve(0, 0.93)),
                  run_time=0.88, rate_func=linear)
        self.at("smell receptors", lead=0)
        self.play(FadeOut(stalled), FadeOut(residual), FadeOut(taste_pulse), run_time=0.52)
        self.finish()


def ant():
    legs = VGroup()
    for offset in (-0.33, -0.02, 0.29):
        for side in (-1, 1):
            legs.add(route([(offset, 0), (offset-0.30, side*0.40), (offset-0.05, side*0.74)], TEXT, 4))
    antennae = VGroup(*(route([(0.69, side*0.14), (0.84, side*0.32), (1.04, side*0.34)], TEXT, 3)
                        for side in (-1, 1)))
    abdomen = oval(-0.52, 0, 0.93, 0.67)
    thorax = oval(0.02, 0, 0.53, 0.42)
    head = oval(0.47, 0, 0.49, 0.49)
    return VGroup(legs, antennae, abdomen, thorax, head)


def walk_along(scene, animal, path, duration):
    def step(mob, alpha):
        here = path.point_from_proportion(alpha)
        next_point = path.point_from_proportion(min(1, alpha+0.015))
        delta = next_point - here
        angle = np.arctan2(delta[1], delta[0]) if alpha < 0.985 else 0
        mob.become(ant().rotate(angle).move_to(here))
    scene.play(UpdateFromAlphaFunc(animal, step), run_time=duration, rate_func=linear)


class S11ChemicalEvidence(SpokenScene):
    def construct(self):
        floor = theater(floor=True)
        room = theater(dim=True, slot=False)
        inset = VGroup(profile(), aroma_route(blocked=True).set_stroke(opacity=0.42),
                       taste_route(), flavor_label("Harder to identify"))
        self.add(room, inset)
        self.at("Chemical cues can also guide")
        self.play(FadeOut(inset[-1]), run_time=0.32)
        self.play(FadeOut(inset[:-1], scale=0.65), FadeOut(room), FadeIn(floor), run_time=1.15)
        trace = route([(-4.87, -0.61), (-2.85, 0.08), (-0.82, 0.64), (1.15, 0.60), (3.88, 0.32)], GOLD, 5)
        lead_ant = ant().move_to(trace.get_start())
        self.play(FadeIn(lead_ant), run_time=0.62)
        self.at("An ant lays")
        self.play(MoveAlongPath(lead_ant, trace), Create(trace), run_time=2.00, rate_func=linear)
        follower = ant().move_to(trace.get_start())
        self.at("other ants of its species")
        label = heading("Ant scent trail", GOLD)
        self.play(FadeIn(label), FadeIn(follower), FadeOut(lead_ant), run_time=0.54)
        walk_along(self, follower, trace, duration=2.00)
        self.at("That signal is a pheromone")
        pheromone = heading("Pheromone", GOLD)
        self.play(swap(label, pheromone), Indicate(trace, color=GOLD, scale_factor=1.02), run_time=1.50)
        person = visitor(0.0, arm=1)
        self.play(FadeOut(VGroup(follower, trace, pheromone)), run_time=0.71)
        self.at("No human pheromone")
        self.play(FadeOut(floor), FadeIn(theater()), FadeIn(person, scale=0.78), run_time=1.27)
        evidence = boxed_label("Human pheromone\nunconfirmed", color=TEXT, size=34,
                               box=(5.04, 1.52), fill_opacity=0.31).move_to(point(-3.93, 0.91))
        self.play(FadeIn(evidence, shift=UP*0.31), run_time=0.76)
        self.at("a robust replicated test")
        self.play(evidence.box.animate.set_fill("#493E61", 1).set_stroke(VIOLET, 3), run_time=1.26)
        self.at("How you process signals")
        waves = fronts(-2.77, 1.50, spacing=0.55, count=3, height=1.72)
        path = route([(0.58, 1.50), (0.22, 1.69), (-0.20, 1.72), (-0.40, 1.53)], CYAN, 5)
        self.remove(evidence)
        self.play(Create(waves), run_time=0.59)
        self.play(waves.animate.shift(RIGHT*1.90), run_time=0.68)
        signal(self, path, duration=0.57, count=2)
        motion = route([(0.05, -1.40), (-0.52, -1.55), (-1.32, -1.54)], MINT, 6)
        self.play(Transform(person, visitor(1.0, arm=1, stride=0.27).shift(LEFT*0.92)),
                  FadeOut(waves), Create(motion), run_time=1.12)
        self.finish()


class S12End(EndCard):
    LINE = "Your senses guide action by comparing, filtering, and combining signals."
