"""How Memory Splits the Work — a schematic of the lesson's memory systems."""

from bp_parts import *
from bp_style import EndCard

# AMBER: sensory input. TEAL: working memory. BLUE: explicit memory.
# GREEN: implicit memory. RED: fading or damage. GOLD: retrieval and lasting links.
AMBER = "#F5BA60"
SENSORY_X, WORK_X, LONG_X = -4.53, -0.63, 3.78
UPPER_Y, LOWER_Y = 1.28, -1.28
LESSON_TITLE = "Memory Systems: Encoding, Storage and Retrieval"
FILM_TITLE = "How Memory Splits the Work"


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=32):
    return T(text, size=size, color=color).move_to(point(x, y))


def panel(x, y, width, height, color, opacity=0.24):
    return RoundedRectangle(
        corner_radius=min(0.23, width / 3, height / 3), width=width, height=height, stroke_color=color,
        stroke_opacity=0.7, stroke_width=2, fill_color=color, fill_opacity=opacity,
    ).move_to(point(x, y))


def arrow(start, end, color):
    return Arrow(start, end, buff=0, color=color, stroke_width=4, tip_length=0.17)


def token(x, y, color, kind="encode", size=0.32):
    if kind == "sight":
        shape = Triangle()
    elif kind == "sound":
        shape = Circle()
    elif kind == "event":
        shape = RoundedRectangle(corner_radius=0.16, width=1.28, height=1.0)
    else:
        shape = Square().rotate(PI / 4)
    return shape.scale_to_fit_height(size).set_stroke(color, 2.2).set_fill(
        color, opacity=0.7
    ).move_to(point(x, y))


def star_vertices(center, radius):
    angles = PI / 2 + np.arange(10) * PI / 5
    radii = np.where(np.arange(10) % 2 == 0, radius, radius * 0.46)
    return [center + point(r * np.cos(a), r * np.sin(a)) for r, a in zip(radii, angles)]


def star_board(center, radius):
    """The mirror-drawing corridor, with the same geometry every time it appears."""
    outer = Polygon(*star_vertices(center, radius * 1.13), stroke_color=GREEN,
                    stroke_width=2, fill_color=GREEN, fill_opacity=0.15)
    inner = Polygon(*star_vertices(center, radius * 0.87), stroke_color=GREEN,
                    stroke_width=2, fill_color=BG, fill_opacity=0.94)
    return VGroup(outer, inner)


def star_trace(center, radius, slipped_edges=()):
    """An illustrative pen path. Marked excursions cross the guide's outer edge."""
    vertices = star_vertices(center, radius)
    points = [vertices[0]]
    for i, (start, end) in enumerate(zip(vertices, vertices[1:] + vertices[:1])):
        if i in slipped_edges:
            middle = (start + end) / 2
            points.extend((interpolate(start, middle, 0.55), center + 1.37 * (middle - center),
                           interpolate(middle, end, 0.58)))
        points.append(end)
    trace = VMobject(stroke_color=GREEN, stroke_width=8)
    trace.set_points_as_corners(points)
    return trace


HOOK_STAR = point(3.45, -0.01)
HOOK_RADIUS = 1.68


def opening_workspace():
    split = TwoPanel("", "", width=12.2, top=2.47, bottom=-2.75, gap=0.42,
                     colors=(BLUE, GREEN))
    # These two fills are the recall card and the mirror-tracing station.
    split.left_frame.set_fill(BLUE, opacity=0.24)
    split.right_frame.set_fill(GREEN, opacity=0.24)
    fragment = conversation_fragment(point(-3.15, -0.62))
    question = label("?", -3.15, 0.65, BLUE, 110)
    mirror = RoundedRectangle(corner_radius=0.1, width=3.66, height=0.23,
                             stroke_color=GREY, stroke_width=2, fill_color=BLUE,
                             fill_opacity=0.23).move_to(point(3.45, 2.16))
    return split, fragment, question, mirror, star_board(HOOK_STAR, HOOK_RADIUS)


def conversation_fragment(center):
    bubble = RoundedRectangle(corner_radius=0.17, width=2.55, height=0.82,
                               stroke_color=BLUE, stroke_width=2, fill_color=BLUE,
                               fill_opacity=0.16).move_to(center)
    tail = Polygon(center + point(-0.78, -0.38), center + point(-0.78, -0.65),
                   center + point(-0.42, -0.39), stroke_width=0,
                   fill_color=BLUE, fill_opacity=0.74)
    marks = VGroup(*[
        Line(center + point(-0.68, y), center + point(end, y), color=BLUE, stroke_width=5)
        for y, end in ((0.14, 0.70), (-0.14, 0.32))
    ])
    return VGroup(bubble, tail, marks)


def recall_heading():
    return label("New conversations", -3.15, 1.62, BLUE, 35)


def trial_total():
    return label("30 trials, 3 days", 3.45, -2.39, GREEN, 30)


def camera_icon():
    center = point(0, -0.1)
    housing = panel(0, -0.1, 3.65, 2.42, BLUE, opacity=0.3)
    lens = Circle(radius=0.8, color=BLUE, stroke_width=5,
                  fill_color=BLUE, fill_opacity=0.21).move_to(center)
    inner = Circle(radius=0.46, color=BLUE, stroke_width=3).move_to(center)
    finder = RoundedRectangle(corner_radius=0.11, width=1.13, height=0.42,
                              color=BLUE, fill_color=BLUE, fill_opacity=0.34).move_to(point(-0.8, 1.35))
    return VGroup(housing, lens, inner, finder)


def encoding_funnel():
    return Polygon(
        point(-5.72, 1.46), point(-3.34, 0.39), point(-3.34, -0.90), point(-5.72, -1.96),
        stroke_color=AMBER, stroke_width=3, fill_color=AMBER, fill_opacity=0.27,
    )


def flows(split=True):
    """Fixed landmarks for the sensory zone, workbench and long-term chambers."""
    sensory = panel(SENSORY_X, 0, 3.27, 4.98, AMBER)
    work = panel(WORK_X, 0, 3.32, 4.98, TEAL, opacity=0.27)
    if split:
        long_term = VGroup(chamber(LONG_X, UPPER_Y, BLUE), chamber(LONG_X, LOWER_Y, GREEN))
    else:
        long_term = panel(LONG_X, 0, 4.48, 4.98, GOLD)
    return sensory, work, long_term


def chamber(x, y, color):
    return panel(x, y, 4.48, 2.38, color, opacity=0.24)


def stage_labels():
    return (
        label("Sensory memory", SENSORY_X, 1.91, AMBER, 28),
        label("Working memory", WORK_X, 1.91, TEAL, 28),
    )


def route_labels(x=LONG_X):
    return (
        label("Explicit memory", x, UPPER_Y + 0.77, BLUE),
        label("Implicit memory", x, LOWER_Y + 0.84, GREEN),
    )


def raw_tokens():
    return VGroup(
        token(-5.36, 0.91, AMBER, "sight", 0.68),
        token(-4.56, 0.30, AMBER, "sound", 0.57),
        token(-5.22, -0.43, AMBER, "sound", 0.68),
        token(-4.94, -1.39, AMBER, "sight", 0.59),
        token(-3.72, -0.81, AMBER, "sight", 0.58),
    )


def work_tokens():
    return VGroup(*[token(x, y, TEAL, "encode", 0.55)
                    for y in (0.52, -0.59) for x in (-1.25, -0.01)])


def episodic_icon(x, y, color=BLUE):
    """A picture on a single event card."""
    frame = panel(x, y, 1.07, 0.78, color, opacity=0.18)
    sun = Dot(point(x + 0.22, y + 0.15), radius=0.075, color=color)
    hill = Polygon(point(x - 0.39, y - 0.22), point(x - 0.12, y + 0.11),
                   point(x + 0.35, y - 0.22), stroke_width=0,
                   fill_color=color, fill_opacity=0.82)
    return VGroup(frame, sun, hill)


def fact_icon(x, y):
    book = panel(x, y, 1.08, 0.78, BLUE, opacity=0.18)
    spine = Line(point(x, y + 0.29), point(x, y - 0.28), color=BLUE, stroke_width=2)
    writing = VGroup(*[
        Line(point(x + dx, y + dy), point(x + dx + 0.26, y + dy), color=BLUE, stroke_width=2)
        for dx in (-0.42, 0.12) for dy in (-0.11, 0.10)
    ])
    return VGroup(book, spine, writing)


def explicit_cards():
    return episodic_icon(LONG_X - 1.08, 1.27), fact_icon(LONG_X + 1.08, 1.27)


def skill_star(x=LONG_X):
    center, radius = point(x + 1.1, -1.68), 0.55
    return star_board(center, radius), center, radius


def brain_outline(center, width, height):
    outline = VMobject(stroke_color=GREY, stroke_width=3, fill_color=BLUE, fill_opacity=0.15)
    silhouette = [
        (-0.47, -0.05), (-0.46, 0.20), (-0.33, 0.40), (-0.12, 0.49), (0.05, 0.47),
        (0.24, 0.46), (0.42, 0.32), (0.49, 0.13), (0.47, -0.05), (0.37, -0.20),
        (0.23, -0.24), (0.19, -0.41), (0.08, -0.45), (0.03, -0.29),
        (-0.18, -0.29), (-0.35, -0.24), (-0.47, -0.05),
    ]
    outline.set_points_smoothly([center + point(x * width, y * height) for x, y in silhouette])
    return outline


def bottleneck(x=LONG_X):
    """The two red walls narrow the route for new explicit memories."""
    cx = x - 0.63
    upper = Polygon(point(cx - 0.29, 1.71), point(cx, 1.19), point(cx + 0.29, 1.71))
    lower = Polygon(point(cx - 0.29, 0.41), point(cx, 0.93), point(cx + 0.29, 0.41))
    return VGroup(upper, lower).set_stroke(RED, 2).set_fill(RED, 0.46)


def break_mark(x, y, radius=0.21):
    return VGroup(Line(point(x - radius, y - radius), point(x + radius, y + radius)),
                  Line(point(x - radius, y + radius), point(x + radius, y - radius))).set_stroke(RED, 5)


def hm_routes():
    """The final H.M. picture, held across the prediction and brought into the reveal."""
    explicit = chamber(LONG_X, UPPER_Y, BLUE)
    implicit = chamber(LONG_X, LOWER_Y, GREEN)
    implicit.set_fill(GREEN, 0.38)
    explicit_name, implicit_name = route_labels()
    gap = bottleneck()
    trace_board, center, radius = skill_star()
    route = arrow(point(2.07, -1.52), point(3.78, -1.52), GREEN)
    trace = star_trace(center, radius)
    return explicit, implicit, explicit_name, implicit_name, gap, route, trace_board, trace


PREDICTION = "One split, two systems?"
CHOICES = ("Yes, alone", "Not alone")


def prediction_card():
    card = question_card(PREDICTION, y=3.10, size=44)
    card.question.set_x(-0.23)
    choices = VGroup(*(boxed_label(text, size=31, color=TEXT, fill_opacity=0.12,
                                  box=(2.56, 0.71)) for text in CHOICES)).arrange(RIGHT, buff=0.71)
    choices.move_to(point(-0.22, -3.06))
    markers = VGroup(*[Circle(radius=0.105, stroke_color=TEXT, stroke_width=2)
                       .next_to(choice, LEFT, buff=0.13) for choice in choices])
    return card.question, choices, markers


def prediction_backdrop():
    return VGroup(
        brain_outline(point(-2.65, 0.1), 6.55, 4.88).set_fill(BLUE, 0.11),
        *hm_routes(),
        label("Single dissociation", -2.76, -0.12, TEXT, 38),
        scope_tag(size=28),
    )


class S00Hook(SpokenScene):
    def construct(self):
        split, fragment, question, mirror, board = opening_workspace()
        initial = star_trace(HOOK_STAR, HOOK_RADIUS, (0, 2, 4, 6, 9))
        self.add(split, fragment, question, mirror, board, scope_tag(size=28))
        self.at("his hands learn")
        self.play(Create(initial), run_time=2.95, rate_func=linear)
        self.at("in 1953")
        patient = label("Patient H.M. · 1953", -3.15, 2.97, TEXT, 36)
        self.play(FadeIn(patient), run_time=0.65)
        self.at("brain surgery")
        self.play(fragment.animate.scale(1.22).set_color(RED),
                  split.left_frame.animate.set_fill(RED, 0.27), run_time=1.48)
        self.at("remember new conversations")
        self.play(FadeIn(recall_heading()), run_time=0.56)
        self.play(FadeOut(fragment), split.left_frame.animate.set_fill(BLUE, 0.24), run_time=0.80)
        self.at("yet across", lead=1.50)
        trials = ValueTracker(1)
        count = counter("Trial {:.0f}", trials, at=point(3.45, -2.39), size=30, color=GREEN, mono=False)
        self.play(FadeIn(count), FadeOut(patient), run_time=0.38)
        self.play(trials.animate.set_value(30), run_time=1.72, rate_func=linear)
        count.clear_updaters()
        self.at("three days", lead=0.47)
        self.play(swap(count, trial_total(), run_time=0.46), run_time=0.46)
        self.at("his mirror star")
        cleaner = star_trace(HOOK_STAR, HOOK_RADIUS, (3,))
        self.play(FadeOut(initial, run_time=0.90), Create(cleaner, run_time=2.55, rate_func=linear),
                  split.right_frame.animate(run_time=2.55).set_fill(GREEN, 0.37))
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        split, _, question, mirror, board = opening_workspace()
        earlier = star_trace(HOOK_STAR, HOOK_RADIUS, (3,))
        split.right_frame.set_fill(GREEN, 0.37)
        title = T(self.TITLE, size=52, font=TITLE_FONT).move_to(point(0, 3.17))
        self.add(split, question, mirror, board, earlier, recall_heading(), trial_total(), scope_tag(size=28))
        self.play(FadeIn(title), Indicate(question, color=BLUE, scale_factor=1.04),
                  FadeOut(earlier), FadeIn(star_trace(HOOK_STAR, HOOK_RADIUS)), run_time=1.85)
        self.wait(max(0.07, self.narration_s - self.elapsed()))


class S02ThreeProcesses(SpokenScene):
    def construct(self):
        split, _, question, mirror, board = opening_workspace()
        split.right_frame.set_fill(GREEN, 0.37)
        title = T(FILM_TITLE, size=52, font=TITLE_FONT).move_to(point(0, 3.17))
        diagram = VGroup(split, question, mirror, board, recall_heading(), trial_total(),
                         star_trace(HOOK_STAR, HOOK_RADIUS), title)
        tag = scope_tag(size=28)
        self.add(diagram, tag)
        self.at("solve that puzzle")
        camera = camera_icon()
        self.play(FadeOut(diagram, run_time=0.65), run_time=0.65)
        camera.scale(1.55)
        self.play(GrowFromCenter(camera), run_time=2.45)
        self.at("video camera")
        slash = Line(point(-3.13, -2.32), point(3.14, 2.19), color=RED, stroke_width=10)
        self.play(Create(slash), run_time=0.90)
        self.at("exact recordings")
        self.play(FadeOut(VGroup(camera, slash)), run_time=1.8)
        sensory, work, storage = flows(split=False)
        funnel = encoding_funnel()
        self.at("instead encoding", lead=0.65)
        self.play(FadeIn(sensory), FadeIn(funnel), run_time=0.6)
        self.play(FadeIn(label("Encoding", SENSORY_X, 1.96, AMBER)), run_time=0.42)
        raw = VGroup(token(-5.47, 0.63, AMBER, "sight", 0.36),
                     token(-5.37, -0.16, AMBER, "sound", 0.38),
                     token(-5.47, -0.98, AMBER, "sight", 0.33))
        codes = VGroup(*[token(x, -0.31, TEAL) for x in (-3.66, -3.2, -2.72)])
        self.play(LaggedStart(*[FadeIn(v) for v in raw], lag_ratio=0.25), run_time=0.62)
        self.play(*[Transform(a, b) for a, b in zip(raw, codes)], run_time=1.02)
        self.at("storage holds", lead=0.42)
        parked = VGroup(*[token(LONG_X + dx, -0.28, GOLD, size=0.38) for dx in (-0.62, 0, 0.62)])
        self.play(FadeIn(work), FadeIn(storage), run_time=0.83)
        self.play(FadeIn(label("Storage", LONG_X, 1.96, GOLD)),
                  *[Transform(a, b) for a, b in zip(raw, parked)], run_time=0.68)
        self.at("retrieval pulls")
        returning = arrow(point(2.61, -1.34), point(-0.3, -1.34), GOLD)
        retrieved = raw[0]
        self.play(Create(returning), retrieved.animate.move_to(point(2.57, -1.34)), run_time=0.48)
        self.play(FadeIn(label("Retrieval", 0.34, -2.98, GOLD)),
                  retrieved.animate.move_to(point(-0.44, -1.34)), run_time=0.98)
        self.finish()


class S03SensoryToWorking(SpokenScene):
    def construct(self):
        sensory, work, storage = flows(split=False)
        sensory_name, work_name = stage_labels()
        raw = raw_tokens()
        self.add(sensory, work, storage, scope_tag(size=28))
        self.at("sensory memory", lead=0)
        self.play(FadeIn(raw[0]), FadeIn(raw[2]), sensory.animate.set_fill(AMBER, 0.40), run_time=0.65)
        self.play(FadeIn(sensory_name), run_time=0.5)
        self.at("raw sights and sounds")
        self.play(LaggedStart(FadeIn(raw[1]), FadeIn(raw[3]), FadeIn(raw[4]), lag_ratio=0.42), run_time=1.4)
        self.at("most fade")
        fading = VGroup(raw[0], raw[2], raw[3])
        self.play(fading.animate.set_color(RED), run_time=0.5)
        self.play(FadeOut(fading), sensory.animate.set_fill(AMBER, 0.24), run_time=1.0)
        self.at("with attention")
        lens = Circle(radius=0.79, color=AMBER, stroke_width=5, fill_color=AMBER,
                      fill_opacity=0.29).move_to(point(-5.01, 0.73))
        attention = label("Attention", -4.53, -2.0, AMBER)
        self.play(Create(lens), run_time=0.4)
        self.play(lens.animate.move_to(raw[1]), FadeIn(attention), run_time=0.70)
        self.at("selected input")
        self.play(lens.animate.move_to(raw[4]), run_time=0.88)
        self.at("enter working memory")
        active = work_tokens()
        self.play(FadeOut(lens), FadeOut(attention), Transform(raw[1], active[0]),
                  Transform(raw[4], active[1].copy().shift(DOWN * 1.11)),
                  work.animate.set_fill(TEAL, 0.39), run_time=1.38)
        self.play(FadeIn(work_name), run_time=0.45)
        self.at("manipulating thoughts")
        self.play(raw[4].animate.move_to(active[1]), raw[1].animate.shift(LEFT * 0.23),
                  work.animate.set_fill(TEAL, 0.53), run_time=1.26)
        self.play(raw[1].animate.move_to(active[0]), run_time=0.42)
        self.at("without silent repeating")
        condition = label("No repetition or grouping", -0.63, -3.05, TEXT)
        self.play(FadeIn(condition), work.animate.set_fill(TEAL, 0.39), run_time=0.72)
        self.at("young adults")
        group = label("Young adults", WORK_X, 1.23, TEXT, 30)
        self.play(FadeIn(group), FadeIn(active[2]), FadeIn(active[3]),
                  work.animate.set_fill(TEAL, 0.28), run_time=0.6)
        self.at("about four items")
        estimate = label("About 4\ncore items", WORK_X, -1.76, TEAL, 29)
        self.play(FadeIn(estimate), run_time=0.45)
        self.play(FadeOut(condition), FadeOut(group), run_time=0.7)
        self.finish()


def bench_units(center_x=0):
    return VGroup(*[token(center_x + x, y, AMBER, "sound", 0.23)
                    for x, y in ((-3.18, 0.62), (-2.28, -0.95), (-0.89, 0.14),
                                 (0.84, 0.72), (2.25, -0.83), (3.19, 0.16))])


def bench_parts():
    executive = panel(0, 1.91, 7.96, 1.22, TEAL, 0.32)
    loop = panel(-2.04, 0.05, 3.86, 2.25, TEAL, 0.32)
    sketch = panel(2.04, 0.05, 3.86, 2.25, TEAL, 0.32)
    buffer = panel(0, -1.94, 7.96, 1.22, TEAL, 0.32)
    return VGroup(executive, loop, sketch, buffer)


class S04WorkbenchParts(SpokenScene):
    def construct(self):
        sensory, work, storage = flows(split=False)
        sensory_name, work_name = stage_labels()
        work.set_fill(TEAL, 0.28)
        dots = bench_units()
        chunks = VGroup(panel(-2.0, -0.15, 1.31, 1.17, TEAL, 0.38),
                        panel(2.0, -0.15, 1.31, 1.17, TEAL, 0.38))
        active = work_tokens()
        estimate = label("About 4\ncore items", WORK_X, -1.76, TEAL, 29)
        self.add(sensory, work, storage, sensory_name, work_name, active, estimate, scope_tag(size=28))
        self.at("grouping pieces")
        self.play(FadeOut(sensory), FadeOut(storage), FadeOut(sensory_name), FadeOut(work_name),
                  FadeOut(estimate), FadeOut(active), run_time=0.38)
        self.play(Transform(work, panel(0, 0, 8.48, 5.52, TEAL, 0.24)), run_time=0.78)
        self.play(FadeIn(dots), run_time=0.51)
        targets = [point(cx + dx, dy) for cx in (-2, 2)
                   for dx, dy in ((-0.30, 0.06), (0.30, 0.06), (0, -0.38))]
        self.play(LaggedStart(*[d.animate.move_to(p) for d, p in zip(dots, targets)], lag_ratio=0.12),
                  run_time=1.92)
        self.at("packs more detail")
        chunking = label("Chunking", 0, 1.62, TEAL, 40)
        work.set_z_index(-2)
        for c in chunks:
            c.set_z_index(-1)
        self.play(FadeIn(chunks), FadeIn(chunking), run_time=0.6)
        self.play(chunks[0].animate.move_to(point(-0.88, -0.15)), chunks[1].animate.move_to(point(0.88, -0.15)),
                  *[dot.animate.shift((1 if i < 3 else -1) * RIGHT * 1.12)
                    for i, dot in enumerate(dots)], run_time=1.63)
        self.at("model a central")
        parts = bench_parts()
        self.play(FadeOut(dots), FadeOut(chunks), FadeOut(chunking), FadeOut(work), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(p) for p in parts], lag_ratio=0.08), run_time=0.9)
        pointer = arrow(point(-1.24, 1.83), point(-0.47, 1.83), AMBER)
        executive = label("Central executive", 0, 3.02, TEAL, 36)
        self.play(GrowArrow(pointer), FadeIn(executive), run_time=0.42)
        self.at("directs attention")
        self.play(pointer.animate.shift(RIGHT * 2.11), parts[0].animate.set_stroke(TEAL, 5), run_time=1.22)
        self.at("phonological loop")
        loop = Circle(radius=0.77, color=TEAL, stroke_width=3).move_to(point(-2.04, 0.05))
        pulse_dot = Dot(loop.get_right(), radius=0.14, color=TEAL)
        sound_name = label("Phonological loop", 0, 3.02, TEAL, 36)
        self.play(swap(executive, sound_name), FadeOut(pointer), Create(loop),
                  parts[0].animate.set_stroke(TEAL, 2), parts[1].animate.set_stroke(TEAL, 5), run_time=0.85)
        self.play(MoveAlongPath(pulse_dot, loop), run_time=2.33, rate_func=linear)
        self.at("visual spatial sketch pad")
        triangle = token(2.04, 0.05, TEAL, "sight", 1.10)
        spatial = label("Visuospatial sketchpad", 0, 3.02, TEAL, 36)
        self.play(swap(sound_name, spatial), FadeOut(loop), FadeOut(pulse_dot), FadeIn(triangle),
                  parts[1].animate.set_stroke(TEAL, 2), parts[2].animate.set_stroke(TEAL, 5), run_time=1.04)
        self.at("rotates images")
        self.play(Rotate(triangle, angle=PI / 1.6), run_time=1.32)
        self.at("episodic buffer")
        picture = episodic_icon(-2.56, -1.94, TEAL)
        sound = token(2.56, -1.94, TEAL, "sound", 0.43)
        buffer = label("Episodic buffer", 0, 3.02, TEAL, 36)
        self.play(swap(spatial, buffer), FadeOut(triangle), FadeIn(picture), FadeIn(sound),
                  parts[2].animate.set_stroke(TEAL, 2), parts[3].animate.set_stroke(TEAL, 5), run_time=0.84)
        self.at("assembles scenes")
        self.play(picture.animate.move_to(point(-0.27, -1.94)), sound.animate.move_to(point(0.64, -1.94)),
                  run_time=1.2)
        self.at("links the workbench")
        link = DoubleArrow(point(4.04, -1.94), point(4.81, -1.94), buff=0, color=GOLD,
                           stroke_width=4, tip_length=0.15)
        store = panel(5.57, -1.94, 1.34, 1.22, GOLD, 0.26)
        long_name = label("Long-term\nmemory", 5.36, -0.76, GOLD, 29)
        self.play(FadeIn(store), Create(link), run_time=0.52)
        self.play(FadeIn(long_name), TransformFromCopy(picture, episodic_icon(5.57, -1.94, GOLD)),
                  run_time=1.16)
        self.finish()


class S05GuidingIdeaAndBranches(SpokenScene):
    def construct(self):
        sensory, work, single_store = flows(split=False)
        _, _, branches = flows()
        explicit, implicit = branches
        sensory_name, work_name = stage_labels()
        explicit_name, implicit_name = route_labels()
        tag = scope_tag(size=28)
        self.add(sensory, work, single_store, sensory_name, work_name, tag)
        self.at("memory is not one vault")
        self.play(ReplacementTransform(single_store, branches), run_time=2.05)
        self.at("separate systems encode")
        top = arrow(point(0.34, 0.57), point(2.67, 1.12), BLUE)
        bottom = arrow(point(0.34, -0.57), point(2.67, -1.49), GREEN)
        self.play(GrowArrow(top), GrowArrow(bottom), run_time=1.12)
        event, fact = explicit_cards()
        incoming = token(0.38, 0.57, TEAL, size=0.40)
        skill = token(0.38, -0.57, TEAL, size=0.40)
        self.at("store and retrieve")
        self.play(FadeIn(incoming), FadeIn(skill), run_time=0.35)
        self.play(Transform(incoming, event), skill.animate.move_to(point(2.6, -1.47)).set_color(GREEN),
                  explicit.animate.set_fill(BLUE, 0.37), implicit.animate.set_fill(GREEN, 0.36),
                  run_time=2.55)
        self.at("explicit memory holds")
        self.play(FadeIn(explicit_name), explicit.animate.set_fill(BLUE, 0.53), run_time=0.90)
        self.at("life events")
        event_focus = panel(LONG_X - 1.08, 1.23, 1.70, 1.00, BLUE, 0.14)
        event_focus.set_stroke(GOLD, width=3, opacity=0.9)
        event_focus.set_z_index(1)
        incoming.set_z_index(2)
        self.play(FadeIn(event_focus), FadeOut(top),
                  explicit.animate.set_fill(BLUE, 0.24), run_time=1.14)
        events_label = label("Episodic events", LONG_X, 0.44, BLUE, 28)
        self.at("called episodic memories")
        self.play(FadeIn(events_label), run_time=0.62)
        self.at("general facts")
        fact_focus = event_focus.copy().set_x(LONG_X + 1.08)
        fact.set_z_index(2)
        self.play(FadeOut(events_label), FadeOut(event_focus),
                  FadeIn(fact_focus), FadeIn(fact), run_time=0.97)
        facts_label = label("Semantic facts", LONG_X, 0.44, BLUE, 28)
        self.at("called semantic memories")
        self.play(FadeIn(facts_label), run_time=0.48)
        recall = arrow(point(1.42, 1.28), point(-0.18, 1.28), GOLD)
        returning = token(1.50, 1.28, BLUE, "event", 0.56)
        self.play(GrowArrow(recall), FadeOut(fact_focus), run_time=0.50)
        self.play(returning.animate.move_to(point(-0.34, 1.28)),
                  work.animate.set_fill(TEAL, 0.41), run_time=0.88)
        self.at("without conscious recall")
        self.play(FadeOut(recall), FadeOut(returning), FadeOut(facts_label),
                  work.animate.set_fill(TEAL, 0.27),
                  implicit.animate.set_fill(GREEN, 0.44), run_time=1.0)
        board, center, radius = skill_star()
        self.at("implicit memory supports")
        self.play(FadeIn(implicit_name), FadeIn(board), FadeOut(skill), FadeOut(bottom), run_time=0.72)
        skill_name = label("Skills", 3.18, -1.9, GREEN, 30)
        trace = star_trace(center, radius, (3,))
        self.at("supports skills")
        self.play(FadeIn(skill_name), Create(trace), run_time=1.04)
        cue_token = token(2.72, -1.52, GREEN, "sound", 0.55)
        response = token(4.91, -1.52, GREEN, "event", 0.96).set_fill(GREEN, opacity=0.18)
        cue_line = arrow(point(3.21, -1.52), point(4.16, -1.52), GREEN)
        cue_name = label("Learned cue and response", 2.49, -2.83, GREEN, 30)
        self.at("learned cue responses")
        self.play(FadeOut(board), FadeOut(trace), FadeOut(skill_name), run_time=0.37)
        self.play(FadeIn(cue_token), GrowArrow(cue_line), FadeIn(response), FadeIn(cue_name), run_time=0.54)
        self.play(response.animate.set_fill(GREEN, opacity=0.93),
                  implicit.animate.set_fill(GREEN, 0.47), run_time=0.65)
        self.at("exposure can speed")
        priming = label("Priming", LONG_X, -2.96, GREEN, 32)
        self.play(FadeOut(response), FadeOut(cue_name), FadeOut(cue_line),
                  implicit.animate.set_fill(GREEN, 0.24), run_time=0.46)
        start, end = point(2.72, -1.52), point(5.38, -1.52)
        self.play(cue_token.animate.move_to(end), run_time=1.38, rate_func=linear)
        self.at("called priming")
        repeated = token(*start[:2], GREEN, "sound", 0.55)
        self.play(FadeOut(cue_token), FadeIn(repeated), FadeIn(priming), run_time=0.30)
        self.play(repeated.animate.move_to(end), implicit.animate.set_fill(GREEN, 0.38),
                  run_time=0.54, rate_func=linear)
        self.finish()


class S06HmSplit(SpokenScene):
    def construct(self):
        sensory, work, _ = flows()
        sensory_name, work_name = stage_labels()
        old_zones = VGroup(sensory, work, sensory_name, work_name)
        explicit, implicit, explicit_name, implicit_name, gap, route, board, trace = hm_routes()
        brain = brain_outline(point(-2.65, 0.1), 6.55, 4.88)
        implicit.set_fill(GREEN, 0.24)
        self.add(old_zones, explicit, implicit, explicit_name, implicit_name, scope_tag(size=28))
        self.at("the mirror star")
        self.play(FadeOut(old_zones), FadeIn(board), GrowArrow(route), run_time=0.53)
        self.play(FadeIn(brain), run_time=0.68)
        initial = star_trace(*skill_star()[1:], (0, 3, 6))
        self.play(Create(initial), run_time=1.06)
        self.at("surgery removed tissue")
        feeding = arrow(point(-0.55, 1.06), point(2.74, 1.06), TEAL)
        self.play(GrowArrow(feeding), GrowFromCenter(gap),
                  explicit.animate.set_fill(RED, 0.29), run_time=1.26)
        inner_name = label("Inner temporal lobes", -2.76, -0.12, RED, 36)
        self.at("inner temporal lobes")
        self.play(FadeIn(inner_name), run_time=0.63)
        ins = [token(-0.66 - 0.84 * i, 1.06, TEAL, size=0.53) for i in range(3)]
        self.at("needed to form new")
        self.play(LaggedStart(*[FadeIn(item) for item in ins], lag_ratio=0.3), run_time=0.65)
        first = ins[0]
        self.play(first.animate.move_to(point(2.52, 1.06)),
                  explicit.animate.set_fill(BLUE, 0.39), run_time=2.25, rate_func=linear)
        self.at("forming lasting new")
        temporary = episodic_icon(4.68, 1.08)
        self.play(Transform(first, temporary), run_time=1.55)
        self.at("became very difficult")
        self.play(LaggedStart(ins[1].animate.move_to(point(2.66, 1.06)).set_color(RED),
                              ins[2].animate.move_to(point(2.19, 1.06)).set_color(RED),
                              lag_ratio=0.42), run_time=1.43)
        self.play(FadeOut(VGroup(*ins)), explicit.animate.set_fill(RED, 0.24), run_time=1.20)
        self.at("anterograde amnesia")
        amnesia = label("Anterograde amnesia", -2.76, -0.12, RED, 36)
        self.play(swap(inner_name, amnesia), FadeOut(feeding),
                  explicit.animate.set_fill(BLUE, 0.24), run_time=1.0)
        self.at("his tracing improved")
        self.play(FadeOut(initial, run_time=0.72), Create(trace),
                  implicit.animate.set_fill(GREEN, 0.38), run_time=2.2)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        picture = prediction_backdrop()
        split_label = picture[-2]
        brain, explicit, implicit = picture[:3]
        brain.set_fill(BLUE, 0.15)
        self.add(*picture[:-2], picture[-1])
        self.at("struggling with conscious recall")
        explicit.set_fill(BLUE, 0.24)
        self.play(explicit.animate.set_fill(RED, 0.24), run_time=1.32)
        self.at("improving at mirror drawing")
        trace = picture[-3]
        pen = Dot(trace.get_start(), radius=0.16, color=GREEN)
        self.play(MoveAlongPath(pen, trace), implicit.animate.set_fill(GREEN, 0.52),
                  run_time=1.44, rate_func=linear)
        self.play(FadeOut(pen), run_time=0.21)
        self.at("single dissociation")
        self.play(FadeIn(split_label), brain.animate.set_fill(BLUE, 0.29), run_time=1.18)
        question, choices, markers = prediction_card()
        self.at("does that one way split")
        self.play(FadeIn(question), brain.animate.set_fill(BLUE, 0.23), run_time=1.23)
        for shape in choices:
            shape[0].set_fill(TEXT, 0.23)
        self.at("two memory systems exist")
        self.play(FadeIn(choices[0]), FadeIn(markers[0]), run_time=1.30)
        self.at("another explanation fit")
        self.play(FadeIn(choices[1]), FadeIn(markers[1]), run_time=1.33)
        self.at("hold your answer")
        self.play(brain.animate.set_fill(BLUE, 0.11), explicit.animate.set_fill(BLUE, 0.24),
                  implicit.animate.set_fill(GREEN, 0.38),
                  *[shape[0].animate.set_fill(TEXT, 0.12) for shape in choices],
                  run_time=self.narration_s + 0.31 - self.elapsed(), rate_func=linear)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(prediction_backdrop(), *prediction_card())
        self.wait(float(os.environ["KX_DURATION"]))


def second_routes(x):
    upper, lower = chamber(x, UPPER_Y, BLUE), chamber(x, LOWER_Y, GREEN)
    explicit, implicit = route_labels(x)
    arrive = arrow(point(x - 1.62, 1.1), point(x + 0.53, 1.1), BLUE)
    remembered = episodic_icon(x + 1.25, 1.10)
    skill_left = Line(point(x - 1.75, -1.53), point(x - 0.64, -1.53), color=GREEN, stroke_width=4)
    skill_right = Line(point(x - 0.12, -1.53), point(x + 0.15, -1.53), color=GREEN, stroke_width=4)
    cutoff = VGroup(skill_left, break_mark(x - 0.34, -1.53), skill_right)
    star, _, _ = skill_star(x)
    return upper, lower, explicit, implicit, arrive, remembered, cutoff, star


def balance():
    pivot = point(-2.86, -0.78)
    stand = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=0.32).scale_to_fit_height(0.91)
    stand.move_to(point(-2.86, -1.32))
    beam = Line(pivot + LEFT * 1.88, pivot + RIGHT * 1.88, color=GOLD, stroke_width=6)
    plates = VGroup(panel(-4.48, -0.56, 0.96, 0.30, BLUE, 0.41),
                    panel(-1.24, -0.56, 0.96, 0.30, GREEN, 0.41))
    return stand, VGroup(beam, plates), pivot


class S09Reveal(SpokenScene):
    def construct(self):
        previous = prediction_backdrop()
        brain, single = previous[0], previous[-2]
        question, choices, markers = prediction_card()
        self.add(*previous, question, choices, markers)
        self.at("not by itself", lead=0)
        choices[1][0].set_stroke(GOLD, 4).set_fill(GOLD, 0.62)
        choices[1][1].set_color(TEXT)
        markers[1].set_stroke(GOLD, 3).set_fill(GOLD, 0.9)
        brain.set_fill(BLUE, 0.26)
        self.play(choices[1][0].animate.set_fill(GOLD, 0.39), run_time=0.63)
        self.at("a skeptic could argue")
        self.play(FadeOut(question), FadeOut(choices), FadeOut(markers), FadeOut(brain),
                  FadeOut(single), run_time=0.56)
        stand, bar, pivot = balance()
        harder = label("Recall harder?", -2.86, 1.03, GOLD, 40)
        self.play(FadeIn(stand), Create(bar), run_time=0.87)
        self.at("conscious recall")
        self.play(FadeIn(harder), run_time=0.63)
        self.at("the harder task")
        self.play(Rotate(bar, about_point=pivot, angle=0.26), run_time=1.63)
        other_x = -3.61
        up, low, up_name, low_name, path, event, cutoff, star = second_routes(other_x)
        self.at("ruling that out")
        self.play(FadeOut(harder), FadeOut(bar), FadeOut(stand), run_time=0.42)
        self.play(FadeIn(up, shift=RIGHT * 0.48), FadeIn(low, shift=RIGHT * 0.48), run_time=1.04)
        double = label("Double dissociation", 0, 3.02, GOLD, 47)
        self.at("double dissociation")
        self.play(FadeIn(double), FadeIn(up_name), FadeIn(low_name), run_time=0.88)
        self.at("failing skill learning")
        self.play(FadeIn(star), Create(cutoff), low.animate.set_fill(RED, 0.26), run_time=1.23)
        self.at("remembering training")
        self.play(GrowArrow(path), run_time=0.72)
        self.play(FadeIn(event, shift=RIGHT * 0.20), up.animate.set_fill(BLUE, 0.39), run_time=0.79)
        self.at("together patient cases")
        evidence = label("Converging evidence", 0, 3.02, GOLD, 47)
        self.play(swap(double, evidence), run_time=0.8)
        # Accentuate the reciprocal outcomes, one row at a time.
        self.at("brain imaging")
        self.play(up.animate.set_fill(BLUE, 0.49),
                  previous[1].animate.set_fill(RED, 0.25), run_time=0.81)
        self.at("animal studies")
        self.play(previous[2].animate.set_fill(GREEN, 0.49), run_time=0.80)
        self.finish()


ANATOMY_ROWS = (
    ("Front hippocampus", 1.44, 0.0),
    ("Amygdala", 0.32, 0.18),
    ("Entorhinal cortex", -0.80, 0.09),
    ("Back hippocampus\n(~2 cm³)", -1.92, 1.0),
)


def anatomy_regions():
    """Bilateral schematic. Segment widths are illustrative except for the stated volume."""
    columns = (-0.28, 3.84)
    backing = VGroup(*(panel(x, -0.33, 3.73, 5.51, BLUE, 0.21) for x in columns))
    rows = [tuple(panel(x, y, 2.77, 0.54, BLUE, 0.37) for x in columns) for _, y, _ in ANATOMY_ROWS]
    return columns, backing, rows


def removed_tissue(x, y, spared):
    removed_width = 2.77 * (1 - spared)
    removed = panel(x - 2.77 * spared / 2, y, removed_width, 0.54, RED, 0.39)
    if not spared:
        return VGroup(removed)
    remnant_width = 2.77 * spared
    remnant = panel(x + removed_width / 2, y, remnant_width, 0.54, BLUE, 0.48)
    return VGroup(removed, remnant)


def gold_circuit():
    center = point(0, -0.13)
    origins = [point(-4.48, 0.8), point(-3.72, -1.81), point(-0.84, 1.83),
               point(2.23, 1.19), point(3.98, -0.91), point(0.45, -1.88)]
    junctions = [point(-2.63, 0.89), point(-2.51, -0.95), point(-0.91, 0.81),
                 point(1.51, 0.69), point(2.19, -0.77), point(0.36, -1.23)]
    nodes = VGroup(*[Dot(p, radius=0.15, color=GOLD) for p in origins])
    paths = VGroup(*[VMobject(stroke_color=GOLD, stroke_width=4)
                     .set_points_as_corners([a, joint, center + (joint - center) * 0.42])
                     for a, joint in zip(origins, junctions)])
    links = VGroup(*[Line(joint, joint2, color=GOLD, stroke_width=3)
                     for joint, joint2 in ((junctions[0], junctions[2]), (junctions[1], junctions[5]),
                                          (junctions[3], junctions[4]))])
    return nodes, paths, links


def moon_clock():
    moon = VGroup(Arc(radius=0.30, start_angle=0.68, angle=4.74, color=GOLD, stroke_width=4),
                  ArcBetweenPoints(point(0.191, -0.231), point(0.233, 0.189),
                                   angle=-1.85, color=GOLD, stroke_width=3))
    moon.move_to(point(4.42, 1.65))
    clock = Circle(radius=0.33, color=GOLD, stroke_width=3).move_to(point(5.36, 1.65))
    center = clock.get_center()
    hands = VGroup(Line(center, center + UP * 0.20, color=GOLD, stroke_width=3),
                   Line(center, center + RIGHT * 0.16, color=GOLD, stroke_width=3))
    return VGroup(moon, clock), hands


class S10AnatomyAndConsolidation(SpokenScene):
    def construct(self):
        brain = brain_outline(point(-2.55, 0.04), 6.59, 4.95)
        columns, backing, rows = anatomy_regions()
        self.add(brain, scope_tag(size=28))
        self.at("later map of his brain")
        self.play(Transform(brain, brain_outline(point(0.0, 0.14), 11.72, 6.48)), run_time=1.55)
        self.at("how far the surgery")
        self.play(FadeOut(brain), FadeIn(backing), run_time=0.76)
        side_names = VGroup(label("Left side", columns[0], 2.04, BLUE, 36),
                            label("Right side", columns[1], 2.04, BLUE, 36))
        self.play(FadeIn(side_names),
                  LaggedStart(*[FadeIn(VGroup(*pair)) for pair in rows], lag_ratio=0.14), run_time=1.5)
        cues = ("removed front hippocampus", "most of the amygdala",
                "all entorhinal cortex", "left some back hippocampus")
        row_labels, final_tissue = VGroup(), VGroup()
        for (name, y, spared), phrase, pair in zip(ANATOMY_ROWS, cues, rows):
            self.at(phrase)
            row_name = label(name, -4.23, y, RED if spared < 1 else BLUE, 29)
            row_labels.add(row_name)
            if spared < 1:
                after = [removed_tissue(x, y, spared) for x in columns]
                self.play(FadeIn(row_name), *[ReplacementTransform(a, b) for a, b in zip(pair, after)],
                          run_time=0.88)
                final_tissue.add(*after)
            else:
                self.play(FadeIn(row_name), *[piece.animate.set_fill(BLUE, 0.57) for piece in pair],
                          run_time=0.89)
                final_tissue.add(*pair)
        self.at("new memories stabilize")
        self.play(FadeOut(VGroup(backing, side_names, row_labels, final_tissue)), run_time=0.54)
        world = VGroup(*flows())
        nodes, paths, links = gold_circuit()
        event = episodic_icon(0, -0.13, BLUE)
        time_symbol, hands = moon_clock()
        self.play(FadeIn(world), FadeIn(event), FadeIn(time_symbol), FadeIn(hands), run_time=0.91)
        self.at("over time")
        self.play(Rotate(hands, angle=-PI, about_point=time_symbol[1].get_center()),
                  LaggedStart(*[FadeIn(node) for node in nodes], lag_ratio=0.42), run_time=1.18)
        self.at("wider circuits reorganize")
        self.play(LaggedStart(*[Create(p) for p in paths], lag_ratio=0.19), run_time=2.02)
        self.at("this process is called")
        heading = label("Consolidation", 0, 3.05, GOLD, 49)
        self.play(LaggedStart(*[Create(link) for link in links], lag_ratio=0.23),
                  FadeIn(heading), run_time=1.70)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        sensory, work, branches = flows()
        sensory_name, work_name = stage_labels()
        explicit_name, implicit_name = route_labels()
        event, fact = explicit_cards()
        board, center, radius = skill_star()
        scope = scope_tag(size=28)
        raw = raw_tokens()
        active = work_tokens()
        self.add(sensory, work, branches, sensory_name, work_name, explicit_name, implicit_name, scope)
        self.at("memory is never one recording")
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.34) for t in raw], lag_ratio=0.18),
                  sensory.animate.set_fill(AMBER, 0.42), run_time=2.50)
        self.at("filter sensory traces")
        lost = VGroup(raw[0], raw[2], raw[3])
        self.play(lost.animate.set_color(RED), run_time=0.41)
        self.play(FadeOut(lost), Transform(raw[1], active[0]), Transform(raw[4], active[1]),
                  sensory.animate.set_fill(AMBER, 0.24), work.animate.set_fill(TEAL, 0.40),
                  run_time=1.47)
        self.at("hold a few active chunks")
        self.play(FadeIn(active[2]), FadeIn(active[3]), run_time=0.60)
        self.at("store skills apart")
        self.play(FadeIn(board), FadeIn(event),
                  branches[0].animate.set_fill(BLUE, 0.38), run_time=0.73)
        trace = star_trace(center, radius)
        self.play(Create(trace), FadeIn(fact), branches[1].animate.set_fill(GREEN, 0.39), run_time=1.21)
        self.at("next comes a daily puzzle")
        artwork = VGroup(sensory, work, branches, raw[1], raw[4], active[2], active[3],
                         board, trace, event, fact)
        names = VGroup(sensory_name, work_name, explicit_name, implicit_name)
        self.play(FadeOut(names), run_time=0.45)
        # A tight view of the same contact between the bench and explicit chamber.
        focus = VGroup(panel(-2.72, 0, 4.74, 4.82, TEAL, 0.27),
                       panel(2.72, 0, 4.74, 4.82, BLUE, 0.24))
        self.play(ReplacementTransform(artwork, focus), run_time=1.12)
        link = arrow(point(-2.43, 0.66), point(2.28, 0.66), GOLD).set_stroke(width=8)
        fading = DashedLine(point(-2.43, -0.95), point(2.28, -0.95), color=RED,
                            stroke_width=8, dash_length=0.23)
        fragile = episodic_icon(3.57, -0.95, RED)
        self.at("study habits stick")
        self.play(GrowArrow(link), FadeIn(episodic_icon(3.57, 0.66)), run_time=0.76)
        self.at("while others vanish")
        question = label("?", 0, 2.99, GOLD, 53)
        self.play(Create(fading), FadeIn(fragile), FadeIn(question), run_time=0.48)
        self.play(fading.animate.set_stroke(opacity=0.36), FadeOut(fragile), run_time=0.72)
        self.finish()


class S12End(EndCard):
    LINE = "Memory systems handle facts, events, and skills in different ways."
