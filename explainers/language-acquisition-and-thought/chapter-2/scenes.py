"""A carried schematic of blue-shade matching and connected language hubs."""
from bp_parts import *
from bp_style import EndCard

CORAL = RED
PURPLE = "#A888E0"
SHADE_STRIP_AT = np.array([-3.4, -0.36, 0])
HEAD_AT = np.array([3.3, 0.04, 0])
BRAIN_AT = np.array([0, 0.08, 0])
MATCH_AT = -2.85
LIGHT, BOUNDARY, DARK = 6, 9, 12

# Illustrative swatches, ordered by lightness. These are a schematic, not the study stimuli.
SHADES = color_gradient(
    [ManimColor("#BBE5FB"), ManimColor("#487FC1"), ManimColor("#142C83")], 20
)


def point(x, y):
    return np.array([x, y, 0.0])


def contour(start, curves, color, width, fill=0, opacity=1):
    """Trace cubic segments in the coordinate system of the schematic."""
    shape = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity,
                     fill_color=color, fill_opacity=fill)
    shape.start_new_path(point(*start))
    for a, b, c, d, x, y in curves:
        shape.add_cubic_bezier_curve_to(point(a, b), point(c, d), point(x, y))
    return shape


def side_brain():
    """Left hemisphere, facing left, at the same landmarks in every side view."""
    shell = contour((-1.94, 0.50), [
        (-2.06, 1.02, -1.67, 1.47, -1.20, 1.49),
        (-1.07, 1.85, -0.42, 1.96, -0.01, 1.77),
        (0.33, 2.04, 0.93, 1.93, 1.16, 1.65),
        (1.78, 1.72, 2.17, 1.20, 2.13, 0.79),
        (2.34, 0.43, 2.08, -0.11, 1.75, -0.28),
        (1.55, -0.65, 1.03, -0.69, 0.77, -0.56),
        (0.46, -0.82, 0.08, -0.68, -0.18, -0.49),
        (-0.66, -0.66, -1.09, -0.42, -1.18, -0.16),
        (-1.65, -0.24, -2.05, 0.08, -1.94, 0.50),
    ], GOLD, 3.2, fill=0.34)
    folds = VGroup(
        contour((-1.56, 0.34), [(-1.36, 0.83, -0.88, 0.51, -0.77, 0.95),
                               (-0.68, 1.19, -0.94, 1.35, -0.77, 1.58)], GOLD, 2, opacity=0.54),
        contour((-0.46, 0.74), [(-0.08, 0.74, -0.18, 1.29, 0.18, 1.44),
                              (0.49, 1.55, 0.71, 1.26, 0.96, 1.37)], GOLD, 2, opacity=0.54),
        contour((-0.72, -0.10), [(-0.32, -0.32, -0.19, 0.11, 0.29, 0.10),
                               (0.76, 0.08, 0.69, 0.72, 1.05, 0.80),
                               (1.36, 0.89, 1.56, 0.70, 1.80, 0.96)], GOLD, 2, opacity=0.54),
        contour((0.75, -0.26), [(0.93, -0.05, 1.17, -0.16, 1.33, 0.15),
                              (1.51, 0.44, 1.84, 0.20, 1.94, 0.46)], GOLD, 2, opacity=0.54),
    )
    return VGroup(shell, folds)


def head_world():
    """The hook, comparison, and closing share this exact side profile."""
    head = contour((-2.17, 0.84), [
        (-2.16, 1.75, -1.07, 2.47, 0.18, 2.46),
        (1.82, 2.51, 2.75, 1.43, 2.63, 0.28),
        (2.63, -0.40, 2.05, -0.98, 1.82, -1.44),
        (1.67, -1.85, 1.84, -2.32, 2.02, -2.80),
        (1.28, -2.80, 0.33, -2.80, -0.48, -2.80),
        (-0.64, -2.42, -0.64, -1.99, -0.73, -1.62),
        (-1.13, -1.66, -1.58, -1.82, -1.81, -1.56),
        (-2.00, -1.37, -1.82, -1.02, -2.04, -0.84),
        (-2.20, -0.68, -1.94, -0.52, -2.09, -0.38),
        (-2.26, -0.31, -2.68, -0.32, -2.57, -0.05),
        (-2.53, 0.12, -2.22, 0.48, -2.17, 0.84),
    ], GREY, 3, fill=0.29)
    eye = contour((-2.17, 0.46), [(-2.04, 0.60, -1.89, 0.60, -1.76, 0.50)], GREY, 3)
    pupil = Dot(point(-2.07, 0.48), radius=0.052, color=TEXT)
    core = side_brain()
    g = VGroup(head, eye, pupil, core).shift(HEAD_AT)
    g.core, g.eye = core, pupil
    return g


def hemisphere():
    return side_brain().scale(1.86, about_point=ORIGIN).shift(BRAIN_AT + DOWN * 1.08)


# All speech hubs and tracts use the same coordinates in the head and enlarged views.
AUDITORY = point(-0.06, 0.32)
MEANING = point(1.02, 0.50)
PLANNING = point(-1.23, 0.75)
NETWORK_OFFSET = BRAIN_AT + DOWN * 1.08


def brain_point(p, compact=False):
    return p + HEAD_AT if compact else p * 1.86 + NETWORK_OFFSET


def speech_route(compact=False):
    auditory, meaning, planning = [brain_point(p, compact) for p in (AUDITORY, MEANING, PLANNING)]
    sound_start = brain_point(point(-1.66, 0.24), compact)
    sound_end = auditory + LEFT * (0.15 if compact else 0.24)
    # A synthetic damped oscillation denotes incoming sound, with no measured axes.
    wave = VMobject(stroke_color=TEAL, stroke_width=8 if compact else 10)
    wave.set_points_smoothly([
        interpolate(sound_start, sound_end, t)
        + UP * (0.22 if compact else 0.40) * np.sin(8 * PI * t) * np.sin(PI * t)
        for t in np.linspace(0, 1, 61)
    ])
    radius = 0.19 if compact else 0.34
    hubs = [Dot(p, radius=radius, color=GOLD) for p in (auditory, meaning, planning)]
    links = []
    for contour_start, coords in (
        ((0.04, 0.30), [(0.37, 0.02, 0.81, 0.09, 0.97, 0.43)]),
        ((0.98, 0.58), [(0.61, 1.21, -0.43, 1.32, -1.17, 0.82)]),
    ):
        a, b, c, d, x, y = coords[0]
        path = CubicBezier(*(brain_point(point(px, py), compact)
                             for px, py in (contour_start, (a, b), (c, d), (x, y))))
        path.set_stroke(GOLD, width=10 if compact else 26)
        links.append((path, DashedVMobject(path, num_dashes=9)))
    return hubs, links, wave


def shade_strip(width=6.1, height=1.35, at=SHADE_STRIP_AT):
    cells = VGroup(*[
        Rectangle(width=width / 20, height=height, fill_color=color, fill_opacity=1,
                  stroke_width=0).shift(RIGHT * width / 20 * (i - 9.5))
        for i, color in enumerate(SHADES)
    ]).move_to(at)
    rim = SurroundingRectangle(cells, buff=0.025, color=BLUE, stroke_width=1.6)
    return VGroup(cells, rim)


def swatch(index, side=1.62, at=ORIGIN):
    return Square(side_length=side, stroke_color=BLUE, stroke_width=1.8, fill_color=SHADES[index],
                  fill_opacity=1).move_to(at)


def label(words, x, y, color=TEXT, size=34):
    return T(words, size, color).move_to(point(x, y))


def word_tag(words, x, y):
    return chip(words, TEAL, size=32).move_to(point(x, y))


def bracket(cells, start, end):
    x0, x1 = cells[start].get_left()[0], cells[end].get_right()[0]
    y = cells.get_top()[1] + 0.24
    return VMobject(stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.48).set_points_as_corners(
        [point(x0, y - 0.10), point(x0, y + 0.20), point(x1, y + 0.20),
         point(x1, y - 0.10), point(x0, y - 0.10)]
    )


def comparison():
    return VGroup(swatch(BOUNDARY, at=point(-4.53, -0.36)), swatch(DARK, at=point(-2.5, -0.36)))


def sightlines(head, shades):
    origin = head.eye.get_center() + LEFT * 0.19
    distant = shades[0].get_top() + UP * 0.1
    near = shades[1].get_right() + RIGHT * 0.09
    return VGroup(*[
        Polygon(start, start + UP * 0.28, origin,
                color=GREEN, stroke_width=2.8, fill_color=GREEN, fill_opacity=0.33)
        for start in (distant, near)
    ])


def sorting_track():
    rail = RoundedRectangle(width=4.35, height=0.40, corner_radius=0.12, color=GREY,
                            stroke_width=3, fill_color=GREY, fill_opacity=0.48).move_to(point(-3.45, -2.21))
    ticks = VGroup(*(Line(point(x, -2.25), point(x, -2.01), color=GREY, stroke_width=3)
                     for x in (-5.42, -3.45, -1.52)))
    support = Polygon(point(-3.63, -2.62), point(-3.28, -2.62), point(-3.45, -2.2),
                      fill_color=GREY, fill_opacity=0.45, stroke_width=0)
    tile = swatch(BOUNDARY, 0.65, point(-4.85, -1.74))
    return VGroup(rail, ticks, tile), support


def nudge(scene, track, duration):
    arrow = Arrow(point(-5.1, -1.59), point(-4.52, -1.59), color=TEAL,
                  stroke_width=5, buff=0, max_tip_length_to_length_ratio=0.3)
    scene.play(GrowArrow(arrow), run_time=0.4)
    scene.play(Rotate(track, -0.095, about_point=point(-3.45, -2.13)),
               arrow.animate.shift(RIGHT * 0.27), run_time=duration * 0.40)
    scene.play(track[2].animate.shift(RIGHT * 0.97 + DOWN * 0.092), FadeOut(arrow),
               run_time=duration * 0.60)


def match_trial(other=DARK):
    """Identical target and matching answer, with a distractor on either side of the boundary."""
    return VGroup(swatch(BOUNDARY, 2.08, point(MATCH_AT, 1.61)),
                  swatch(BOUNDARY, 2.08, point(MATCH_AT - 1.39, -1.35)),
                  swatch(other, 2.08, point(MATCH_AT + 1.39, -1.35)))


def match_outline(trial):
    return SurroundingRectangle(trial[1], color=GREEN, buff=0.13, stroke_width=5)


def glow(hub, color=TEAL, radius=0.31):
    return Circle(radius=radius, color=color, stroke_width=3).move_to(hub)


def send_signal(scene, signal, route, duration):
    """Show a finite signal transit and return the activated segment."""
    active = route.copy().set_stroke(TEAL, width=21)
    scene.play(Create(active), MoveAlongPath(signal, route), run_time=duration, rate_func=linear)
    return active


class S00Hook(SpokenScene):
    def construct(self):
        strip, head = shade_strip(), head_world()
        stamp = scope_tag()
        self.add(strip, stamp)
        self.at("words change")
        question = label("?", -3.4, 1.45, TEAL, 78)
        self.play(FadeIn(question, shift=UP * 0.14), run_time=0.58)
        self.at("Readiness")
        inputs = VGroup(word_tag("readiness", -4.94, 1.99), word_tag("social input", -1.86, 1.99))
        self.play(FadeOut(question), run_time=0.32)
        self.play(FadeIn(inputs, shift=DOWN * 0.14), run_time=0.84)
        self.at("build")
        rules = word_tag("rule-governed language", -3.40, 0.87)
        self.play(FadeIn(rules, shift=DOWN * 0.18), run_time=0.95)
        self.at("does language live")
        self.play(FadeIn(head), run_time=1.10)
        spot = Dot(brain_point(PLANNING, compact=True), radius=0.14, color=GOLD)
        self.play(GrowFromCenter(spot), run_time=0.42)
        spot_label = place_label(T("one spot?", 33, GOLD), head, dirs=(DOWN,), buff=0.25)
        self.play(FadeIn(spot_label), run_time=0.53)
        self.at("Testing color shades")
        self.play(FadeOut(inputs), FadeOut(rules), run_time=0.46)
        outline = Rectangle(width=strip[0][0].width * 3, height=strip.height - 0.16,
                            color=TEXT, stroke_width=4).move_to(strip[0][BOUNDARY])
        self.play(Create(outline), run_time=0.85)
        self.at("brain scans")
        scan = SurroundingRectangle(head.core, color=GOLD, buff=0.15, corner_radius=0.2, stroke_width=2)
        self.play(Create(scan), run_time=1.02)
        self.at("on trial")
        self.play(FadeOut(outline), FadeOut(scan), FadeOut(spot), FadeOut(spot_label), run_time=0.75)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Words, Color Sorting, and Brain Networks"
    LESSON = "Language Acquisition and Thought"

    def construct(self):
        self.add(shade_strip(), head_world(), scope_tag())
        lesson = label(self.LESSON, -3.4, 2.88, TEAL, 27)
        title = T(self.TITLE.replace(", and ", ",\nand "), size=42, font=TITLE_FONT,
                  line_spacing=0.9).move_to(point(-3.4, 1.76))
        rule = Line(point(-4.42, 0.73), point(-2.38, 0.73), color=GOLD, stroke_width=3.5)
        self.play(FadeIn(lesson), FadeIn(title, shift=UP * 0.10), Create(rule), run_time=0.50)
        self.wait(1.50)


class S02DeterminismVsRelativity(SpokenScene):
    def construct(self):
        head, strip, shades = head_world(), shade_strip(), comparison()
        self.add(head, strip, scope_tag())
        self.at("An older claim")
        self.play(ReplacementTransform(strip, shades), run_time=1.12)
        wall = RoundedRectangle(width=0.83, height=3.08, corner_radius=0.10,
                                fill_color=CORAL, fill_opacity=0.76, stroke_color=CORAL,
                                stroke_width=3).move_to(point(-0.55, 0.03))
        self.at("linguistic determinism", lead=0.58)
        self.play(FadeIn(wall, shift=DOWN * 0.53), run_time=0.58)
        old = label("linguistic determinism", -3.44, 2.52, CORAL, 35)
        self.play(FadeIn(old), run_time=0.55)
        self.at("strictly limit")
        blocked = Line(head.eye.get_center() + LEFT * 0.19, point(-0.15, 0.45),
                       color=CORAL, stroke_width=13)
        self.play(Create(blocked), wall.animate.stretch(1.45, 1), run_time=1.35)
        self.at("Evidence rejects")
        crack = VMobject(stroke_color=BG, stroke_width=4).set_points_as_corners([
            point(-0.74, 1.81), point(-0.56, 0.96), point(-0.68, 0.31), point(-0.39, -0.26),
            point(-0.56, -0.93), point(-0.36, -1.75)
        ])
        self.play(Create(crack), run_time=0.65)
        self.play(FadeOut(VGroup(wall, crack, blocked, old)), run_time=0.65)
        rays = sightlines(head, shades)
        self.at("People still see")
        self.play(LaggedStart(*(Create(ray) for ray in rays), lag_ratio=0.4), run_time=1.14)
        self.at("describe shades")
        description = (boxed_label("lighter", BLUE, size=32, fill_opacity=0.31).move_to(point(-4.53, -1.68)),
                       boxed_label("darker", BLUE, size=32, fill_opacity=0.31).move_to(point(-2.50, -1.68)))
        self.play(LaggedStart(*(FadeIn(word) for word in description), lag_ratio=0.4), run_time=0.80)
        self.at("Researchers instead")
        self.play(*(FadeOut(word) for word in description), run_time=0.40)
        track, base = sorting_track()
        self.play(FadeIn(track), FadeIn(base), run_time=0.64)
        self.at("linguistic relativity")
        new = label("linguistic relativity", -3.44, 2.52, TEAL, 35)
        self.play(FadeIn(new), track[0].animate.set_fill(TEAL, opacity=0.50), run_time=0.70)
        self.at("can nudge")
        nudge(self, track, 1.85)
        self.finish()


class S03WinawerSetupAndResult(SpokenScene):
    def construct(self):
        strip = shade_strip(width=11.8, height=2.75, at=point(0, -0.32))
        self.add(strip, scope_tag())
        english = bracket(strip[0], 0, 19)
        self.at("English")
        self.play(Create(english), run_time=1.18)
        blue = word_tag("blue", 0, 2.12)
        self.at("word for blue")
        self.play(FadeIn(blue), run_time=0.66)
        self.at("Russian splits")
        self.play(FadeOut(blue), FadeOut(english), run_time=0.38)
        left, right = bracket(strip[0], 0, 9), bracket(strip[0], 10, 19)
        self.play(Create(left), run_time=0.73)
        light = word_tag("goluboy", -2.95, 2.12)
        self.at("Goloboy")
        self.play(FadeIn(light), run_time=0.47)
        self.at("darker blue")
        self.play(Create(right), run_time=0.52)
        dark = word_tag("siniy", 2.95, 2.12)
        self.at("Sinny")
        self.play(FadeIn(dark), run_time=0.55)
        self.at("2007")
        out = match_trial()
        self.play(FadeOut(VGroup(light, dark, left, right)), run_time=0.42)
        self.play(ReplacementTransform(strip, out), run_time=1.12)
        self.at("picked the bottom")
        same = match_outline(out)
        self.play(Create(same), run_time=0.92)
        self.at("matched the top")
        top = SurroundingRectangle(out[0], buff=0.13, color=GREEN, stroke_width=4)
        self.play(Create(top), run_time=0.66)
        across = label("Across the boundary", 3.19, 0.57, TEAL, 36)
        quiet = label("Quiet trials", 3.19, 1.77, TEXT, 32)
        self.at("quiet trials")
        self.play(FadeOut(same), FadeOut(top), FadeIn(quiet), run_time=0.54)
        self.play(FadeIn(across), run_time=0.50)
        self.at("faster across")
        result = boxed_label("Faster across\nthe boundary", GREEN, size=42,
                             pad=0.33, fill_opacity=0.34).move_to(point(3.19, 0.45))
        self.play(swap(across, result, 0.74))
        self.at("than on the same side")
        within = label("Within one category", 3.19, -1.35, TEAL, 36)
        self.play(out[2].animate.set_fill(SHADES[LIGHT]), FadeIn(within), run_time=0.68)
        self.finish()


def memory_tasks():
    cells = VGroup(*[
        Square(side_length=0.42, color=TEAL, stroke_width=1.6, fill_color=TEAL,
               fill_opacity=0.61 if i in (1, 4, 8, 9, 14) else 0.08)
        for i in range(16)
    ]).arrange_in_grid(4, 4, buff=0.025).move_to(point(2.93, 0.76))
    digits = boxed_label("59172483", size=35, color=TEAL, pad=0.26).move_to(point(2.93, -0.95))
    return cells, digits


def trial_order(indices):
    return VGroup(*(swatch(shade, 0.68, point(1.53 + i * 0.91, -0.84))
                    for i, shade in enumerate(indices)))


class S04WinawerCaveat(SpokenScene):
    def construct(self):
        trial = match_trial(LIGHT)
        self.add(trial, scope_tag())
        self.at("English speakers")
        status = label("No reliable\nEnglish edge", 3.14, 0.60, TEXT, 42)
        self.play(FadeIn(status), run_time=0.87)
        self.at("boundary edge")
        alternatives = VGroup(*(SurroundingRectangle(choice, buff=0.13, color=BLUE, stroke_width=3)
                                for choice in trial[1:]))
        self.play(Create(alternatives), run_time=0.62)
        self.at("Adding memory tasks")
        self.play(FadeOut(status), FadeOut(alternatives), run_time=0.36)
        grid, digits = memory_tasks()
        self.play(FadeIn(grid), run_time=0.65)
        self.play(FadeIn(digits), run_time=0.66)
        tasks = label("Memory tasks?", 2.93, 2.19, TEAL, 35)
        self.play(FadeIn(tasks), run_time=0.53)
        self.at("use words")
        self.play(digits.box.animate.set_stroke(TEAL, width=5.0), run_time=0.68)
        self.at("finding is contested")
        self.play(FadeOut(VGroup(tasks, grid, digits)), run_time=0.85)
        self.at("2020")
        year = label("2020 re-evaluation", 3.14, 1.61, TEXT, 34)
        self.play(FadeIn(year), run_time=0.74)
        self.at("no consistent speed edge")
        caveat = label("No consistent edge", 3.14, 0.57, TEXT, 40)
        self.play(FadeIn(caveat), run_time=0.80)
        self.at("Shade frequency")
        self.play(FadeOut(caveat), run_time=0.34)
        order = trial_order([13, 5, 9, 5, 13])
        self.play(LaggedStart(*(GrowFromCenter(s) for s in order), lag_ratio=0.19), run_time=0.78)
        self.at("trial order")
        self.play(LaggedStart(order[0].animate.set_fill(SHADES[5]),
                              order[1].animate.set_fill(SHADES[13]),
                              order[2].animate.set_fill(SHADES[13]),
                              order[3].animate.set_fill(SHADES[13]),
                              order[4].animate.set_fill(SHADES[9]), lag_ratio=0.18),
                  run_time=1.12)
        takeaway = label("Shade frequency\nand trial order", 3.14, 0.55, BLUE, 33)
        self.play(FadeIn(takeaway), run_time=0.58)
        self.finish()


class S05GuidingIdeaAndAphasia(SpokenScene):
    def construct(self):
        strip, head = shade_strip(), head_world()
        self.add(strip, head, scope_tag())
        shades = comparison()
        self.at("Words can nudge")
        self.play(ReplacementTransform(strip, shades), run_time=0.75)
        sight = sightlines(head, shades)
        self.play(Create(sight), run_time=1.10)
        self.at("connected brain networks")
        enlarged = hemisphere()
        profile = head[:-1]
        self.remove(head)
        self.add(profile, head.core)
        self.play(FadeOut(VGroup(profile, shades, sight)), ReplacementTransform(head.core, enlarged),
                  run_time=1.48)
        hubs, links, _ = speech_route()
        self.play(LaggedStart(*(GrowFromCenter(hub) for hub in hubs), lag_ratio=0.27), run_time=0.70)
        self.play(LaggedStart(*(Create(dashes) for _, dashes in links), lag_ratio=0.3), run_time=1.05)
        signal = Dot(brain_point(point(-0.75, 1.08)), radius=0.38, color=TEAL)
        self.at("map came from")
        self.play(GrowFromCenter(signal), run_time=0.47)
        definition = caption("Aphasia: language impairment", size=36, color=TEAL)
        self.at("trouble speaking")
        outgoing = Arrow(point(-2.65, 0.03), point(-5.32, -1.26), color=TEAL, buff=0.12,
                         stroke_width=21, max_tip_length_to_length_ratio=0.23,
                         max_stroke_width_to_length_ratio=10)
        self.play(FadeIn(definition), GrowArrow(outgoing),
                  signal.animate.move_to(hubs[2].get_center()), run_time=1.18)
        self.at("brain damage")
        damage = Ellipse(width=1.53, height=1.12, fill_color=CORAL, fill_opacity=0.61,
                         stroke_color=CORAL, stroke_width=4).rotate(0.36).move_to(hubs[2])
        self.play(GrowFromCenter(damage), run_time=0.74)
        self.at("usually a stroke")
        stroke = label("Stroke", -3.22, 2.89, CORAL, 34)
        self.play(FadeIn(stroke), outgoing.animate.set_opacity(0.17),
                  signal.animate.set_opacity(0.19), run_time=0.90)
        self.at("Aphasia itself")
        note = caption("Aphasia doesn’t imply reduced intelligence", size=33)
        self.play(swap(definition, note, 1.14))
        self.at("reduced intelligence")
        self.play(FadeOut(VGroup(note, stroke, damage, signal, outgoing, *hubs, *(dash for _, dash in links))),
                  run_time=0.94)
        self.finish()


class S06ConnectedHubs(SpokenScene):
    def construct(self):
        self.add(hemisphere(), scope_tag())
        hubs, links, wave = speech_route()
        self.at("Spoken and signed")
        self.play(LaggedStart(*(GrowFromCenter(hub) for hub in hubs), lag_ratio=0.42), run_time=1.73)
        self.at("connected hubs")
        tracts = VGroup(*(path.copy() for path, _ in links))
        self.play(LaggedStart(*(Create(tract) for tract in tracts), lag_ratio=0.56), run_time=1.52)
        self.at("For speech")
        hearing = Circle(radius=0.76, color=TEAL, stroke_width=4,
                         fill_color=TEAL, fill_opacity=0.55).move_to(hubs[0])
        self.add(*(dash for _, dash in links))
        self.play(FadeOut(tracts), Create(wave), GrowFromCenter(hearing), run_time=0.88)
        auditory = boxed_label("Auditory cortex", TEAL, size=36, fill_opacity=0.31).move_to(point(-2.55, -2.96))
        signal = Dot(wave.get_start(), radius=0.40, color=TEAL).set_z_index(1)
        self.at("auditory cortex")
        self.add(signal)
        self.play(FadeIn(auditory), MoveAlongPath(signal, wave), run_time=1.62)
        self.play(signal.animate.move_to(hubs[0]), run_time=0.37)
        self.at("hub toward the back")
        self.play(FadeOut(auditory), FadeOut(wave), FadeOut(hearing), run_time=0.36)
        active_meaning = send_signal(self, signal, links[0][0], 1.39)
        meaning = boxed_label("Meaning hub", TEAL, size=36, fill_opacity=0.31).move_to(point(2.42, -2.96))
        self.at("links sounds to meaning")
        self.play(FadeIn(meaning), signal.animate.move_to(hubs[1]), run_time=0.55)
        self.play(signal.animate.scale(1.34), run_time=0.84)
        self.at("Pathways carry signals")
        self.play(FadeOut(meaning), FadeOut(active_meaning), signal.animate.scale(1 / 1.34), run_time=0.34)
        active_planning = send_signal(self, signal, links[1][0], 1.84)
        planning = boxed_label("Speech planning hub", TEAL, size=36,
                               fill_opacity=0.31).move_to(point(-2.25, -2.96))
        self.at("plans phrases")
        self.play(FadeIn(planning), signal.animate.move_to(hubs[2]), run_time=0.76)
        self.at("word order")
        ring = glow(hubs[2], radius=0.58)
        self.play(Create(ring), signal.animate.scale(1.37), run_time=0.70)
        self.at("mouth movements")
        self.play(FadeOut(ring), FadeOut(signal), FadeOut(planning), FadeOut(active_planning), run_time=0.68)
        self.finish()


SECTION_SHIFT = LEFT * 1.76 + DOWN * 0.04


def frontal_section():
    """The same schematic slice serves as question, pause, and answer."""
    shell = hemisphere().shift(SECTION_SHIFT)
    frontal_curve = shell[0].get_nth_curve_points(0)
    surface = CubicBezier(*(frontal_curve + point(0.16, -0.07)), stroke_color=GOLD, stroke_width=18)
    origin = point(-4.7, 0.55)
    termini = [point(-1.32, 1.20), point(0.89, 0.51), point(-0.19, -1.24)]
    bundles = VGroup(
        contour(tuple(origin[:2]), [(-3.88, 0.34, -3.19, 1.38, -1.32, 1.20)], GOLD, 19),
        contour(tuple(origin[:2]), [(-3.58, -0.46, -2.71, 0.07, -1.83, -0.06),
                                    (-0.70, -0.17, -0.28, 0.69, 0.89, 0.51)], GOLD, 19),
        contour((-2.63, -0.03), [(-1.94, -0.26, -1.55, -1.25, -0.19, -1.24)], GOLD, 19),
    )
    hubs = VGroup(*(Dot(p, radius=0.14, color=GOLD) for p in [origin, *termini]))
    return shell, surface, bundles, hubs


def broca_question():
    card = question_card("Surface or deeper pathways?", y=3.22, size=42, max_w=10.6)
    boxes = VGroup(
        *[RoundedRectangle(width=0.78, height=0.78, corner_radius=0.11,
                           fill_color=CORAL, fill_opacity=0, stroke_color=CORAL, stroke_width=3.2)
          .move_to(point(3.10, y)) for y in (1.05, -0.34)]
    )
    choices = VGroup(*[
        boxed_label(name, TEXT, size=31, box=(2.85, 0.91), pad=0.24, min_size=28,
                    fill_opacity=0.25).move_to(point(5.13, y))
        for name, y in (("surface patch", 1.05), ("deep pathways", -0.34))
    ])
    return card, boxes, choices


def lesion_patch(tip):
    """A region growing inward from the frontal surface, schematic for both cases."""
    x, y = tip
    return contour((-4.94, 1.10), [
        (-4.77, 1.34, -4.52, 1.52, -4.22, 1.54),
        (-4.05, 1.57, x + 0.52, y + 0.69, x + 0.48, y + 0.10),
        (x + 0.35, y - 0.43, x - 0.13, y - 0.41, x - 0.46, y - 0.22),
        (-4.98, 0.62, -5.07, 0.96, -4.94, 1.10),
    ], CORAL, 4.7, fill=0.84)


class S07PredictBroca(SpokenScene):
    def construct(self):
        brain = hemisphere()
        hubs, links, _ = speech_route()
        self.add(brain, *hubs, *(dash for _, dash in links), scope_tag())
        self.at("1861")
        date = label("1861", 4.52, 2.16, TEXT, 43)
        self.play(FadeIn(date), VGroup(brain, *hubs, *(dash for _, dash in links)).animate.shift(SECTION_SHIFT),
                  run_time=1.31)
        self.at("Paul Broca")
        broca = label("Paul Broca", 4.52, 1.35, GOLD, 36)
        self.play(FadeIn(broca), run_time=0.52)
        self.at("examined two men")
        cases = VGroup(*(head_world().set_height(1.90).move_to(point(x, -0.63)) for x in (3.60, 5.61)))
        self.play(LaggedStart(*(FadeIn(case) for case in cases), lag_ratio=0.42), run_time=1.05)
        self.at("lost nearly all speech")
        self.play(hubs[2].animate.set_fill(CORAL).scale(1.4), run_time=1.09)
        self.at("150 years later")
        shell, surface, bundles, deep_hubs = frontal_section()
        self.play(FadeOut(VGroup(date, broca, cases, *hubs, *(dash for _, dash in links))), run_time=0.62)
        self.remove(brain)
        self.add(shell)
        self.at("brain imaging")
        self.play(Create(surface), run_time=1.08)
        self.at("scan their preserved")
        self.play(LaggedStart(*(Create(tract) for tract in bundles), lag_ratio=0.3), run_time=1.51)
        self.play(FadeIn(deep_hubs), run_time=0.44)
        self.at("Did the damage")
        question, boxes, choices = broca_question()
        for choice in choices:
            choice.box.set_fill(TEXT, opacity=0)
        self.play(FadeIn(question), run_time=0.60)
        self.at("surface patch")
        self.play(FadeIn(boxes[0]), FadeIn(choices[0]), run_time=0.69)
        self.at("deeper connecting")
        self.play(FadeIn(boxes[1]), FadeIn(choices[1]), run_time=0.89)
        self.at("pathways", lead=-0.50)
        self.play(*(choice.box.animate.set_fill(TEXT, opacity=0.25) for choice in choices),
                  run_time=1.06, rate_func=linear)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*frontal_section(), *broca_question(), scope_tag())
        self.wait(4.5)


class S09RevealBroca(SpokenScene):
    def construct(self):
        shell, surface, bundles, hubs = frontal_section()
        question, boxes, choices = broca_question()
        self.add(shell, surface, bundles, hubs, question, boxes, choices, scope_tag())
        patch = lesion_patch((-4.75, 0.85))
        self.at("Deeper pathways")
        self.play(boxes[1].animate.set_fill(CORAL, opacity=0.88),
                  choices[1].box.animate.set_fill(CORAL, opacity=0.42),
                  surface.animate.set_stroke(opacity=0.48), FadeIn(patch),
                  *(tract.animate.set_stroke(width=25) for tract in bundles), run_time=0.50)
        self.at("injury stayed")
        self.play(Transform(patch, lesion_patch((-3.86, 0.04))), run_time=1.58)
        self.at("Both reached bundles")
        self.play(Transform(patch, lesion_patch((-2.92, -0.70))), run_time=1.44)
        self.at("distant language hubs")
        connected = VGroup(*(glow(hub, color=GOLD, radius=0.26) for hub in hubs[1:]))
        self.play(LaggedStart(*(Create(ring) for ring in connected), lag_ratio=0.36), run_time=1.27)
        self.at("white matter")
        white_matter = boxed_label("White-matter pathways", GOLD, size=34, fill_opacity=0.24).move_to(point(-1.6, -2.97))
        self.play(FadeOut(VGroup(question, boxes, choices)), FadeIn(white_matter),
                  *(tract.animate.set_stroke(GOLD, width=27) for tract in bundles), run_time=0.76)
        self.at("no documented repeat")
        repeat = boxed_label("No documented\nrepeat", TEXT, size=32, fill_opacity=0.25).move_to(point(4.76, 0.65))
        self.play(FadeIn(repeat), run_time=0.82)
        self.at("those scans")
        self.play(FadeOut(connected), run_time=0.55)
        self.at("Other stroke studies")
        other = boxed_label("Other stroke\nstudies", TEXT, size=36, fill_opacity=0.25).move_to(point(4.76, 0.65))
        self.play(swap(repeat, other, 0.94))
        self.at("link damage")
        self.play(patch.animate.set_fill(CORAL, opacity=0.92), run_time=1.12)
        self.at("lasting difficulty")
        consequence = boxed_label("Speech production\ndifficulties", CORAL, size=28,
                                  fill_opacity=0.29).move_to(point(4.76, -1.05))
        self.play(FadeIn(consequence), run_time=0.98)
        self.finish()


def overhead_brain():
    """Top-down head with two separate local language networks."""
    head = Ellipse(width=7.3, height=5.75, stroke_color=GREY, stroke_width=3.4,
                   fill_color=GREY, fill_opacity=0.28).move_to(point(0, -0.13))
    nose = contour((-0.34, 2.47), [(-0.20, 2.81, -0.17, 2.99, 0, 2.99),
                                   (0.17, 2.99, 0.20, 2.81, 0.34, 2.47)], GREY, 3)
    left = contour((-0.17, 1.56), [
        (-0.40, 2.44, -1.31, 2.39, -1.85, 1.98),
        (-2.55, 1.80, -2.98, 1.03, -2.77, 0.32),
        (-3.19, -0.30, -2.91, -1.23, -2.48, -1.58),
        (-2.21, -2.24, -1.33, -2.49, -0.86, -2.18),
        (-0.22, -2.11, -0.12, -1.49, -0.18, -0.92),
        (-0.31, -0.46, -0.05, 0.03, -0.20, 0.52),
        (-0.27, 0.92, -0.10, 1.17, -0.17, 1.56),
    ], GOLD, 3.2, fill=0.27)
    right = left.copy().flip(UP, about_point=ORIGIN)
    nodes = [point(-2.06, 1.00), point(-0.83, 0.26), point(-1.95, -1.24)]
    tracks = [
        contour(tuple(nodes[0][:2]), [(-1.85, 0.56, -1.10, 0.67, -0.83, 0.26),
                                      (-0.59, -0.09, -1.03, -0.39, -1.39, -0.53),
                                      (-1.76, -0.67, -1.79, -0.95, -1.95, -1.24)], PURPLE, 23),
        contour(tuple(nodes[0][:2]), [(-2.35, 0.20, -2.42, -0.63, -1.95, -1.24)], PURPLE, 17),
    ]
    left_network = VGroup(*tracks, *(Dot(p, radius=0.28, color=PURPLE) for p in nodes))
    right_network = left_network.copy().flip(UP, about_point=ORIGIN)
    return VGroup(head, nose, left, right), left_network, right_network


class S10LateralizationMyth(SpokenScene):
    def construct(self):
        brain, left, right = overhead_brain()
        self.add(brain, scope_tag())
        self.at("leans left")
        right[:2].set_stroke(opacity=0.25)
        right[2:].set_fill(opacity=0.25)
        self.play(Create(left), FadeIn(right), run_time=1.15)
        typical = boxed_label("Usually left\nfor language", PURPLE, size=32, fill_opacity=0.26,
                              pad=0.24).move_to(point(-5.26, 0.59))
        self.play(FadeIn(typical), run_time=0.54)
        self.at("most left handers")
        ring = glow(left[-2], color=PURPLE, radius=0.29)
        self.play(Create(ring), *(hub.animate.scale(1.36) for hub in left[-3:]), run_time=0.88)
        self.at("small share")
        self.play(FadeOut(typical), FadeOut(ring), run_time=0.47)
        example = boxed_label("Some\nright-handers", PURPLE, size=28, fill_opacity=0.26,
                              pad=0.12).move_to(point(5.48, 0.61))
        self.at("lean right", lead=0.48)
        self.play(*(curve.animate.set_stroke(opacity=0.23) for curve in left[:2]),
                  *(node.animate.set_fill(opacity=0.23) for node in left[2:]),
                  *(curve.animate.set_stroke(width=27, opacity=1) for curve in right[:2]),
                  *(node.animate.set_fill(opacity=1) for node in right[2:]),
                  FadeIn(example), run_time=1.06)
        self.at("When one side")
        self.play(FadeOut(example), run_time=0.40)
        self.at("specific job")
        job = boxed_label("Language", PURPLE, size=35, box=(2.53, 1.12),
                          fill_opacity=0.39).move_to(point(5.17, 0.61))
        self.play(FadeIn(job), *(hub.animate.scale(1.36) for hub in right[-3:]), run_time=0.79)
        self.at("called lateralization")
        term = label("Lateralization", 0, 3.47, TEXT, 36)
        self.play(FadeIn(term), run_time=0.77)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        head, shades = head_world(), comparison()
        self.add(head, shades, scope_tag())
        self.at("words may nudge")
        rays = sightlines(head, shades)
        self.play(Create(rays), run_time=0.76)
        words = word_tag("word labels", -3.52, 1.68)
        track, base = sorting_track()
        self.play(FadeIn(words), FadeIn(track), FadeIn(base), run_time=0.60)
        self.at("without locking sight")
        nudge(self, track, 1.18)
        self.at("Connected hubs")
        hubs, links, wave = speech_route(compact=True)
        self.play(head.core[0].animate.set_fill(GOLD, opacity=0.56),
                  LaggedStart(*(GrowFromCenter(hub) for hub in hubs), lag_ratio=0.3), run_time=0.72)
        self.play(LaggedStart(*(Create(dash) for _, dash in links), lag_ratio=0.3), run_time=0.72)
        self.at("turn speech sounds")
        self.play(Create(wave), run_time=0.65)
        signal = Dot(wave.get_end(), radius=0.27, color=TEAL).set_z_index(1)
        self.play(GrowFromCenter(signal), run_time=0.43)
        self.at("into meaning")
        meaning = boxed_label("Meaning", TEAL, size=34, fill_opacity=0.32).move_to(point(2.75, -3.30))
        self.play(FadeIn(meaning), run_time=0.22)
        send_signal(self, signal, links[0][0], 0.65)
        self.at("plan what to say")
        planning = boxed_label("Speech planning", TEAL, size=34,
                               fill_opacity=0.32).move_to(point(2.75, -3.30))
        self.play(swap(meaning, planning, 0.45))
        send_signal(self, signal, links[1][0], 1.08)
        self.finish()


class S12End(EndCard):
    LINE = "Connected brain networks support language that can nudge quick sorting."
