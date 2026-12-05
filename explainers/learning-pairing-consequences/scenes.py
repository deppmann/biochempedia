"""Before the Reaction: Learning by Pairing.

Colour map: BLUE (crinkle and nerve signals), ORANGE (food/reflex trigger),
TEAL (saliva reaction), GREEN (learned link), RED (failed warning),
TEXT (timeline and anatomy), and a slate fill for the schematic surfaces.
"""
from bp_parts import *
from bp_style import EndCard

ORANGE = "#FFAC6D"
SLATE = "#293B4B"
BRAIN_FILL = "#425B6A"
ACTIVE_BRAIN = "#408BA3"
DIM_RAIL = "#8195A6"
PALE_TEAL = "#A5F0E8"

TRACK_Y = 1.85
PREDICT_Y = (1.02, -1.72)
PREDICT_TEXT = "Same strong link?"
PREDICT_CARD = dict(y=3.22, size=42, color=TEXT)


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=32, color=TEXT):
    return T(text, size, color).move_to(p(x, y))


def schematic():
    return scope_tag(size=28, color=TEXT).shift(DOWN * 0.11)


def line(start, end, color=TEXT, width=3):
    return Line(start, end, stroke_color=color, stroke_width=width)


def outline(start, segments, color=TEXT, width=4, fill=None):
    """Build the schematic contours and nerve routes from cubic segments."""
    shape = VMobject(stroke_color=color, stroke_width=width)
    shape.start_new_path(p(*start))
    for control_a, control_b, end in segments:
        shape.add_cubic_bezier_curve_to(p(*control_a), p(*control_b), p(*end))
    if fill:
        shape.close_path()
        shape.set_fill(fill, opacity=1)
    return shape


def track(y=TRACK_Y, left=-6.1, right=6.1, split=False):
    """A broad timeline with a shared white rail and fixed time landmarks."""
    box = RoundedRectangle(width=right - left, height=1.36, corner_radius=0.26,
                           fill_color=SLATE, fill_opacity=1, stroke_color=DIM_RAIL,
                           stroke_width=2).move_to(p((left + right) / 2, y))
    rail = line(p(left + 0.32, y), p(right - 0.36, y), width=4.5)
    tip = Polygon(p(right - 0.48, y + 0.115), p(right - 0.22, y),
                  p(right - 0.48, y - 0.115), fill_color=TEXT, fill_opacity=1,
                  stroke_width=0)
    fractions = (0.2, 0.35, 0.65, 0.8) if split else (0.18, 0.35, 0.5, 0.65, 0.82)
    ticks = VGroup(*[
        line(p(left + (right-left)*f, y - 0.09), p(left + (right-left)*f, y + 0.09),
             DIM_RAIL, 2) for f in fractions
    ])
    divider = VGroup()
    if split:
        divider.add(line(p(0, y - 0.51), p(0, y + 0.51), TEXT, 2.5))
    return VGroup(box, rail, tip, ticks, divider)


def timeline_labels(before="before", after="after"):
    return VGroup(label(before, -3.1, 2.9), label(after, 3.1, 2.9))


def marker(x, y, color=TEXT):
    playhead = RoundedRectangle(width=0.58, height=1.02, corner_radius=0.13,
                                fill_color=color, fill_opacity=0.92, stroke_width=0)
    center = Dot(radius=0.077, color=BG)
    return VGroup(playhead, center).move_to(p(x, y)).set_z_index(1)


def follow_marker(token, x, y):
    return token.animate.move_to(p(x, y))


def rings():
    return VGroup(*[
        Arc(radius=r, start_angle=-0.75, angle=1.5, stroke_color=BLUE, stroke_width=4)
        for r in (0.15, 0.29, 0.43)
    ])


def snack():
    biscuit = RoundedRectangle(width=0.55, height=0.33, corner_radius=0.15,
                               fill_color=ORANGE, fill_opacity=1, stroke_width=0).rotate(0.22)
    scores = VGroup(*[
        line(p(x - 0.035, -0.05), p(x + 0.035, 0.05), BG, 2)
        for x in (-0.13, 0, 0.13)
    ])
    return VGroup(biscuit, scores)


def event(kind, x, y):
    """One event token, legible even while it crosses the white rail."""
    color, drawing = (BLUE, rings()) if kind == "cue" else (ORANGE, snack())
    plate = RoundedRectangle(width=0.87, height=0.79, corner_radius=0.2,
                             stroke_color=color, stroke_width=3, fill_color=BG, fill_opacity=1)
    return VGroup(plate, drawing.move_to(plate)).move_to(p(x, y)).set_z_index(2)


def basketball(x, y):
    hoop = VGroup(
        line(p(0.38, -0.27), p(0.38, 0.42), width=3),
        line(p(-0.47, 0.0), p(0.37, 0.0), width=4),
        Polygon(p(-0.41, -0.04), p(0.25, -0.04), p(0.07, -0.41), p(-0.23, -0.41),
                stroke_color=TEXT, stroke_width=2),
        line(p(-0.22, -0.06), p(-0.07, -0.4), width=2),
        line(p(0.08, -0.06), p(-0.08, -0.4), width=2),
    ).shift(p(x, y))
    flight = outline((x - 1.07, y + 0.3), [
        ((x - 0.65, y + 0.94), (x + 0.05, y + 0.72), (x - 0.09, y - 0.40)),
    ])
    flight.set_stroke(TEXT, width=14, opacity=0.72)
    ball = Dot(flight.get_start(), radius=0.22, color=TEXT).set_stroke(BG, width=2).set_z_index(2)
    return hoop, ball, flight


def brain(center=p(-0.7, -0.76), scale=1):
    cloud = outline((-1.36, -0.12), [
        ((-1.55, 0.25), (-1.22, 0.66), (-0.89, 0.65)),
        ((-0.77, 0.98), (-0.14, 1.03), (0.15, 0.77)),
        ((0.60, 0.92), (0.99, 0.64), (1.04, 0.41)),
        ((1.52, 0.27), (1.51, -0.2), (1.15, -0.39)),
        ((0.98, -0.59), (0.59, -0.59), (0.47, -0.5)),
        ((0.29, -0.82), (-0.13, -0.81), (-0.42, -0.53)),
        ((-0.75, -0.68), (-1.23, -0.49), (-1.36, -0.12)),
    ], width=3.5, fill=BRAIN_FILL)
    folds = VGroup(
        outline((-0.92, 0.42), [((-1.01, 0.02), (-0.70, -0.07), (-0.54, 0.12)),
                                ((-0.36, 0.24), (-0.42, 0.49), (-0.19, 0.54))], DIM_RAIL, 2.4),
        outline((0.13, 0.55), [((0.35, 0.39), (0.35, 0.20), (0.19, 0.08)),
                              ((0.01, -0.04), (0.03, -0.29), (0.24, -0.42))], DIM_RAIL, 2.4),
        outline((0.53, 0.34), [((0.78, 0.41), (0.99, 0.16), (0.83, -0.10)),
                              ((0.74, -0.27), (0.56, -0.19), (0.5, -0.26))], DIM_RAIL, 2.4),
    )
    return VGroup(cloud, folds).scale(scale, about_point=ORIGIN).shift(center)


def dog_head():
    head = outline((-4.88, -0.96), [
        ((-4.99, -0.54), (-4.08, -0.54), (-3.62, -0.49)),
        ((-3.49, -0.32), (-3.35, -0.06), (-3.04, 0.12)),
        ((-3.55, 0.93), (-2.91, 1.26), (-2.16, 0.64)),
        ((-1.50, 1.02), (-0.18, 1.05), (0.79, 0.52)),
        ((1.71, 0.02), (1.78, -1.09), (1.55, -1.79)),
        ((1.61, -2.22), (2.06, -2.73), (2.07, -3.16)),
        ((1.08, -3.31), (-0.65, -3.35), (-1.70, -3.12)),
        ((-1.97, -2.81), (-1.98, -2.40), (-2.31, -2.19)),
        ((-3.33, -2.23), (-4.74, -1.99), (-4.79, -1.52)),
        ((-4.88, -1.37), (-4.87, -1.19), (-4.88, -0.96)),
    ], width=5, fill=SLATE)
    features = VGroup(
        outline((-3.04, 0.12), [((-2.86, -0.15), (-2.42, -0.22), (-2.16, 0.64))],
                DIM_RAIL, 3),
        outline((-4.79, -1.37), [((-4.35, -1.50), (-3.96, -1.48), (-3.62, -1.35))],
                TEXT, 3),
        Dot(p(-3.19, -0.56), radius=0.11, color=TEXT),
        outline((-4.88, -0.94), [
            ((-4.62, -0.85), (-4.45, -0.99), (-4.59, -1.15)),
            ((-4.66, -1.25), (-4.82, -1.23), (-4.88, -1.12)),
        ], fill=TEXT),
    )
    return VGroup(head, features)


def link(center, scale=1, opacity=1):
    """A bridge within the brain marks the stored cue–trigger association."""
    arch = outline((-0.47, -0.02), [
        ((-0.23, 0.52), (0.23, 0.52), (0.47, -0.02)),
    ], GREEN, 18)
    ends = VGroup(Dot(p(-0.47, -0.02), radius=0.084, color=GREEN),
                  Dot(p(0.47, -0.02), radius=0.084, color=GREEN))
    arch.set_stroke(opacity=opacity)
    ends.set_opacity(opacity)
    return VGroup(arch, ends).scale(scale, about_point=ORIGIN).shift(center)


def drop(color=TEAL):
    return outline((0, 0.27), [
        ((0.04, 0.15), (0.18, 0.02), (0.18, -0.08)),
        ((0.18, -0.30), (-0.18, -0.30), (-0.18, -0.08)),
        ((-0.18, 0.02), (-0.04, 0.15), (0, 0.27)),
    ], width=0, fill=color)


def meter(center, height=3.14, width=1.20, level=0.0):
    """An unnumbered schematic gauge with a single tracker for fill and drops."""
    tracker = ValueTracker(level)
    case = RoundedRectangle(width=width, height=height, corner_radius=min(width * 0.23, 0.22),
                            fill_color=SLATE, fill_opacity=1, stroke_color=TEAL,
                            stroke_width=3.5).move_to(center)
    bottom = case.get_bottom() + UP * 0.135
    inner_h = height - 0.27

    def liquid():
        value = tracker.get_value()
        filled = max(0.001, inner_h * value)
        water = Rectangle(width=width - 0.26, height=filled, stroke_width=0,
                          fill_color=TEAL, fill_opacity=0.91).move_to(bottom + UP * filled / 2)
        drops = VGroup()
        if height > 2:
            for threshold in (0.22, 0.43, 0.64, 0.85):
                opacity = float(np.clip((value - threshold) * 10, 0, 1))
                glyph = drop(PALE_TEAL).scale(0.62).move_to(bottom + UP * inner_h * (threshold - 0.08))
                drops.add(glyph.set_opacity(opacity))
        return VGroup(water, drops)

    return VGroup(case, always_redraw(liquid)), tracker


def dog_world(level=0, stored=False, zoom=1):
    pivot = p(0, -1.76)

    rise = UP * 3.10 * (zoom - 1)

    def zoomed(point):
        return pivot + zoom * (point - pivot) + rise

    anatomy = VGroup(dog_head(), brain()).scale(zoom, about_point=pivot).shift(rise)
    ear = zoomed(p(-2.73, 0.31))
    mouth = zoomed(p(-4.02, -1.36))
    hub = zoomed(p(-0.75, -0.75))
    pathways = (
        outline((-2.73, 0.31), [((-2.45, 0.18), (-2.11, 0.08), (-1.92, -0.32)),
                              ((-1.74, -0.52), (-1.53, -0.7), (-1.20, -0.75))], BLUE, 2.5),
        outline((-4.02, -1.36), [((-3.38, -1.39), (-2.84, -1.55), (-2.25, -1.47)),
                                ((-1.82, -1.41), (-1.56, -1.24), (-1.20, -1.02))], BLUE, 2.5),
    )
    for path in pathways:
        path.scale(zoom, about_point=pivot).shift(rise)
    receptors = VGroup(Dot(ear, radius=0.115, color=BLUE).set_stroke(BG, width=2),
                       Dot(mouth, radius=0.115, color=ORANGE).set_stroke(BG, width=2))
    gauge, reaction = meter(zoomed(p(4.43, -1.39)), height=3.14 * zoom, width=1.2 * zoom,
                            level=level)
    gauge_text = place_label(T("saliva reaction", 30, TEAL), gauge, dirs=(UP,), buff=0.22)
    memory = link(hub, 1.13 * zoom)
    picture = VGroup(anatomy, gauge, gauge_text)
    if stored:
        picture.add(memory)
    return picture, reaction, anatomy, gauge, gauge_text, receptors, pathways, memory


def nerve_signal(path):
    return Dot(path.get_start(), radius=0.105, color=BLUE).set_stroke(TEXT, width=1.5)


def signal_run(dot, path, seconds):
    route = path.copy().set_stroke(BLUE, width=21, opacity=0.81)
    travel = AnimationGroup(Create(route, rate_func=linear),
                            MoveAlongPath(dot, path, rate_func=linear),
                            run_time=seconds - 0.27)
    return Succession(FadeIn(dot, run_time=0.08), travel,
                      AnimationGroup(FadeOut(route), FadeOut(dot), run_time=0.19))


def before_after(y=TRACK_Y):
    return track(y, split=True), timeline_labels()


def active_half(start, end, y=TRACK_Y, color=TEXT):
    """Highlight the portion of the timeline currently under discussion."""
    band = RoundedRectangle(width=end - start, height=0.94, corner_radius=0.13,
                            fill_color=color, fill_opacity=0.37,
                            stroke_color=color, stroke_width=3)
    return band.move_to(p((start + end) / 2, y))


def compare_tracks(right=6.1, headings=("every time before food", "random times")):
    tracks = VGroup(*(track(y, right=right) for y in PREDICT_Y))
    headings = VGroup(*[
        label(text, -3.69, y + 1.06, size=30)
        for text, y in zip(headings, PREDICT_Y)
    ])
    return tracks, headings


def prediction_tokens():
    top, bottom = PREDICT_Y
    return VGroup(event("cue", 2.74, top), event("food", 3.91, top),
                  event("cue", 4.75, bottom))


def prediction_playheads():
    return VGroup(*(marker(5.65, y) for y in PREDICT_Y))


def prediction_question():
    return question_card(PREDICT_TEXT, **PREDICT_CARD)


def measurement_fields(top=0.23, bottom=-2.91, width=12.2):
    panels = TwoPanel("drops", "wait for first drop", colors=(TEAL, TEAL), top=top,
                      bottom=bottom, gap=0.46, width=width, size=32)
    fields = []
    for side in ("left", "right"):
        frame = getattr(panels, side + "_frame").set_fill(SLATE, opacity=1)
        head = getattr(panels, side + "_head")
        center, free_width, _ = panels.area(side)
        blank = line(center + LEFT * (free_width * 0.34) + DOWN * 0.38,
                     center + RIGHT * (free_width * 0.34) + DOWN * 0.38, DIM_RAIL, 3)
        fields.append(VGroup(frame, head, blank))
    return VGroup(*fields)


def food_slot(x, y):
    slot = DashedVMobject(RoundedRectangle(width=0.96, height=0.82, corner_radius=0.19,
                                           stroke_color=ORANGE, stroke_width=6),
                          num_dashes=13).move_to(p(x, y))
    return VGroup(slot)


class S00Hook(SpokenScene):
    def construct(self):
        rail, routes = before_after()
        dog, response, _, _, _, _, paths, _ = dog_world()
        prompt = question_card("Why does the\ndog drool?", y=-2.89, size=34, color=TEXT)
        prompt.shift(LEFT * 3.98)
        cursor = marker(-5.55, TRACK_Y)
        self.add(rail, routes, dog, schematic(), cursor, prompt)
        self.at("Why does a dog")
        self.play(follow_marker(cursor, -4.45, TRACK_Y), run_time=1.45, rate_func=linear)
        self.at("treat bag crinkles")
        crinkle = event("cue", -3.76, TRACK_Y)
        self.play(FadeIn(crinkle), follow_marker(cursor, -3.76, TRACK_Y), run_time=0.38)
        self.play(signal_run(nerve_signal(paths[0]), paths[0], 0.9),
                  response.animate.set_value(0.76), run_time=1.35)
        self.at("food hasn't appeared")
        self.play(follow_marker(cursor, -0.75, TRACK_Y), run_time=1.38, rate_func=linear)
        self.at("on a basketball court")
        hoop, ball, flight = basketball(3.62, TRACK_Y)
        self.play(FadeOut(prompt), FadeOut(crinkle), FadeIn(hoop), FadeIn(ball),
                  follow_marker(cursor, 1.65, TRACK_Y), run_time=0.84)
        self.at("swished shot")
        self.play(Create(flight, rate_func=linear), MoveAlongPath(ball, flight, rate_func=linear), run_time=1.28)
        self.at("player's next choice")
        self.play(FadeOut(hoop), FadeOut(ball), FadeOut(flight), follow_marker(cursor, 4.0, TRACK_Y), run_time=0.92)
        self.at("watch when the key")
        self.play(follow_marker(cursor, 5.58, TRACK_Y), run_time=2.04, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Before the Reaction: Learning by Pairing"
    LESSON = "Learning by Pairing and Consequences"

    def construct(self):
        rail, _ = before_after()
        dog, _, _, _, _, _, _, _ = dog_world(level=0.76)
        title = fit_text(self.TITLE, max_w=12.1, size=45, min_size=32,
                         font=TITLE_FONT, max_lines=1).move_to(p(0, 3.19))
        cursor = marker(5.58, TRACK_Y)
        self.add(rail, dog, schematic(), cursor, title)
        self.play(follow_marker(cursor, 5.75, TRACK_Y), run_time=2.0, rate_func=linear)


class S02TwoRoutes(SpokenScene):
    def construct(self):
        rail, _ = before_after()
        dog, response, _, _, _, _, paths, _ = dog_world(level=0.76)
        before, after = timeline_labels("before: automatic reaction", "after: voluntary choice")
        left = active_half(-5.72, -0.25)
        right = active_half(0.25, 5.63)
        self.add(rail, dog, schematic())
        self.at("two major routes")
        self.play(GrowFromEdge(left, LEFT), GrowFromEdge(right, LEFT), run_time=1.52)
        self.at("key event happens")
        self.play(FadeIn(before), left.animate.set_fill(TEXT, opacity=0.58), run_time=0.9)
        self.at("after a voluntary choice")
        self.play(FadeIn(after), left.animate.set_fill(TEXT, opacity=0.28),
                  right.animate.set_fill(TEXT, opacity=0.58), run_time=0.95)
        self.at("swished shot")
        hoop, ball, flight = basketball(3.76, TRACK_Y)
        self.play(FadeIn(hoop), FadeIn(ball), run_time=0.44)
        self.play(Create(flight, rate_func=linear), MoveAlongPath(ball, flight, rate_func=linear), run_time=1.14)
        self.at("waits for later")
        self.play(FadeOut(hoop), FadeOut(ball), FadeOut(flight), FadeOut(right),
                  after.animate.set_color(DIM_RAIL), run_time=0.84)
        self.at("follow the before side")
        self.play(left.animate.set_fill(BLUE, opacity=0.54).set_stroke(BLUE, width=4),
                  response.animate.set_value(0),
                  run_time=1.22)
        self.at("a sound links")
        self.play(signal_run(nerve_signal(paths[0]), paths[0], 1.68), run_time=1.68)
        self.finish()


class S03SensoryAndReflex(SpokenScene):
    def construct(self):
        rail, _ = before_after()
        picture, _, _, _, _, _, _, _ = dog_world()
        closer, response, anatomy, gauge, _, receptors, paths, _ = dog_world(zoom=1.14)
        ear, mouth = receptors
        hub = anatomy[1][0]
        receptor_text = label("sensory receptors", -4.61, 2.40, size=32)
        food = snack().scale(1.83).move_to(p(-6.12, -1.17))
        self.add(rail, picture, schematic())
        self.at("sensors called")
        self.play(ReplacementTransform(picture, closer), FadeOut(rail, shift=UP * 0.4), run_time=0.72)
        self.play(GrowFromCenter(ear), GrowFromCenter(mouth), run_time=0.43)
        self.play(FadeIn(receptor_text), run_time=0.55)
        self.at("detect sounds and tastes")
        sound = rings().scale(1.80).set_stroke(width=12).move_to(ear.get_center() + p(-1.34, 0.53))
        self.play(FadeIn(sound.shift(p(0.82, -0.25)), shift=p(0.82, -0.25)), run_time=0.74)
        self.play(Indicate(mouth, color=ORANGE, scale_factor=1.5), FadeOut(sound), run_time=0.64)
        self.at("send nerve signals")
        self.play(LaggedStart(*[signal_run(nerve_signal(path), path, 1.1) for path in paths],
                              lag_ratio=0.34), run_time=1.36)
        self.at("to the brain")
        self.play(hub.animate.set_fill(ACTIVE_BRAIN, opacity=1), run_time=0.62)
        self.at("food in a dog's mouth")
        self.play(FadeOut(receptor_text), FadeIn(food, shift=RIGHT * 0.18),
                  hub.animate.set_fill(BRAIN_FILL, opacity=1), run_time=0.4)
        self.play(food.animate.move_to(mouth.get_center() + p(-0.23, -0.14)), run_time=0.64)
        self.at("triggers saliva automatically")
        self.play(signal_run(nerve_signal(paths[1]), paths[1], 1.04), run_time=1.04)
        self.play(response.animate.set_value(0.91), run_time=2.02)
        self.at("that built in response")
        reflex = label("unlearned reflex", 4.46, 1.83, size=33, color=TEAL)
        self.play(FadeIn(reflex), Indicate(gauge[0], color=PALE_TEAL, scale_factor=1.0),
                  run_time=1.09)
        self.at("food is the reflex trigger")
        trigger = label("reflex trigger", -4.67, -2.77, size=33, color=ORANGE)
        self.play(FadeIn(trigger), signal_run(nerve_signal(paths[1]), paths[1], 1.32), run_time=1.32)
        self.at("a neutral cue")
        self.play(FadeOut(food), FadeOut(reflex), FadeOut(trigger), response.animate.set_value(0),
                  run_time=1.18)
        self.at("the crinkle at first")
        sound = rings().scale(1.60).set_stroke(width=12).move_to(ear.get_center() + p(-1.42, 0.90))
        self.play(FadeIn(sound, shift=RIGHT * 0.25), run_time=0.33)
        self.play(sound.animate.shift(p(0.85, -0.62)), run_time=0.55)
        self.play(FadeOut(sound), signal_run(nerve_signal(paths[0]), paths[0], 1.15),
                  FadeIn(label("neutral cue", -4.67, 2.40, 32, BLUE)), run_time=1.15)
        self.finish()


class S04Pairing(SpokenScene):
    def construct(self):
        rail, _ = before_after()
        closer, _, _, _, _, close_receptors, _, _ = dog_world(zoom=1.14)
        picture, response, _, _, _, receptors, paths, memory = dog_world()
        neutral = label("neutral cue", -4.67, 2.40, 32, BLUE)
        self.add(closer, close_receptors, neutral, schematic())
        self.at("now place that")
        self.play(FadeOut(neutral), run_time=0.25)
        self.play(ReplacementTransform(closer, picture), ReplacementTransform(close_receptors, receptors),
                  FadeIn(rail), run_time=0.57)
        cursor = marker(-5.68, TRACK_Y)
        self.add(cursor)
        cue = event("cue", -4.90, TRACK_Y)
        food = event("food", -3.78, TRACK_Y)
        self.at("neutral crinkle")
        self.play(FadeIn(cue), follow_marker(cursor, -4.90, TRACK_Y),
                  signal_run(nerve_signal(paths[0]), paths[0], 0.71), run_time=0.78)
        self.at("food arrives")
        self.play(FadeIn(food), follow_marker(cursor, -3.78, TRACK_Y),
                  signal_run(nerve_signal(paths[1]), paths[1], 0.85), run_time=0.9)
        self.play(response.animate.set_value(0.69), run_time=0.52)

        def repeat_pair(x, memory_strength, duration):
            next_cue = event("cue", x, TRACK_Y)
            next_food = event("food", x + 1.1, TRACK_Y)
            self.play(FadeIn(next_cue), follow_marker(cursor, x, TRACK_Y),
                      signal_run(nerve_signal(paths[0]), paths[0], duration / 2),
                      run_time=duration / 2)
            self.play(FadeIn(next_food), follow_marker(cursor, x + 1.1, TRACK_Y),
                      signal_run(nerve_signal(paths[1]), paths[1], duration / 2),
                      memory[0].animate.set_stroke(opacity=memory_strength),
                      memory[1].animate.set_opacity(memory_strength), run_time=duration / 2)
            return next_cue, next_food

        self.at("meal after meal")
        memory[0].set_stroke(opacity=0.28)
        memory[1].set_opacity(0.28)
        self.play(FadeOut(cue), FadeOut(food), FadeIn(memory), response.animate.set_value(0),
                  run_time=0.48)
        cue, food = repeat_pair(-3.35, 0.65, 1.38)

        self.at("the brain receives")
        self.play(FadeOut(cue), FadeOut(food), run_time=0.36)
        cue, food = repeat_pair(-1.93, 1, 1.73)
        self.at("remember the link")
        stored = label("stored link", 0.43, -2.46, 31, GREEN)
        self.play(FadeIn(stored), FadeOut(cue), FadeOut(food), run_time=0.74)
        self.at("learning by pairing")
        pairing = label("learning by pairing", -2.75, 2.90, 36, GREEN)
        self.play(FadeIn(pairing), run_time=0.85)
        self.at("a reliable cue")
        cue = event("cue", -3.78, TRACK_Y)
        self.play(FadeIn(cue), follow_marker(cursor, -3.78, TRACK_Y), run_time=0.9)
        self.at("reflex trigger teaches")
        food = event("food", -2.66, TRACK_Y)
        self.play(FadeIn(food), follow_marker(cursor, -2.66, TRACK_Y), run_time=0.59)
        self.play(FadeOut(food), FadeOut(stored), FadeOut(pairing), run_time=0.46)
        self.at("react to the cue alone")
        self.play(signal_run(nerve_signal(paths[0]), paths[0], 0.9),
                  Indicate(memory, color=GREEN, scale_factor=1.17), run_time=0.9)
        self.play(response.animate.set_value(0.76), FadeOut(receptors), run_time=0.9)
        self.finish()


class S05OrderMatters(SpokenScene):
    def construct(self):
        rail, _ = before_after()
        dog, response, _, _, _, _, paths, memory = dog_world(level=0.76, stored=True)
        cue = event("cue", -3.78, TRACK_Y)
        cursor = marker(-2.66, TRACK_Y)
        self.add(rail, dog, cue, cursor, schematic())
        self.at("once that link forms")
        self.play(response.animate.set_value(0), run_time=1.36)
        self.at("the crinkle alone")
        self.play(signal_run(nerve_signal(paths[0]), paths[0], 1.12),
                  Indicate(memory, color=GREEN, scale_factor=1.16), run_time=1.12)
        self.play(response.animate.set_value(0.76), run_time=1.32)
        self.at("timing order matters")
        reverse_y = -0.60
        comparison = track(reverse_y)
        before = label("cue before food", -3.96, 2.90, 31)
        self.play(FadeOut(dog), FadeOut(cue), FadeOut(cursor), run_time=0.53)
        self.play(FadeIn(comparison), FadeIn(before), run_time=0.65)
        top_cue, top_food = event("cue", -2.65, TRACK_Y), event("food", -1.49, TRACK_Y)
        self.play(FadeIn(top_cue), run_time=0.42)
        self.play(FadeIn(top_food), run_time=0.5)
        self.at("a cue can warn")
        cursor = marker(-5.60, TRACK_Y)
        check = VGroup(line(p(2.33, 2.90), p(2.45, 2.77), GREEN, 5),
                       line(p(2.45, 2.77), p(2.70, 3.02), GREEN, 5))
        warning = label("can warn brain", 4.22, 2.90, 31, GREEN)
        self.add(cursor)
        warn_interval = active_half(-5.69, -1.03, color=GREEN)
        self.play(follow_marker(cursor, -2.65, TRACK_Y), GrowFromEdge(warn_interval, LEFT),
                  run_time=0.85, rate_func=linear)
        self.play(Create(check), FadeIn(warning), run_time=0.66)
        self.at("just before the trigger")
        self.play(follow_marker(cursor, -1.49, TRACK_Y), run_time=0.7)
        self.at("not after the trigger passes")
        lower_food, lower_cue = event("food", -2.65, reverse_y), event("cue", -1.49, reverse_y)
        miss = label("no warning", -2.65, -1.67, 32, RED)
        later = label("cue after food", 4.17, -1.67, 31)
        late_cursor = marker(-5.66, reverse_y)
        self.add(late_cursor)
        self.play(follow_marker(late_cursor, -2.65, reverse_y), rate_func=linear, run_time=0.63)
        self.play(FadeIn(lower_food), FadeIn(miss), run_time=0.4)
        self.play(FadeIn(lower_cue), FadeIn(later),
                  follow_marker(late_cursor, -1.49, reverse_y), run_time=0.54)
        self.at("yet timing order alone")
        self.play(*[FadeOut(part) for part in (before, warning, check, top_cue, top_food,
                                              lower_food, lower_cue, miss, later, cursor,
                                              late_cursor, comparison, warn_interval)],
                  run_time=0.72)
        neutral_world, *_ = dog_world(stored=True)
        self.play(FadeIn(neutral_world), run_time=0.55)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        single, _ = before_after()
        tracks, headings = compare_tracks()
        top, bottom = PREDICT_Y
        neutral_world, *_ = dog_world(stored=True)
        self.add(single, neutral_world, schematic())
        self.at("compare two dogs")
        self.play(FadeOut(neutral_world), run_time=0.41)
        self.play(ReplacementTransform(single, tracks[0]), FadeIn(tracks[1], shift=DOWN * 0.46),
                  run_time=1.07)
        cursor = marker(-5.62, top)
        self.add(cursor)
        self.at("on top")
        self.play(FadeIn(headings[0]), follow_marker(cursor, -4.72, top),
                  run_time=0.83, rate_func=linear)
        cue, food = event("cue", -4.02, top), event("food", -2.85, top)
        self.at("crinkle sounds just once")
        self.play(FadeIn(cue), follow_marker(cursor, -3.42, top), run_time=1.02, rate_func=linear)
        self.at("right before the food")
        self.play(FadeIn(food), follow_marker(cursor, -2.85, top), run_time=0.63)
        middle = VGroup(event("cue", -0.64, top), event("food", 0.53, top))
        self.play(FadeOut(cue), FadeOut(food), FadeIn(middle[0]), follow_marker(cursor, -0.64, top),
                  run_time=0.6)
        self.play(FadeIn(middle[1]), follow_marker(cursor, 0.53, top), run_time=0.52)

        self.at("below")
        final = prediction_tokens()
        lower_cursor = marker(-5.62, bottom)
        self.add(lower_cursor)
        self.play(FadeIn(headings[1]), FadeOut(middle), FadeIn(final[0]),
                  follow_marker(cursor, 2.74, top), run_time=0.65)
        early_cue = event("cue", -4.12, bottom)
        self.play(FadeIn(early_cue), follow_marker(lower_cursor, -4.12, bottom), run_time=0.6)
        self.play(FadeIn(final[1]), follow_marker(cursor, 3.91, top), run_time=0.64)
        self.at("whether food is coming")
        independent_food = event("food", -0.65, bottom)
        self.play(FadeOut(early_cue), FadeIn(independent_food),
                  follow_marker(lower_cursor, -0.65, bottom), run_time=0.68)
        overlap = VGroup(event("cue", 0.93, bottom), event("food", 2.03, bottom))
        self.play(FadeOut(independent_food), FadeIn(overlap),
                  follow_marker(lower_cursor, 2.03, bottom), run_time=0.78)
        self.play(FadeOut(overlap), FadeIn(final[2]), follow_marker(lower_cursor, 4.75, bottom),
                  run_time=0.71)
        self.at("will the random crinkle")
        self.play(FadeIn(prediction_question()), run_time=1.05)
        self.at("drooling link")
        self.play(follow_marker(cursor, 5.65, top), follow_marker(lower_cursor, 5.65, bottom),
                  run_time=1.75, rate_func=linear)
        self.finish()


class S07PredictPause(PredictPause):
    QUESTION = PREDICT_TEXT
    CARD = PREDICT_CARD
    SECONDS = 4.5

    def construct(self):
        tracks, headings = compare_tracks()
        self.add(tracks, headings, prediction_tokens(), prediction_playheads(), schematic(), prediction_question())
        self.wait(self.SECONDS)


class S08Reveal(SpokenScene):
    def construct(self):
        long_tracks, old_heads = compare_tracks()
        short_tracks, heads = compare_tracks(right=1.1, headings=("reliable cue", "random cue"))
        question = prediction_question()
        answer = question_card("Usually not", y=3.22, size=42, color=RED)
        tokens = prediction_tokens()
        top, bottom = PREDICT_Y
        self.add(schematic(), long_tracks, old_heads, tokens, question)
        self.at("usually not")
        self.play(swap(question, answer, run_time=0.78), FadeOut(tokens), FadeOut(old_heads),
                  ReplacementTransform(long_tracks, short_tracks), run_time=0.85)
        self.play(FadeIn(heads), run_time=0.49)

        self.at("the random crinkle")
        random_cue = event("cue", -3.8, bottom)
        random_cursor = marker(-5.63, bottom)
        ghost = link(p(3.23, bottom), 1.45, 0.57)
        self.play(FadeIn(random_cue), FadeIn(random_cursor), run_time=0.46)
        self.play(follow_marker(random_cursor, -1.34, bottom), run_time=0.85, rate_func=linear)
        self.at("weak link")
        self.play(FadeIn(ghost), run_time=0.55)
        self.at("none at all")
        weak = label("weak or no link", 4.16, -2.60, 32, RED)
        self.play(FadeOut(ghost), FadeIn(weak), run_time=0.8)

        self.at("the brain learns")
        hub = brain(p(2.94, top), 0.86)
        memory = link(p(2.94, top - 0.09), 0.84)
        gauge, reaction = meter(p(5.02, top), height=1.57, width=0.74)
        self.play(FadeIn(hub), FadeIn(gauge), run_time=0.79)
        cue, food = event("cue", -2.84, top), event("food", -1.70, top)
        self.play(FadeIn(cue), run_time=0.44)
        self.at("reliably predicts")
        self.play(FadeIn(food), run_time=0.42)
        self.play(GrowFromCenter(memory), reaction.animate.set_value(0.84), run_time=1.25)
        reliability = label("tracks reliability", 3.77, -0.29, 31, TEXT)
        self.play(FadeIn(reliability), run_time=0.54)
        self.at("without dependable warning")
        self.play(FadeOut(random_cue), FadeOut(random_cursor), run_time=0.36)
        random_cue = event("cue", -4.73, bottom)
        random_cursor = marker(-5.56, bottom)
        self.play(FadeIn(random_cue), FadeIn(random_cursor), run_time=0.4)
        self.play(follow_marker(random_cursor, -2.74, bottom), run_time=1.06, rate_func=linear)
        self.at("little reason to expect")
        self.play(follow_marker(random_cursor, 0.55, bottom), run_time=1.63, rate_func=linear)
        self.finish()


class S09Extinction(SpokenScene):
    def construct(self):
        training = track()
        fields = measurement_fields()
        cue = event("cue", -4.35, TRACK_Y)
        food = event("food", -3.18, TRACK_Y)
        cursor = marker(-5.63, TRACK_Y)
        trained, *_ = dog_world(level=0.76, stored=True)
        self.add(training, trained, schematic(), cursor)
        self.at("the crinkle has come")
        self.play(FadeIn(cue), follow_marker(cursor, -4.35, TRACK_Y), run_time=0.79)
        self.play(FadeIn(food), follow_marker(cursor, -3.18, TRACK_Y), run_time=0.9)
        self.at("now the sound keeps")
        slot = food_slot(-3.18, TRACK_Y)
        no_food = label("no food", -3.18, 2.89, 30, ORANGE)
        self.play(FadeOut(food), FadeOut(trained), follow_marker(cursor, -4.35, TRACK_Y), run_time=0.64)
        self.play(FadeIn(slot), FadeIn(no_food), follow_marker(cursor, -2.23, TRACK_Y), run_time=0.98)
        self.at("to track the reaction")
        next_cue, next_slot = event("cue", -0.44, TRACK_Y), food_slot(0.73, TRACK_Y)
        self.play(FadeOut(cue), FadeOut(slot), FadeOut(no_food),
                  FadeIn(next_cue), follow_marker(cursor, -0.44, TRACK_Y), run_time=1.03)
        self.at("count saliva drops")
        new_label = label("no food", 0.73, 2.89, 30, ORANGE)
        self.play(FadeIn(fields[0], shift=UP * 0.18), FadeIn(next_slot), FadeIn(new_label),
                  follow_marker(cursor, 1.68, TRACK_Y), run_time=0.85)
        self.at("each time the sound plays")
        final_cue, final_slot = event("cue", 3.0, TRACK_Y), food_slot(4.17, TRACK_Y)
        self.play(FadeOut(next_cue), FadeOut(next_slot), FadeOut(new_label), FadeIn(final_cue),
                  follow_marker(cursor, 3.0, TRACK_Y), run_time=1.24)
        self.at("time how long it takes")
        self.play(FadeIn(fields[1], shift=UP * 0.18), run_time=1.03)
        self.play(FadeIn(final_slot), FadeIn(label("no food", 4.17, 2.89, 30, ORANGE)),
                  follow_marker(cursor, 5.12, TRACK_Y), run_time=1.18)
        self.finish()


def clock_face(center):
    face = Circle(radius=0.73, stroke_color=TEXT, stroke_width=4,
                  fill_color=SLATE, fill_opacity=1).move_to(center)
    ticks = VGroup(*[
        line(center + rotate_vector(UP * 0.53, angle),
             center + rotate_vector(UP * 0.64, angle), DIM_RAIL, 2.5)
        for angle in (0, PI / 2, PI, 3 * PI / 2)
    ])
    hand = line(center, center + p(0.25, 0.41), TEXT, 4)
    minute = line(center, center + p(-0.18, -0.19), TEXT, 3)
    return VGroup(face, ticks, hand, minute), hand


def metronome(center):
    shell = Polygon(p(-1.40, -0.92), p(-0.70, 0.94), p(0.70, 0.94), p(1.40, -0.92),
                    stroke_color=BLUE, stroke_width=4, fill_color=SLATE, fill_opacity=1).shift(center)
    pivot = center + DOWN * 0.72
    weight = RoundedRectangle(width=0.52, height=0.36, corner_radius=0.07,
                              fill_color=BLUE, fill_opacity=1, stroke_width=0).move_to(pivot + UP * 1.14)
    needle = VGroup(line(pivot, pivot + UP * 1.55, BLUE, 24), weight)
    return shell, needle, pivot


class S10Handoff(SpokenScene):
    def construct(self):
        old_track = track()
        fields = measurement_fields()
        cue = event("cue", 3.0, TRACK_Y)
        absence = VGroup(food_slot(4.17, TRACK_Y), label("no food", 4.17, 2.89, 30, ORANGE))
        cursor = marker(5.12, TRACK_Y)
        self.add(old_track, fields, cue, absence, cursor, schematic())
        self.at("what might the dog do")
        clock, hand = clock_face(p(-3.85, 1.82))
        pause = label("quiet pause", -3.85, 2.95, 31)
        question = label("?", -1.26, 1.81, 62)
        self.play(FadeOut(old_track), FadeOut(absence), FadeOut(cursor), FadeIn(clock),
                  run_time=0.75)
        self.at("after a quiet pause")
        self.play(Rotate(hand, angle=-0.88, about_point=hand.get_start()), FadeIn(pause),
                  FadeIn(question), run_time=0.94)
        self.at("ivan pavlov tested")
        body, pendulum, pivot = metronome(p(3, 1.58))
        self.play(ReplacementTransform(cue, body), FadeIn(pendulum),
                  run_time=1.38)
        self.at("ticking device called")
        self.play(Succession(Rotate(pendulum, angle=-0.60, about_point=pivot),
                            Rotate(pendulum, angle=1.20, about_point=pivot),
                            Rotate(pendulum, angle=-1.20, about_point=pivot),
                            Rotate(pendulum, angle=0.60, about_point=pivot)),
                  run_time=2.56)
        self.at("his records let you check")
        records = label("Pavlov’s data", 3.0, 2.93, 32, BLUE)
        self.play(FadeIn(records), FadeOut(clock), FadeOut(question), FadeOut(pause),
                  run_time=0.76)
        rail, routes = before_after()
        dog, response, _, _, _, _, paths, _ = dog_world(stored=True)
        self.at("a sound can come")
        self.play(FadeOut(fields), FadeOut(body), FadeOut(pendulum), FadeOut(records), run_time=0.49)
        self.play(FadeIn(rail), FadeIn(routes), FadeIn(dog), run_time=0.51)
        crinkle = event("cue", -4.7, TRACK_Y)
        left_glow = active_half(-5.72, -0.24, color=BLUE)
        self.play(FadeIn(crinkle), GrowFromEdge(left_glow, LEFT), run_time=0.74)
        self.at("before the food even")
        self.play(crinkle.animate.move_to(p(-1.60, TRACK_Y)),
                  signal_run(nerve_signal(paths[0]), paths[0], 1.0),
                  response.animate.set_value(0.73), run_time=1.35, rate_func=linear)
        self.at("next comes how")
        self.play(FadeOut(crinkle), run_time=0.45)
        highlight = marker(-1.6, TRACK_Y, TEAL)
        self.add(highlight)
        self.play(follow_marker(highlight, 0, TRACK_Y), FadeOut(dog), run_time=0.72, rate_func=linear)
        self.at("after a choice")
        self.play(follow_marker(highlight, 5.68, TRACK_Y), FadeOut(left_glow),
                  GrowFromEdge(active_half(0.25, 5.72, color=TEAL), LEFT), run_time=2.02, rate_func=linear)
        self.finish()


class S11End(EndCard):
    LINE = "A reliable cue before a reflex trigger builds a learned reaction."
