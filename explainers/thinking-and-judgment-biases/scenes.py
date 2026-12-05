"""Chapter one: fast shortcuts, slow checks, and the classroom door prediction.

AMBER (GOLD): fast shortcuts and prototypes. BLUE: checks and algorithms.
GREEN: branching and gain wording. CORAL (RED): blocks and loss wording.
TEXT and GREY: neutral objects and their labels.
"""

from bp_parts import *


AMBER = GOLD
CORAL = RED
BOARD = "#202835"
RIM = "#46546A"
PAPER = "#D4DFEA"
CUP = "#65869C"
DOOR = "#758DA9"


def point(x, y):
    return np.array([x, y, 0.0])


def panel(w, h, at, color=RIM, fill=BOARD, radius=0.2, stroke=2.5):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=stroke, fill_color=fill, fill_opacity=1,
    ).move_to(at)


def tinted(color, amount):
    return interpolate_color(ManimColor(BOARD), ManimColor(color), amount)


def workbench():
    return VGroup(
        panel(12.85, 5.48, point(0, -0.08), radius=0.3),
        scope_tag(size=28, color=TEXT),
    )


def heading(words, color=TEXT, x=0, y=3.19, size=37):
    return T(words, size, color, weight=MEDIUM).move_to(point(x, y))


def signal_bar(name, color, y, value):
    """Qualitative bar. Its fill and track share a fixed left edge."""
    level = ValueTracker(value)
    x = 4.69
    track = panel(2.52, 0.59, point(x, y), color=RIM, fill=BG, radius=0.16)
    fill = RoundedRectangle(
        width=2.30, height=0.36, corner_radius=0.07, stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to(point(x, y))
    full = fill.copy()

    def fill_to_level(mob):
        width = 2.30 * level.get_value()
        if not np.isclose(mob.width, width):
            left = x - 1.15
            shape = full.copy().stretch_to_fit_width(width).move_to(point(left + width / 2, y))
            mob.set_points(shape.get_points())

    fill.add_updater(fill_to_level, call_updater=True)
    name_label = T(name, 28, color).next_to(track, UP, buff=0.15).align_to(track, LEFT)
    return VGroup(track, fill, name_label), level


def yogurt_cup(x, words, color):
    body = Polygon(
        point(x - 1.83, 1.30), point(x + 1.83, 1.30),
        point(x + 1.34, -1.75), point(x - 1.34, -1.75),
        stroke_color=PAPER, stroke_width=3, fill_color=CUP, fill_opacity=1,
    )
    lid = panel(3.90, 0.37, point(x, 1.42), color=PAPER, fill="#ABC6D6", radius=0.12, stroke=3)
    band = panel(3.22, 0.88, point(x, -0.26), color=color, fill=tinted(color, 0.19), radius=0.15, stroke=3)
    label = T(words, 32, color, weight=BOLD).move_to(band)
    nutrition_track = panel(2.92, 0.24, point(x, -2.18), radius=0.1, fill=BG)
    nutrition_fill = panel(2.62, 0.10, point(x - 0.04, -2.18), color=PAPER, fill=PAPER, radius=0.04, stroke=0)
    divider = Line(point(x + 0.99, -2.29), point(x + 0.99, -2.07), color=BG, stroke_width=5)
    return VGroup(body, lid), band, label, VGroup(nutrition_track, nutrition_fill, divider)


def yogurt_pair():
    return yogurt_cup(-3.61, "90% fat-free", GREEN), yogurt_cup(0.63, "10% fat", CORAL)


def yogurt_world():
    left, right = yogurt_pair()
    left[0][0].set_fill("#6B9B62")
    right[0][0].set_fill("#985E62")
    cups = VGroup(VGroup(*left), VGroup(*right))
    fast, fast_level = signal_bar("fast", AMBER, 1.27, 0.82)
    slow, slow_level = signal_bar("slow", BLUE, -0.37, 0.53)
    return cups, fast, slow, fast_level, slow_level


class S00Hook(SpokenScene):
    def construct(self):
        left, right = yogurt_pair()
        fast, fast_level = signal_bar("fast", AMBER, 1.27, 0.24)
        slow, slow_level = signal_bar("slow", BLUE, -0.37, 0.23)
        self.add(workbench())

        self.at("two cups")
        self.add(left[0])
        self.play(FadeIn(right[0], shift=LEFT * 0.22), run_time=0.82)
        self.at("same yogurt")
        self.play(FadeIn(left[3]), FadeIn(right[3]), run_time=1.25)
        self.at("pull your judgment")
        self.play(
            LaggedStart(GrowFromCenter(left[1]), GrowFromCenter(right[1]), lag_ratio=0.52),
            run_time=2.1,
        )
        self.at("one label says")
        self.play(FadeIn(left[2]), left[0][0].animate.set_fill("#6B9B62"), run_time=0.91)
        self.at("the other")
        self.play(FadeIn(right[2]), right[0][0].animate.set_fill("#985E62"), run_time=0.96)
        self.at("your mind balances")
        self.play(FadeIn(fast), FadeIn(slow), run_time=0.78)
        self.at("fast mental shortcuts")
        self.play(fast_level.animate.set_value(0.82), run_time=0.92)
        self.at("slower careful checks")
        self.play(slow_level.animate.set_value(0.53), run_time=1.66)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Fast Shortcuts, Slow Checks"
    LESSON = "Thinking, Problem Solving and Judgment Biases"

    def construct(self):
        cups, fast, slow, _, _ = yogurt_world()
        self.add(workbench(), cups, fast, slow)
        title = fit_text(self.TITLE, max_w=11.8, size=48, min_size=36, font=TITLE_FONT)
        title.move_to(point(0, 3.24))
        self.play(FadeIn(title, shift=UP * 0.11), run_time=0.35)
        self.wait(self.narration_s - self.elapsed())


def desk_chair(at, accent=False):
    wood = "#B88959"
    edge = AMBER if accent else PAPER
    back = panel(1.03, 0.74, point(-0.04, 0.60), color=edge, fill=wood, radius=0.13, stroke=3)
    supports = VGroup(
        Line(point(-0.4, 0.38), point(-0.4, -0.17), color=edge, stroke_width=6),
        Line(point(0.35, 0.38), point(0.35, -0.17), color=edge, stroke_width=6),
        Line(point(-0.45, -0.33), point(-0.55, -0.94), color=edge, stroke_width=6),
        Line(point(0.45, -0.33), point(0.55, -0.94), color=edge, stroke_width=6),
    )
    seat = panel(1.28, 0.26, point(0, -0.22), color=edge, fill=wood, radius=0.09, stroke=3)
    return VGroup(supports, back, seat).move_to(at)


def beanbag(at):
    outline = VMobject(stroke_color=PAPER, stroke_width=3, fill_color=CUP, fill_opacity=1)
    outline.set_points_smoothly([
        point(-0.66, -0.37), point(-0.58, 0.08), point(-0.24, 0.51),
        point(0.16, 0.53), point(0.40, 0.14), point(0.67, -0.20),
        point(0.58, -0.47), point(0, -0.54), point(-0.66, -0.37),
    ])
    seam = ArcBetweenPoints(point(-0.47, -0.40), point(0.40, -0.32), angle=0.45, color=PAPER, stroke_width=2)
    return VGroup(outline, seam).move_to(at)


TARGET_CENTER = point(-1.48, -0.08)
BAG_SEAT = point(0.25, -1.23)


def chair_world():
    rings = VGroup(*(
        Circle(radius=r, color=AMBER, stroke_width=3, fill_color=tinted(AMBER, tone), fill_opacity=1).move_to(TARGET_CENTER)
        for r, tone in [(2.63, 0.16), (1.67, 0.24), (1.20, 0.36)]
    ))
    concept = heading("Concept: chair", AMBER, x=-1.48)
    prototype = caption("prototype", size=32, color=AMBER, y=-3.15).set_x(-1.48)
    model = desk_chair(TARGET_CENTER).scale(1.21)
    bag = beanbag(BAG_SEAT).scale(0.65)
    fast, fast_level = signal_bar("fast", AMBER, 0.63, 0.84)
    return rings, concept, prototype, model, bag, fast, fast_level


class S02ConceptsPrototypes(SpokenScene):
    def construct(self):
        cups, old_fast, old_slow, _, _ = yogurt_world()
        rings, concept, prototype, model, bag, fast, fast_level = chair_world()
        fast_level.set_value(0.24)
        self.add(workbench(), cups, old_fast, old_slow)

        self.at("start with how")
        self.play(FadeOut(cups), FadeOut(old_fast), FadeOut(old_slow), run_time=0.55)
        self.play(GrowFromCenter(rings[0]), FadeIn(fast), run_time=1.28)
        self.at("group similar things")
        self.play(LaggedStart(*(GrowFromCenter(ring) for ring in rings[1:]), lag_ratio=0.75), run_time=2.18)
        self.at("called concepts")
        self.play(FadeIn(concept), run_time=0.6)
        self.at("instead of checking")
        self.play(GrowFromCenter(model), run_time=1.27)
        self.at("match against a prototype")
        self.play(FadeIn(prototype), rings[2].animate.set_fill(tinted(AMBER, 0.69)), run_time=2.13)
        match = desk_chair(point(-4.90, -0.08), accent=True).scale(1.21)
        self.at("a desk chair")
        self.play(FadeIn(match), run_time=0.38)
        self.at("matches fast")
        self.play(match.animate.move_to(TARGET_CENTER), fast_level.animate.set_value(0.84), run_time=0.54)
        self.remove(match)
        self.at("a beanbag")
        bag.move_to(point(1.96, -0.99))
        self.play(FadeIn(bag), run_time=0.30)
        self.play(bag.animate.move_to(point(0.96, -0.98)), run_time=0.63)
        self.play(bag.animate.move_to(BAG_SEAT), run_time=1.10)
        self.finish()


LOCK_CENTER = point(-1.35, -0.10)
DIGIT_X = (-3.89, -1.78, 0.33)


def lock_case(code, opened=False):
    """The same three-wheel lock, with one tracker for its displayed code."""
    body = panel(8.52, 4.09, LOCK_CENTER, color=BLUE, fill="#344B63", radius=0.26, stroke=4)
    face = panel(7.92, 3.28, LOCK_CENTER + DOWN * 0.10, color="#728EA6", fill="#253647", radius=0.19)
    slots = VGroup(*(panel(1.80, 2.16, point(x, -0.12), color="#809EB9", fill="#111D2B", stroke=3) for x in DIGIT_X))
    digits = VGroup(*(M(str(d), 78).move_to(point(x, -0.14)) for x, d in zip(DIGIT_X, f"{code:03d}"))).set_z_index(3)
    tracker = ValueTracker(code)
    glyphs = [[M(str(i), 78).move_to(point(x, -0.14)) for i in range(10)] for x in DIGIT_X]
    last = code

    def display_each_digit(mob):
        nonlocal last
        value = int(tracker.get_value() + 1e-6)
        if value != last:
            for glyph, bank, digit in zip(mob, glyphs, f"{value:03d}"):
                glyph.become(bank[int(digit)])
            last = value

    digits.add_updater(display_each_digit)
    latch = panel(0.93, 0.86, point(2.09, -0.12), color=PAPER, fill="#648099", radius=0.14, stroke=3)
    if opened:
        latch.shift(UP * 0.56)
    return body, face, slots, digits, latch, tracker


def algorithm_formula():
    return VGroup(*(M(term, 46, TEXT) for term in ("10", "× 10", "× 10", "= 1,000"))).arrange(RIGHT, buff=0.23).move_to(point(-1.35, 3.12))


def lock_status(words, color):
    return heading(words, color=color, x=4.65, y=-0.37, size=30)


class S03Algorithm(SpokenScene):
    def construct(self):
        rings, concept, prototype, model, bag, old_fast, _ = chair_world()
        rings[2].set_fill(tinted(AMBER, 0.69))
        old = VGroup(rings, concept, prototype, model, bag, old_fast)
        body, face, slots, digits, latch, code = lock_case(0)
        slow, slow_level = signal_bar("slow", BLUE, 1.27, 0.05)
        label = caption("algorithm", size=34, color=BLUE, y=-3.12).set_x(-1.35)
        formula = algorithm_formula()
        self.add(workbench(), old)

        self.at("with clear rules")
        self.play(FadeOut(old), run_time=0.45)
        self.play(GrowFromCenter(body), run_time=0.86)
        self.at("an algorithm")
        self.play(FadeIn(label), FadeIn(face), run_time=0.72)
        self.at("step by step")
        self.play(LaggedStart(*(FadeIn(slot, shift=UP * 0.14) for slot in slots), lag_ratio=0.35), run_time=1.01)
        self.at("follow it properly")
        self.play(FadeIn(digits), FadeIn(latch), FadeIn(slow), run_time=0.65)
        self.play(code.animate.set_value(3), slots[2].animate.set_fill("#42728E"), run_time=2.28, rate_func=linear)
        self.at("on a three digit lock")
        self.play(slots[0].animate.set_stroke(BLUE, width=5), slots[1].animate.set_stroke(BLUE, width=5),
                  slots[2].animate.set_stroke(BLUE, width=5).set_fill("#111D2B"), run_time=0.68)
        self.at("ten choices on each wheel")
        self.play(FadeIn(formula[0]), slots[0].animate.set_fill("#42728E"), run_time=0.60)
        self.at("ten times ten")
        self.play(FadeIn(formula[1]), slots[0].animate.set_fill("#111D2B"),
                  slots[1].animate.set_fill("#42728E"), run_time=0.70)
        self.play(FadeIn(formula[2]), slots[1].animate.set_fill("#111D2B"),
                  slots[2].animate.set_fill("#42728E"), run_time=0.71)
        self.at("one thousand codes")
        self.play(FadeIn(formula[3]), slots[0].animate.set_stroke("#809EB9", width=3),
                  slots[1].animate.set_stroke("#809EB9", width=3),
                  slots[2].animate.set_stroke("#809EB9", width=3).set_fill("#111D2B"), run_time=0.81)
        self.at("testing every code")
        self.play(code.animate.set_value(999), slow_level.animate.set_value(0.89), run_time=4.13, rate_func=linear)
        self.play(latch.animate.shift(UP * 0.56), slow_level.animate.set_value(1.0),
                  FadeIn(lock_status("opens", BLUE)), run_time=0.65)
        self.finish()


def heuristic_heading():
    return heading("heuristic", AMBER, x=-1.35)


def birthday_route():
    return ArcBetweenPoints(
        point(-5.1, 2.06), point(2.64, 2.06), angle=-0.42,
        stroke_color=AMBER, stroke_width=7,
    ).add_tip(tip_length=0.25)


class S04Heuristic(SpokenScene):
    def construct(self):
        body, face, slots, digits, latch, code = lock_case(999, opened=True)
        slow, _ = signal_bar("slow", BLUE, 1.27, 1.0)
        fast, fast_level = signal_bar("fast", AMBER, 1.27, 0.10)
        label = caption("algorithm", size=34, color=BLUE, y=-3.12).set_x(-1.35)
        birthday = caption("try birthday", size=34, color=AMBER, y=-3.12).set_x(-1.35)
        code_range = M("000–999", 28, TEXT).move_to(point(-4.71, 3.18))
        opens = lock_status("opens", BLUE)
        uncertain = lock_status("?", AMBER)
        certainty, certainty_level = signal_bar("certainty", BLUE, -1.58, 0.98)
        formula = algorithm_formula()
        route = birthday_route()
        self.add(workbench(), body, face, slots, digits, latch, slow, opens, formula, label)

        self.at("when time is short")
        self.play(FadeOut(formula), FadeOut(opens), FadeOut(slow), FadeOut(label),
                  latch.animate.shift(DOWN * 0.56), run_time=0.85)
        code.set_value(0)
        self.at("a heuristic")
        self.play(FadeIn(heuristic_heading()), run_time=0.61)
        self.play(FadeIn(fast), FadeIn(certainty), run_time=0.56)
        self.at("trades certainty for speed")
        self.play(certainty_level.animate.set_value(0.54), fast_level.animate.set_value(0.48),
                  FadeIn(code_range), run_time=1.46)
        self.at("trying your birthday")
        self.play(Create(route), run_time=0.92)
        code.set_value(417)
        self.play(FadeIn(birthday), FadeOut(code_range), fast_level.animate.set_value(0.92),
                  slots.animate.set_stroke(AMBER, width=4), run_time=0.51)
        self.play(FadeIn(uncertain), run_time=0.66)
        self.at("shortcuts are not sloppy mistakes")
        self.play(slots.animate.set_fill(tinted(AMBER, 0.20)), run_time=1.30)
        self.at("they often work well")
        self.play(latch.animate.shift(UP * 0.18), run_time=0.69)
        self.at("never guarantee success")
        self.play(latch.animate.shift(DOWN * 0.18), slots.animate.set_fill("#111D2B"), run_time=1.29)
        self.finish()


def balance_parts():
    base = Polygon(point(-1.47, -2.19), point(1.47, -2.19), point(0, -0.17),
                   color=PAPER, stroke_width=3, fill_color="#62768C", fill_opacity=1)
    beam = panel(10.15, 0.41, point(0, -0.18), color=PAPER, fill="#62768C", radius=0.13, stroke=3)
    pivot = Dot(point(0, -0.18), radius=0.13, color=PAPER)
    fast = boxed_label("fast shortcuts", AMBER, size=36, box=(3.50, 1.36), fill_opacity=0.28).move_to(point(-3.01, 0.86))
    slow = boxed_label("slow checks", BLUE, size=36, box=(3.50, 1.36), fill_opacity=0.28).move_to(point(3.01, 0.86))
    slow.label.set_color(TEXT)
    return base, beam, pivot, fast, slow


def balance_end():
    save = T("save time", 32, AMBER).move_to(point(-3.80, -1.06))
    catch = T("catch errors", 32, BLUE).move_to(point(3.80, -1.06))
    gap = DashedVMobject(panel(1.71, 0.77, point(4.52, 1.98), color=GREY, fill=BOARD, radius=0.12), num_dashes=15)
    gap.set_fill(opacity=0).set_stroke(GREY, width=3)
    missing = heading("missing facts", x=4.30, y=3.15, size=31)
    return save, catch, gap, missing


class S05GuidingIdea(SpokenScene):
    def construct(self):
        body, face, slots, digits, latch, _ = lock_case(417)
        slots.set_stroke(AMBER, width=4)
        fast_bar, _ = signal_bar("fast", AMBER, 1.27, 0.92)
        certainty, _ = signal_bar("certainty", BLUE, -1.58, 0.54)
        old = VGroup(body, face, slots, digits, latch, fast_bar, certainty, lock_status("?", AMBER),
                     heuristic_heading(), birthday_route(), caption("try birthday", size=34, color=AMBER, y=-3.12).set_x(-1.35))
        base, beam, pivot, fast, slow = balance_parts()
        save, catch, gap, missing = balance_end()
        self.add(workbench(), old)

        self.at("that trade off")
        self.play(FadeOut(old), run_time=0.41)
        self.play(GrowFromCenter(base), GrowFromCenter(beam), FadeIn(pivot), run_time=0.63)
        self.at("speed and certainty")
        self.play(FadeIn(fast, shift=DOWN * 0.22), FadeIn(slow, shift=DOWN * 0.22), run_time=1.18)
        self.at("fast mental shortcuts")
        self.play(FadeIn(save),
                  *(Rotate(part, -0.09, about_point=pivot.get_center()) for part in (beam, fast, slow)),
                  run_time=1.69)
        self.at("slower checks help")
        self.play(*(Rotate(part, 0.09, about_point=pivot.get_center()) for part in (beam, fast, slow)),
                  run_time=1.01)
        self.at("catch predictable errors")
        self.play(FadeIn(catch), slow.box.animate.set_fill(BLUE, opacity=0.61), run_time=2.50)
        self.at("even slow checks")
        self.play(slow.box.animate.set_fill(BLUE, opacity=0.28), run_time=2.12)
        self.at("when key facts are missing")
        self.play(Create(gap), run_time=0.85)
        self.play(FadeIn(missing), run_time=0.54)
        self.finish()


def decision_panels():
    return TwoPanel("convergent thinking", "divergent thinking",
                    colors=(BLUE, GREEN), top=2.47, bottom=-2.61, width=12.25, gap=0.31, size=31)


def flow_arrow(start, end, color, width=6):
    return Arrow(start, end, buff=0, color=color, stroke_width=width, tip_length=0.23)


def converge(x, target):
    starts = [point(x - 2.15, y) for y in (1.03, -0.32, -1.67)]
    trough = Polygon(
        point(x - 2.3, 1.25), point(x + 0.95, 0.07), point(x + 0.95, -0.71),
        point(x - 2.3, -1.89), stroke_width=0, fill_color=tinted(BLUE, 0.20), fill_opacity=1,
    )
    routes = VGroup(*(flow_arrow(start, target, BLUE) for start in starts))
    return trough, routes


def diverge(x):
    origin = point(x - 2.03, -0.32)
    ends = [point(x + 1.83, y) for y in (1.04, -0.32, -1.68)]
    fan = Polygon(
        point(x - 2.21, -0.58), point(x - 2.21, -0.06), point(x + 1.85, 1.23),
        point(x + 1.85, -1.87), stroke_width=0, fill_color=tinted(GREEN, 0.19), fill_opacity=1,
    )
    paths = VGroup(*(flow_arrow(origin, end + LEFT * 0.32, GREEN) for end in ends))
    candidates = VGroup(*(Dot(end, radius=0.25, color=GREEN, stroke_width=3, stroke_color=PAPER) for end in ends))
    return fan, paths, candidates


def two_modes():
    frames = decision_panels()
    x_left = frames.left_frame.get_x()
    x_right = frames.right_frame.get_x()
    funnel, narrowing = converge(x_left, point(x_left + 1.12, -0.32))
    fan, branching, candidates = diverge(x_right)
    answer = boxed_label("x = ?", BLUE, size=31, box=(1.44, 0.84), fill_opacity=0.28).move_to(point(x_left + 1.96, -0.32))
    check = boxed_label("✓", BLUE, size=34, box=(1.44, 0.84), fill_opacity=0.28).move_to(answer)
    fundraiser = T("club fundraiser", 30, GREEN).move_to(point(x_right, -2.13))
    return frames, funnel, narrowing, answer, check, fan, branching, candidates, fundraiser


class S06ConvergentDivergent(SpokenScene):
    def construct(self):
        base, beam, pivot, fast, slow = balance_parts()
        old = VGroup(base, beam, pivot, fast, slow, *balance_end())
        frames, funnel, narrowing, answer, check, fan, branching, candidates, fundraiser = two_modes()
        self.add(workbench(), old)

        self.at("problems also call")
        self.play(FadeOut(old), run_time=0.55)
        self.play(Create(frames.left_frame), Create(frames.right_frame), run_time=1.28)
        self.play(FadeIn(funnel), FadeIn(fan), run_time=0.82)
        self.at("convergent thinking")
        self.play(FadeIn(frames.left_head), run_time=0.55)
        self.at("narrows clues down")
        self.play(LaggedStart(*(GrowArrow(arrow) for arrow in narrowing), lag_ratio=0.48), run_time=1.78)
        self.at("like solving an algebra")
        self.play(FadeIn(answer), run_time=0.80)
        self.at("equation for x")
        self.play(swap(answer, check, run_time=0.70),
                  funnel.animate.set_fill(tinted(BLUE, 0.49)), run_time=1.13)
        self.at("divergent thinking")
        self.play(FadeIn(frames.right_head), run_time=0.56)
        self.at("branches outward")
        self.play(LaggedStart(*(GrowArrow(arrow) for arrow in branching), lag_ratio=0.44), run_time=1.71)
        self.at("many ideas")
        self.play(LaggedStart(*(GrowFromCenter(orb) for orb in candidates), lag_ratio=0.38), run_time=1.19)
        self.at("a school club")
        self.play(FadeIn(fundraiser), fan.animate.set_fill(tinted(GREEN, 0.26)), run_time=0.98)
        self.finish()


def combined_modes():
    fan, branching, candidates = diverge(-3.07)
    funnel = Polygon(
        point(-0.60, 1.33), point(4.62, 0.11), point(4.62, -0.75), point(-0.60, -1.97),
        stroke_width=0, fill_color=tinted(BLUE, 0.26), fill_opacity=1,
    )
    paths = VGroup(*(flow_arrow(orb.get_right() + RIGHT * 0.13, point(4.42, -0.32), BLUE) for orb in candidates))
    answer = Dot(point(4.93, -0.32), radius=0.34, color=TEXT, stroke_width=4, stroke_color=BLUE)
    label = place_label(T("working answer", 32), answer, dirs=(DOWN,), buff=0.65).set_x(4.46)
    branch_label = heading("Divergent thinking", GREEN, x=-3.14, size=33)
    funnel_label = heading("Convergent thinking", BLUE, x=3.01, size=33)
    return fan, branching, candidates, funnel, paths, answer, label, branch_label, funnel_label


class S06bCombineModes(SpokenScene):
    def construct(self):
        frames, old_funnel, old_narrowing, _, check, old_fan, old_branching, old_candidates, fundraiser = two_modes()
        old_funnel.set_fill(tinted(BLUE, 0.49))
        old_fan.set_fill(tinted(GREEN, 0.26))
        fan, branching, candidates, funnel, paths, answer, label, branch_label, funnel_label = combined_modes()
        self.add(workbench(), frames, old_funnel, old_narrowing, check, old_fan, old_branching, old_candidates, fundraiser)

        self.at("open problems can use")
        self.play(FadeOut(frames), FadeOut(check), FadeOut(fundraiser),
                  FadeOut(old_narrowing), FadeOut(old_branching), FadeOut(old_candidates), run_time=0.58)
        self.play(ReplacementTransform(old_fan, fan, path_arc=-0.34),
                  ReplacementTransform(old_funnel, funnel, path_arc=-0.34), run_time=1.73)
        self.at("first divergent thinking")
        self.play(FadeIn(branch_label), run_time=0.57)
        self.at("branches out")
        self.play(LaggedStart(*(GrowArrow(arrow) for arrow in branching), lag_ratio=0.47), run_time=1.09)
        self.at("fresh options")
        self.play(LaggedStart(*(GrowFromCenter(orb) for orb in candidates), lag_ratio=0.44), run_time=1.24)
        self.at("then convergent thinking")
        self.play(FadeIn(funnel_label), run_time=0.66)
        self.at("tests those options")
        self.play(LaggedStart(*(GrowArrow(arrow) for arrow in paths), lag_ratio=0.45), run_time=1.62)
        self.at("narrows them down")
        self.play(FadeOut(paths[0]), FadeOut(candidates[0]), run_time=0.53)
        self.play(FadeOut(paths[2]), FadeOut(candidates[2]), run_time=0.53)
        self.at("single answer")
        self.play(GrowFromCenter(answer), FadeIn(label), run_time=0.79)
        self.finish()


HINGE = point(-3.33, 1.93)
BOOK_HOME = point(3.43, -1.22)
BOOK_STOP = point(-0.65, -1.64)
CLOSED = 6 * DEGREES
OPEN = 65 * DEGREES
PROPPED = 48 * DEGREES
QUESTION = "Textbook or keep looking?"
OPTIONS = ("Textbook", "Keep looking")


def door_swing_arc(start):
    return Arc(radius=3.78, start_angle=-PI / 2 + start, angle=OPEN - start, arc_center=HINGE,
               color=GREY, stroke_width=2.5)


def door_frame(swing_start):
    return VGroup(
        panel(1.63, 0.58, point(-4.03, 2.23), color=PAPER, fill="#50617B", radius=0.09, stroke=3),
        panel(1.63, 0.58, point(-4.03, -2.24), color=PAPER, fill="#50617B", radius=0.09, stroke=3),
        door_swing_arc(swing_start),
    )


def door_leaf():
    slab = Polygon(
        *(HINGE + point(x, y) for x, y in [(-0.3, 0.08), (0.3, 0.08), (0.3, -3.74),
                                           (0.22, -3.81), (-0.22, -3.81), (-0.3, -3.74)]),
        stroke_color=PAPER, stroke_width=3, fill_color=DOOR, fill_opacity=1,
    )
    inset = panel(0.29, 2.18, HINGE + DOWN * 1.54, color="#A9BED3", fill="#627A95", radius=0.07, stroke=2)
    knob = Dot(HINGE + DOWN * 3.49 + RIGHT * 0.10, radius=0.105, color=PAPER)
    return VGroup(slab, inset, knob)


def door_world(opening=OPEN, swing_start=CLOSED):
    frame = door_frame(swing_start)
    tracker = ValueTracker(opening)
    initial = door_leaf()
    door = initial.copy().rotate(opening, about_point=HINGE)
    door.add_updater(lambda m: m.become(initial.copy().rotate(tracker.get_value(), about_point=HINGE)))
    hinge = Dot(HINGE, radius=0.155, color=PAPER, stroke_width=2.5, stroke_color=GREY)
    return frame, door, hinge, tracker


def textbook(at=BOOK_HOME):
    pages = panel(3.37, 1.50, point(0.03, -0.12), color=PAPER, fill="#96AFC4", radius=0.11, stroke=3)
    cover = panel(3.52, 1.52, point(0, 0.06), color=BLUE, fill="#344E66", radius=0.13, stroke=3)
    spine = Line(point(-1.47, -0.53), point(-1.47, 0.64), color=BLUE, stroke_width=4)
    return VGroup(pages, cover, spine).move_to(at)


def book_halo():
    return RoundedRectangle(width=3.93, height=2.11, corner_radius=0.31, stroke_color=CORAL,
                            stroke_width=3.5, stroke_opacity=0.67).move_to(BOOK_HOME)


def predict_question():
    card = question_card(QUESTION, OPTIONS, y=3.18, size=37, chip_size=28, chips_at=point(3.78, 1.19), color=TEXT)
    card.question.set_x(0)
    return card


class S07PredictDoor(SpokenScene):
    def construct(self):
        fan, branching, candidates, funnel, paths, answer, label, branch_label, funnel_label = combined_modes()
        old = VGroup(fan, branching, candidates[1], funnel, paths[1], answer, label, branch_label, funnel_label)
        frame, door, hinge, angle = door_world()
        book = textbook()
        halo = book_halo()
        question = predict_question()
        self.add(workbench(), old)

        self.at("even with both tools")
        self.play(FadeOut(old), run_time=0.53)
        self.play(FadeIn(frame[0]), FadeIn(frame[1]), run_time=0.92)
        self.at("habit can block you")
        self.play(FadeIn(door), FadeIn(hinge), Create(frame[2]), run_time=1.34)
        self.at("a classroom door")
        self.play(angle.animate.set_value(CLOSED), run_time=2.03)
        self.at("no rubber wedge")
        self.play(angle.animate.set_value(OPEN), run_time=1.61)
        self.at("a heavy textbook")
        self.play(FadeIn(book, shift=LEFT * 0.34), run_time=0.72)
        self.play(angle.animate.set_value(CLOSED), run_time=1.83)
        self.at("if you think of textbooks")
        self.play(Create(halo), run_time=0.95)
        self.at("will you grab it")
        self.play(AnimationGroup(
            FadeIn(question.question, run_time=0.70), FadeIn(question.chips, run_time=0.70),
            angle.animate(rate_func=linear, run_time=3.33).set_value(OPEN),
        ))
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        frame, door, hinge, _ = door_world()
        self.add(workbench(), frame, door.clear_updaters(), hinge, textbook(), book_halo(), predict_question())
        self.wait(4.5)


def book_roles():
    at = BOOK_HOME + RIGHT * 0.12
    reading = boxed_label("for reading", CORAL, size=30, box=(2.76, 0.70), pad=0.15).move_to(at)
    weight = boxed_label("heavy weight", GREEN, size=29, box=(2.76, 0.70), pad=0.15).move_to(at)
    return reading, weight


class S09FunctionalFixedness(SpokenScene):
    def construct(self):
        frame, door, hinge, angle = door_world()
        book = textbook()
        halo = book_halo()
        question = predict_question()
        reading, weight = book_roles()
        keep_looking = boxed_label("Keep looking", CORAL, size=28, pad=0.22, fill_opacity=0.27)
        keep_looking.move_to(question.chips[1])
        fixedness = heading("functional fixedness", CORAL, x=3.55, y=1.61, size=32)
        branch = VGroup(
            flow_arrow(point(3.43, 0.08), point(2.19, 1.06), GREEN),
            flow_arrow(point(3.43, 0.08), point(4.73, 1.06), GREEN),
            flow_arrow(point(3.43, 0.08), point(5.56, 0.27), GREEN),
        )
        self.add(workbench(), frame, door, hinge, book, halo, question.question, *question.chips)

        self.at("you might keep hunting")
        self.play(swap(question.chips[1], keep_looking, run_time=0.66),
                  angle.animate(rate_func=linear).set_value(CLOSED), run_time=1.75)
        self.at("that mental block")
        self.play(FadeOut(question.question), FadeOut(question.chips[0]), FadeOut(keep_looking),
                  halo.animate.set_stroke(CORAL, width=6, opacity=1), run_time=0.79)
        self.at("functional fixedness")
        self.play(FadeIn(fixedness), run_time=1.0)
        self.at("only in its usual role")
        self.play(angle.animate.set_value(OPEN), run_time=1.68)
        self.at("habit tags the textbook")
        self.play(FadeIn(reading, shift=DOWN * 0.12), run_time=0.79)
        self.at("hiding its use")
        self.play(angle.animate.set_value(CLOSED), run_time=1.72)
        self.at("divergent thinking")
        self.play(FadeOut(fixedness), run_time=0.36)
        self.play(LaggedStart(*(GrowArrow(arrow) for arrow in branch), lag_ratio=0.32), run_time=0.83)
        self.at("break that block")
        self.play(FadeOut(halo, scale=1.08), swap(reading, weight, run_time=0.68), run_time=0.69)
        self.at("branching toward other uses")
        self.play(FadeOut(branch), angle.animate.set_value(OPEN),
                  Transform(frame[2], door_swing_arc(PROPPED)), run_time=0.59)
        self.play(book.animate.move_to(BOOK_STOP), weight.animate.move_to(BOOK_STOP + RIGHT * 0.12), run_time=0.82)
        self.play(angle.animate.set_value(PROPPED), run_time=0.46)
        self.finish()


def handoff_scale():
    stand = panel(0.25, 4.70, point(-1.49, -0.12), color=BLUE, fill="#4E7A91", radius=0.06)
    foot = panel(3.15, 0.17, point(-1.49, -2.45), color=BLUE, fill="#4E7A91", radius=0.07)
    support = VGroup(stand, foot).set_z_index(-1)
    bar = panel(8.10, 0.22, point(-1.49, 2.31), color=BLUE, fill="#4E7A91", radius=0.08)
    sides = VGroup(*(Line(point(x, 2.19), point(x, 1.60), color=BLUE, stroke_width=6) for x in (-3.61, 0.63)))
    return support, bar, sides


class S10ReturnHandoff(SpokenScene):
    def construct(self):
        frame, door, hinge, _ = door_world(PROPPED, swing_start=PROPPED)
        book = textbook(BOOK_STOP)
        _, weight = book_roles()
        weight.move_to(BOOK_STOP + RIGHT * 0.12)
        door.clear_updaters()
        old = VGroup(frame, door, hinge, book, weight)
        left, right = yogurt_pair()
        cups = VGroup(*(VGroup(*cup) for cup in (left, right)))
        fast, fast_level = signal_bar("fast", AMBER, 1.27, 0.25)
        slow, slow_level = signal_bar("slow", BLUE, -0.37, 0.25)
        support, bar, sides = handoff_scale()
        bench = workbench()
        bench[0].set_z_index(-2)
        self.add(bench, old)

        self.at("back at the grocery cooler")
        self.play(FadeOut(old), run_time=0.46)
        self.play(FadeIn(cups, shift=UP * 0.24), run_time=1.24)
        self.at("quick habits and shortcuts")
        self.play(FadeIn(fast), run_time=0.73)
        self.play(fast_level.animate.set_value(0.54), run_time=1.62)
        self.at("they let you act fast")
        self.play(fast_level.animate.set_value(0.82),
                  left[0][0].animate.set_fill("#6B9B62"), run_time=2.12)
        self.at("slowing down")
        self.play(FadeIn(slow), run_time=0.57)
        self.play(slow_level.animate.set_value(0.72), left[0][0].animate.set_fill(CUP), run_time=1.59)
        self.at("wording traps")
        self.play(left[1].animate.set_stroke(GREEN, width=5), right[1].animate.set_stroke(CORAL, width=5),
                  right[0][0].animate.set_fill("#985E62"), run_time=1.42)
        self.at("bend risk judgment")
        self.play(GrowFromCenter(support), GrowFromCenter(bar), run_time=1.16)
        self.play(Create(sides), run_time=0.91)
        self.finish()


class S11End(EndCard):
    LINE = "Fast shortcuts save time, and slow checks can catch predictable errors."
