"""How Many Species Is It Worth? — a count-based diversity lesson.

Colour map from the first film: species 1 teal, 2 gold, 3 violet, 4 coral.
Navy columns are equivalent equally common species. Grey is the storm.
"""
import random

from bp_parts import *
from bp_style import EndCard

CREAM = "#FAF5E7"
PAPER = "#D8DCD1"
FOCUS = "#C7D4F2"
INK = "#232A36"
EDGE = "#647067"
NAVY_INK = "#273D97"
VIOLET = "#A78BFA"
CORAL = "#FF7F6B"
NAVY = "#5B7CFA"
STORM = "#6B7385"
RUST = "#963C38"
SPECIES = (TEAL, GOLD, VIOLET, CORAL)
SWAPPED = (VIOLET, CORAL, TEAL, GOLD)
COUNTS_A = (25, 25, 25, 25)
COUNTS_B = (40, 40, 10, 10)
SURVIVORS = tuple(n // 10 for n in COUNTS_B)
LX, RX = -4.02, 4.02
ROW_BOTTOM = 0.98
ROW_HEIGHT = 0.98
QUESTION = "Predict: up, down or unchanged?"
QUESTION_STYLE = {"y": -3.43, "size": 34, "color": NAVY_INK}


def hill(counts, q):
    """Compute the effective number from the lesson's Hill-number equations."""
    p = np.asarray(counts, dtype=float)
    p = p[p > 0] / p.sum()
    if abs(q - 1) < 1e-6:
        return float(np.exp(-np.sum(p * np.log(p))))
    return float(np.sum(p ** q) ** (1 / (1 - q)))


ORDER_ONE = hill(COUNTS_B, 1)


def cream_ground(scene):
    config.background_color = CREAM
    scene.camera.background_color = CREAM


def label(text, x=0, y=0, size=32, color=INK, **kwargs):
    return T(text, size, color, **kwargs).move_to([x, y, 0])


def takeaway(text, size=32):
    return caption(text, size=size, color=INK, y=-3.43).set_x(0)


def panels():
    panel = TwoPanel("Plot A", "Plot B", colors=(INK, INK), top=2.91, bottom=-2.96,
                     gap=2.94, width=13.14, size=35)
    for frame in (panel.left_frame, panel.right_frame):
        frame.set_fill(PAPER, opacity=1).set_stroke(EDGE, width=2.5).set_z_index(-2)
    return panel


def grid(cx, counts, seed, colors=SPECIES, survivors_only=False):
    """Lay out the same census each time, with fixed storm-survivor positions."""
    ranks = [rank for rank, count in enumerate(counts) for _ in range(count)]
    random.Random(seed).shuffle(ranks)
    keep = set()
    for rank, n in enumerate(SURVIVORS):
        slots = [i for i, color_rank in enumerate(ranks) if color_rank == rank]
        keep.update(slots[int((j + 0.5) * len(slots) / n)] for j in range(n))
    dots = VGroup()
    for i, rank in enumerate(ranks):
        if survivors_only and i not in keep:
            continue
        row, col = divmod(i, 10)
        dot = Dot([cx + (col - 4.5) * 0.344, -0.87 + (4.5 - row) * 0.344, 0],
                  radius=0.116, color=colors[rank], stroke_color=INK,
                  stroke_width=0.9, stroke_opacity=0.65)
        dot.rank, dot.survives = rank, i in keep
        dots.add(dot)
    return dots


def census_a():
    return grid(LX, COUNTS_A, 3)


def census_b(colors=SPECIES, survivors_only=False):
    return grid(RX, COUNTS_B, 7, colors, survivors_only)


def representatives(dots):
    return VGroup(*(next(dot for dot in dots if dot.rank == rank) for rank in range(4)))


def representative_spot(cx, rank):
    return np.array([cx + (rank - 1.5) * 0.69, 1.41, 0])


def lift_dots(dots, cx):
    return [dot.animate.move_to(representative_spot(cx, dot.rank)).scale(1.42)
            for dot in representatives(dots)]


def tally_trays():
    return VGroup(*(RoundedRectangle(width=2.92, height=0.67, corner_radius=0.17,
                                      stroke_color=EDGE, stroke_width=1.2,
                                      fill_color=CREAM, fill_opacity=1)
                    .move_to([cx, 1.41, 0]).set_z_index(-1) for cx in (LX, RX)))


def abundance(cx, counts, colors=SPECIES, rare_opacity=1):
    """Build the common relative-abundance axes and the bars from a census."""
    axes = Plot(box=(cx - 2.16, cx + 2.16, -2.44, 0.40), xr=(-0.65, 3.65), yr=(0, 0.45),
                color=EDGE)
    bars, values = VGroup(), VGroup()
    for i, count in enumerate(counts):
        share = count / sum(counts)
        floor, top = axes.pt(i, 0), axes.pt(i, share)
        bar = Rectangle(width=0.72, height=top[1] - floor[1], stroke_color=INK, stroke_width=1.3,
                        fill_color=colors[i], fill_opacity=1 if i < 2 else rare_opacity)
        bars.add(bar.move_to((floor + top) / 2))
        values.add(T(f"{share:g}", 29, INK).next_to(bar, UP, buff=0.16))
    return VGroup(axes, bars, values)


def chart_a():
    return abundance(LX, COUNTS_A)


def chart_b(colors=SPECIES, rare_opacity=1, counts=COUNTS_B):
    return abundance(RX, counts, colors, rare_opacity)


def dots_to_bars(scene, dots, chart, seconds):
    axes, bars, values = chart
    by_rank = [VGroup(*(d for d in dots if d.rank == i)) for i in range(4)]
    morphs = [Transform(group, bar) for group, bar in zip(by_rank, bars)]
    scene.remove(dots)
    scene.add(*by_rank)
    scene.play(Create(axes), *morphs, run_time=seconds)
    scene.remove(*by_rank)
    scene.add(bars)
    scene.play(FadeIn(values), run_time=0.38)
    scene.remove(axes, bars, values)
    scene.add(chart)


def column_outline(cx, i):
    x = cx - 0.67 + (i - 1.5) * 0.64
    return Rectangle(width=0.50, height=ROW_HEIGHT, color=NAVY_INK, stroke_width=2.2,
                     fill_opacity=0).move_to([x, ROW_BOTTOM + ROW_HEIGHT / 2, 0])


def equal_row(cx, value):
    """Fill a fraction of the last equal column directly from the numeric value."""
    columns = VGroup()
    for i in range(4):
        box = column_outline(cx, i)
        fraction = min(max(value - i, 0), 1)
        columns.add(box)
        if fraction > 0:
            fill = Rectangle(width=0.47, height=(ROW_HEIGHT - 0.035) * fraction,
                             stroke_width=0, fill_color=NAVY, fill_opacity=1)
            fill.move_to(box.get_bottom() + UP * (0.0175 + fill.height / 2))
            columns.add(fill)
    return columns


def live_row(cx, value):
    return always_redraw(lambda: equal_row(cx, value.get_value()))


def row_value(cx, value):
    return counter("{:.2f}", value, [cx + 1.40, 1.47, 0], size=36, color=NAVY_INK)


def value_at_order(counts, order):
    return ValueTracker(hill(counts, order))


def order_dial(q):
    gauge = dial(q, center=[0, 0.81, 0], radius=1.10, color=NAVY_INK)
    gauge.remove(gauge[3])
    gauge[0].set_stroke(EDGE, width=7)
    gauge[2].add_updater(lambda needle: needle.set_stroke(INK, width=4))
    ticks = VGroup(label("0", -1.04, 0.38, 28), label("1", 0, 2.29, 28),
                   label("2", 1.04, 0.38, 28), label("Order q", 0, -0.15, 30))
    return VGroup(gauge, ticks)


def compare_orders(scene, q, b_value, b_chart, target, seconds):
    """One control drives the needle, the effective row, and the rare-bar emphasis."""
    def update(_, alpha):
        order = 2 * q.get_value()
        b_value.set_value(hill(COUNTS_B, order))
        for bar in b_chart[1][2:]:
            bar.set_fill(opacity=1 - 0.27 * order)
    driver = VMobject()
    scene.play(q.animate.set_value(target / 2), UpdateFromAlphaFunc(driver, update),
               run_time=seconds, rate_func=linear)
    b_value.set_value(hill(COUNTS_B, target))
    for bar in b_chart[1][2:]:
        bar.set_fill(opacity=1 - 0.27 * target)
    scene.remove(driver)


def schematic_balance(value):
    """The beam levels at the computed order-one match."""
    pivot = np.array([LX, 0.13, 0])
    angle = 0.36 * np.clip(1 - value / ORDER_ONE, 0, 1)
    arm = 1.69 * np.array([np.cos(angle), -np.sin(angle), 0])
    left, right = pivot - arm, pivot + arm
    stand = Polygon(pivot, pivot + [-0.61, -1.70, 0], pivot + [0.61, -1.70, 0],
                    stroke_color=INK, stroke_width=3, fill_color=EDGE, fill_opacity=0.25)
    beam = Line(left, right, stroke_color=INK, stroke_width=7)
    pans = VGroup()
    pan_drop = DOWN * 0.82
    for end in (left, right):
        bottom = end + pan_drop
        pans.add(Line(end, bottom + LEFT * 0.58, color=EDGE, stroke_width=3),
                 Line(end, bottom + RIGHT * 0.58, color=EDGE, stroke_width=3),
                 Line(bottom + LEFT * 0.60, bottom + RIGHT * 0.60, color=INK, stroke_width=6))
    for i, (count, color) in enumerate(zip(COUNTS_B, SPECIES)):
        offset = pan_drop + RIGHT * ((i - 1.5) * 0.14)
        height = 0.36 * count / max(COUNTS_B)
        pans.add(Rectangle(width=0.11, height=height, stroke_width=0,
                           fill_color=color, fill_opacity=1).move_to(right + offset + UP * height / 2))
        fraction = np.clip(value - i, 0, 1)
        if fraction > 0:
            height = 0.34 * fraction
            pans.add(Rectangle(width=0.11, height=height, stroke_width=0,
                               fill_color=NAVY, fill_opacity=1).move_to(left + offset + UP * height / 2))
    return VGroup(stand, beam, pans, Dot(pivot, radius=0.10, color=NAVY_INK))


def balance_definition():
    return label("Equally common species\nwith the same score", LX, -2.27, 29)


def storm_cloud():
    lobes = [(-0.76, 0.03, 0.33), (-0.33, 0.18, 0.53), (0.28, 0.28, 0.58),
             (0.81, 0.04, 0.40), (0.12, -0.13, 0.45)]
    return VGroup(*(Circle(radius=r, stroke_width=0, fill_color=STORM, fill_opacity=1)
                    .move_to([x, y, 0]) for x, y, r in lobes))


def storm_tally():
    return label("Same share killed\nin every species", LX, 1.36, 31)


def population_line():
    return VGroup(M(str(sum(COUNTS_B)), 58, INK),
                  Arrow(LEFT * 0.47, RIGHT * 0.47, buff=0, color=EDGE, stroke_width=6),
                  M(str(sum(SURVIVORS)), 58, INK)).arrange(RIGHT, buff=0.23).move_to([LX, 0.10, 0])


def storm_context():
    panel = panels()
    return VGroup(panel.left_frame, panel.right_frame, panel.right_head,
                  label("Storm", LX, 2.46, 35))


def predict_backdrop():
    return VGroup(storm_context(), census_b(SWAPPED, survivors_only=True),
                  equal_row(RX, 0), label("?", RX + 1.40, 1.47, 49, NAVY_INK),
                  storm_tally(), population_line())


class S00Title(TitleCard):
    LESSON = "Diversity, Disturbance and Succession"
    TITLE = "How Many Species Is It Worth?"

    def construct(self):
        cream_ground(self)
        lesson = label(self.LESSON, y=2.44, size=32)
        title = label(self.TITLE, y=1.30, size=57, font=TITLE_FONT)
        fit(title, max_w=12.2)
        previews = VGroup(census_a(), census_b()).arrange(RIGHT, buff=1.3)
        previews.scale(0.62).move_to([0, -1.22, 0])
        self.play(FadeIn(previews[0]), FadeIn(previews[1]), run_time=0.55)
        self.play(FadeIn(lesson), FadeIn(title, shift=UP * 0.13), run_time=0.79)
        self.finish()


class S01Question(SpokenScene):
    def construct(self):
        cream_ground(self)
        p = panels()
        a, b = census_a(), census_b()
        self.add(p.left_frame, p.right_frame)
        self.at("two plots")
        self.play(LaggedStart(FadeIn(a), FadeIn(b), lag_ratio=0.30), run_time=1.45)
        self.play(FadeIn(p.left_head), FadeIn(p.right_head), run_time=0.55)
        self.at("a hundred individuals")
        counts = takeaway("100 individuals in each plot")
        self.play(FadeIn(counts), run_time=0.62)
        self.at("can one be")
        question = label("?", y=-0.63, size=75, color=NAVY_INK)
        self.play(FadeIn(question, shift=UP * 0.20),
                  p.left_frame.animate.set_fill(FOCUS), run_time=0.86)
        self.play(p.left_frame.animate.set_fill(PAPER), p.right_frame.animate.set_fill(FOCUS),
                  run_time=0.95)
        self.at("count the species")
        tallies = VGroup(label("Species: 4", LX, -3.43), label("Species: 4", RX, -3.43))
        tie = label("=", y=-3.43, size=43, color=NAVY_INK)
        self.play(swap(counts, tallies, 0.85), p.right_frame.animate.set_fill(PAPER))
        self.play(FadeIn(tie), run_time=0.42)
        self.at("look at the dots")
        common_b = [dot for dot in b if dot.rank < 2]
        self.play(p.right_frame.animate.set_fill(FOCUS),
                  LaggedStart(*(dot.animate.set_stroke(INK, width=2.2, opacity=1)
                                for dot in common_b), lag_ratio=0.022), run_time=1.95)
        self.finish()


class S02Richness(SpokenScene):
    def construct(self):
        cream_ground(self)
        p = panels()
        p.right_frame.set_fill(FOCUS)
        a, b = census_a(), census_b()
        for dot in b:
            if dot.rank < 2:
                dot.set_stroke(INK, width=2.2, opacity=1)
        old = VGroup(label("Species: 4", LX, -3.43), label("Species: 4", RX, -3.43))
        tie = label("=", y=-3.43, size=43, color=NAVY_INK)
        question = label("?", y=-0.63, size=75, color=NAVY_INK)
        self.add(p, a, b, old, tie, question)
        self.at("richness is the")
        self.play(FadeOut(question), p.right_frame.animate.set_fill(PAPER),
                  *lift_dots(a, LX), *lift_dots(b, RX), run_time=2.2)
        self.at("both plots have")
        richness = VGroup(label("Richness S = 4", LX, -3.43), label("Richness S = 4", RX, -3.43))
        counted = set(representatives(a)) | set(representatives(b))
        background_dots = [dot for dot in (*a, *b) if dot not in counted]
        self.play(swap(old, richness, 0.95),
                  *(dot.animate.set_opacity(0.40) for dot in background_dots), run_time=1.04)
        self.at("richness counts every")
        self.play(FadeIn(tally_trays()), run_time=0.63)
        for da, db in zip(representatives(a), representatives(b)):
            self.play(Indicate(da, color=da.get_fill_color(), scale_factor=1.25),
                      Indicate(db, color=db.get_fill_color(), scale_factor=1.25), run_time=0.38)
        self.at("however rare it is")
        rare = representatives(b)[2:]
        self.play(p.right_frame.animate.set_fill(FOCUS),
                  *(Indicate(dot, color=dot.get_fill_color(), scale_factor=1.35) for dot in rare),
                  run_time=1.22)
        self.at("ignores abundance entirely")
        self.play(p.right_frame.animate.set_fill(PAPER),
                  *(dot.animate.set_opacity(1).set_stroke(INK, width=0.9, opacity=0.65)
                    for dot in (*a, *b)), run_time=0.90)
        self.finish()


class S03Shares(SpokenScene):
    def construct(self):
        cream_ground(self)
        p = panels()
        a, b = census_a(), census_b()
        for dots, cx in ((a, LX), (b, RX)):
            for dot in representatives(dots):
                dot.move_to(representative_spot(cx, dot.rank)).scale(1.42)
        richness = VGroup(label("Richness S = 4", LX, -3.43), label("Richness S = 4", RX, -3.43),
                          label("=", y=-3.43, size=43, color=NAVY_INK))
        trays = tally_trays()
        ac, bc = chart_a(), chart_b()
        self.add(p, trays, a, b, richness)
        self.at("diversity also asks")
        self.play(FadeOut(richness), FadeOut(trays), run_time=0.48)
        dots_to_bars(self, a, ac, 2.75)
        self.at("in plot a")
        self.play(FadeIn(takeaway("Share of individuals")), run_time=0.47)
        for bar in ac[1]:
            self.play(bar.animate.set_stroke(INK, width=3.6), run_time=0.36)
        self.play(ac[1].animate.set_stroke(INK, width=1.3), run_time=0.58)
        self.at("in plot b")
        dots_to_bars(self, b, bc, 1.78)
        self.at("most of the individuals")
        self.play(bc[1][:2].animate.set_stroke(INK, width=3.6), run_time=0.78)
        self.at("two are rare")
        self.play(bc[1][:2].animate.set_stroke(INK, width=1.3),
                  bc[1][2:].animate.set_stroke(INK, width=3.6), run_time=0.50)
        self.finish()


class S04Effective(SpokenScene):
    def construct(self):
        cream_ground(self)
        p = panels()
        ac, bc = chart_a(), chart_b()
        bc[1][2:].set_stroke(INK, width=3.6)
        share = takeaway("Share of individuals")
        n = ValueTracker(0)
        balance = always_redraw(lambda: schematic_balance(n.get_value()))
        balance_head = label("Schematic balance", LX, 2.46, 35)
        self.add(p, ac, bc, share)
        self.at("here is a way")
        self.play(FadeOut(ac), FadeOut(share), FadeOut(p.left_head),
                  bc[1][2:].animate.set_stroke(INK, width=1.3), run_time=0.86)
        self.play(FadeIn(balance), run_time=0.85)
        self.play(FadeIn(balance_head), run_time=0.58)
        self.at("imagine a community")
        row = live_row(RX, n)
        self.add(row)
        for n_columns in (1, 2, 3):
            self.play(n.animate.set_value(n_columns), run_time=1.12)
        self.at("how many such species")
        self.play(n.animate.set_value(ORDER_ONE), run_time=2.27)
        self.play(p.left_frame.animate.set_fill(FOCUS), run_time=0.72)
        self.at("that count is")
        self.play(FadeIn(takeaway("Effective number of species"), shift=UP * 0.12),
                  FadeIn(balance_definition()),
                  run_time=0.85)
        self.finish()


class S05Equal(SpokenScene):
    def construct(self):
        cream_ground(self)
        p = panels()
        p.left_frame.set_fill(FOCUS)
        ac, bc = chart_a(), chart_b()
        cap = takeaway("Effective number of species")
        left_balance = VGroup(schematic_balance(ORDER_ONE), label("Schematic balance", LX, 2.46, 35),
                              balance_definition())
        a, b = ValueTracker(0), ValueTracker(ORDER_ONE)
        row_a, row_b = live_row(LX, a), live_row(RX, b)
        self.add(p.left_frame, p.right_frame, p.right_head, left_balance, bc, row_b, cap)
        self.at("for plot a")
        self.play(FadeOut(left_balance), p.left_frame.animate.set_fill(PAPER), run_time=0.44)
        self.play(FadeIn(ac), FadeIn(p.left_head), run_time=0.60)
        self.add(row_a)
        self.play(a.animate.set_value(hill(COUNTS_A, 1)), run_time=1.16)
        self.at("same as its richness")
        self.play(FadeIn(row_value(LX, a)), run_time=0.66)
        self.at("for plot b")
        computed = takeaway("Order 1 · computed")
        self.play(swap(cap, computed, 0.92))
        self.at("fewer than 4")
        self.play(FadeIn(row_value(RX, b)), run_time=0.65)
        self.at("because two species")
        self.play(LaggedStart(*(bar.animate.set_stroke(INK, width=5) for bar in bc[1][:2]),
                              lag_ratio=0.45), run_time=1.15)
        self.play(bc[1][:2].animate.set_stroke(INK, width=1.3), run_time=0.74)
        self.finish()


class S06Order(SpokenScene):
    def construct(self):
        cream_ground(self)
        p = panels()
        ac, bc = chart_a(), chart_b()
        a, b = value_at_order(COUNTS_A, 1), value_at_order(COUNTS_B, 1)
        q = ValueTracker(0.5)
        cap = takeaway("Order 1 · computed")
        self.add(p, ac, bc, live_row(LX, a), live_row(RX, b), row_value(LX, a), row_value(RX, b), cap)
        self.at("the measure has")
        self.play(FadeOut(cap), FadeIn(order_dial(q)), run_time=1.62)
        self.at("at order zero", lead=0.65)
        compare_orders(self, q, b, bc, 0, 1.06)
        cap = takeaway("Order 0 = richness S")
        self.play(FadeIn(cap), run_time=0.58)
        self.at("however rare")
        self.play(bc[1][2:].animate.set_stroke(INK, width=4.8),
                  *(bar.animate.set_fill(opacity=0.42) for bar in bc[1][:2]), run_time=1.20)
        self.at("as the order rises")
        self.play(FadeOut(cap), bc[1][2:].animate.set_stroke(INK, width=1.3), run_time=0.76)
        self.at("common species count")
        self.play(*(bar.animate.set_fill(opacity=1).set_stroke(INK, width=5)
                    for bar in bc[1][:2]), run_time=1.26)
        self.at("rare ones for less")
        self.play(bc[1][:2].animate.set_stroke(INK, width=1.3),
                  *(bar.animate.set_fill(opacity=0.56) for bar in bc[1][2:]), run_time=0.69)
        self.play(*(bar.animate.set_fill(opacity=1) for bar in bc[1][2:]), run_time=0.70)
        self.finish()


class S07Dial(SpokenScene):
    def construct(self):
        cream_ground(self)
        p = panels()
        ac, bc = chart_a(), chart_b()
        a, b = value_at_order(COUNTS_A, 0), value_at_order(COUNTS_B, 0)
        q = ValueTracker(0)
        self.add(p, ac, bc, order_dial(q), live_row(LX, a), live_row(RX, b),
                 row_value(LX, a), row_value(RX, b))
        self.at("turn the dial")
        cap = takeaway("Order 0 · computed")
        self.play(FadeIn(cap), run_time=0.37)
        self.at("its row of equal")
        self.play(FadeOut(cap), run_time=0.26)
        compare_orders(self, q, b, bc, 1, 1.90)
        self.at("step by step")
        q1 = takeaway("Order 1 · computed")
        self.play(FadeIn(q1), run_time=0.33)
        self.at("rare species count", lead=0.05)
        self.play(FadeOut(q1), run_time=0.27)
        compare_orders(self, q, b, bc, 2, 1.70)
        q2 = takeaway("Order 2 · computed")
        self.play(FadeIn(q2), run_time=0.52)
        self.at("plot a does")
        self.play(p.left_frame.animate.set_fill(FOCUS), ac[1].animate.set_stroke(INK, width=4.4),
                  run_time=1.01)
        self.at("because nothing in")
        self.play(p.left_frame.animate.set_fill(PAPER), ac[1].animate.set_stroke(INK, width=1.3),
                  run_time=1.0)
        self.finish()


def order_stamp():
    return boxed_label("Effective\nnumber\nOrder 2", NAVY_INK, size=29, pad=0.20,
                       fill_opacity=0.10).move_to([0, -1.84, 0])


class S08Name(SpokenScene):
    def construct(self):
        cream_ground(self)
        p = panels()
        ac, bc = chart_a(), chart_b(rare_opacity=0.46)
        q = ValueTracker(1)
        a, b = value_at_order(COUNTS_A, 2), value_at_order(COUNTS_B, 2)
        stamp = order_stamp()
        cap = takeaway("Order 2 · computed")
        self.add(p, ac, bc, order_dial(q), live_row(LX, a), live_row(RX, b),
                 row_value(LX, a), row_value(RX, b), cap)
        self.at("the order you choose")
        self.play(FadeIn(stamp, shift=UP * 0.22), run_time=0.92)
        self.at("changes the number")
        self.play(FadeOut(stamp), FadeOut(cap), run_time=0.71)
        self.at("at order 0")
        compare_orders(self, q, b, bc, 0, 2.39)
        self.at("just the richness")
        zero = takeaway("Order 0 always equals richness S")
        self.play(FadeIn(zero), run_time=0.73)
        self.at("plot b ties")
        tie = label("=", y=-1.54, size=62, color=NAVY_INK)
        self.play(FadeIn(tie), p.left_frame.animate.set_fill(FOCUS),
                  p.right_frame.animate.set_fill(FOCUS), run_time=0.94)
        self.at("above order 0")
        self.play(FadeOut(tie), FadeOut(zero), p.right_frame.animate.set_fill(PAPER), run_time=0.75)
        compare_orders(self, q, b, bc, 2, 2.28)
        self.at("when every species")
        above = takeaway("Above order 0, equals S only when all species are equally common", 28)
        self.play(FadeIn(above), p.left_frame.animate.set_fill(PAPER), run_time=0.80)
        self.at("always say which")
        self.play(FadeIn(stamp, shift=UP * 0.17), run_time=1.10)
        self.finish()


class S09Identity(SpokenScene):
    def construct(self):
        cream_ground(self)
        p = panels()
        ac, bc = chart_a(), chart_b(rare_opacity=0.46)
        q = ValueTracker(1)
        gauge, stamp = order_dial(q), order_stamp()
        a, b = value_at_order(COUNTS_A, 2), value_at_order(COUNTS_B, 2)
        above = takeaway("Above order 0, equals S only when all species are equally common", 28)
        dots = census_b()
        self.add(p, ac, bc, gauge, equal_row(LX, a.get_value()), equal_row(RX, b.get_value()),
                 row_value(LX, a), row_value(RX, b), stamp, above)
        self.at("now swap")
        self.play(FadeOut(above), FadeOut(bc), run_time=0.62)
        self.play(FadeIn(dots), run_time=0.75)
        self.at("the rare species become")
        self.play(LaggedStart(*(dot.animate.set_fill(SWAPPED[dot.rank]) for dot in dots),
                              lag_ratio=0.022), run_time=2.34)
        self.at("nothing changes")
        same = takeaway("Same counts · same effective number")
        self.play(FadeIn(same), run_time=0.72)
        self.at("these indices use")
        blind = takeaway("Count-based indices are blind to identity")
        self.play(swap(same, blind, 0.88))
        self.at("never names")
        self.play(LaggedStart(*(dots_slice.animate.set_stroke(INK, width=2.5, opacity=1)
                               for dots_slice in (dots[:34], dots[34:67], dots[67:])),
                              lag_ratio=0.36), run_time=1.90)
        self.at("which species are present")
        self.play(dots.animate.set_stroke(INK, width=0.9, opacity=0.65), run_time=0.93)
        self.finish()


class S10Predict(SpokenScene):
    def construct(self):
        cream_ground(self)
        context = storm_context()
        dots = census_b(SWAPPED)
        row = equal_row(RX, hill(COUNTS_B, 2))
        value = M(f"{hill(COUNTS_B, 2):.2f}", 36, NAVY_INK).move_to([RX + 1.40, 1.47, 0])
        tally = storm_tally()
        population = population_line()
        self.add(context, dots, row, value)
        self.at("one last test")
        self.play(FadeIn(population[0]), run_time=0.77)
        self.at("a storm sweeps")
        cloud = storm_cloud().move_to([1.1, -0.27, 0])
        self.play(FadeIn(cloud, shift=RIGHT * 0.25), run_time=0.53)
        self.play(cloud.animate.move_to([RX + 0.48, -0.27, 0]), run_time=1.72, rate_func=linear)
        self.at("kills the same share")
        dying = [dot for dot in dots if not dot.survives]
        self.play(*(dot.animate.set_fill(STORM, opacity=0.57).set_stroke(STORM, opacity=0.5)
                    for dot in dying),
                  cloud.animate.shift(RIGHT * 0.68).set_opacity(0), run_time=1.38)
        self.remove(cloud)
        self.play(FadeIn(tally), run_time=0.65)
        self.at("most individuals die")
        self.play(LaggedStart(*(dot.animate.set_opacity(0) for dot in dying), lag_ratio=0.023),
                  run_time=1.31)
        self.remove(dots)
        self.add(census_b(SWAPPED, survivors_only=True))
        self.play(FadeIn(population[1]), FadeIn(population[2]), run_time=0.51)
        self.at("what happens to")
        mark = label("?", RX + 1.40, 1.47, 49, NAVY_INK)
        fills = [column for column in row if column.get_fill_opacity() > 0]
        self.play(swap(value, mark, 0.76), *(fill.animate.set_fill(opacity=0) for fill in fills))
        self.play(FadeIn(question_card(QUESTION, **QUESTION_STYLE)), run_time=0.81)
        self.finish()


class S11Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    RING_AT = (LX, -1.63, 0)

    def backdrop(self):
        return predict_backdrop()

    def setup(self):
        super().setup()
        cream_ground(self)

    def construct(self):
        self.add(self.backdrop(), question_card(self.QUESTION, **self.CARD))
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=1.10, color=NAVY_INK)
        ring[1].add_updater(lambda arc: arc.set_stroke(width=20))
        self.add(ring)
        self.play(run)


def result_readout():
    def rows():
        return [("Order 1", lambda: hill(SURVIVORS, 1), "{:.2f}", NAVY_INK),
                ("Order 2", lambda: hill(SURVIVORS, 2), "{:.2f}", NAVY_INK)]
    readout = Readout(rows(), at=[LX, -1.25, 0], size=30, color=NAVY_INK, pad=0.34)
    readout.box.set_fill(CREAM, opacity=1)
    return readout


class S12Reveal(SpokenScene):
    def construct(self):
        cream_ground(self)
        context, dots, row, mark, tally, population = predict_backdrop()
        question = question_card(QUESTION, **QUESTION_STYLE)
        chart = chart_b(SWAPPED, counts=SURVIVORS)
        value = M(f"{hill(SURVIVORS, 2):.2f}", 36, NAVY_INK).move_to([RX + 1.40, 1.47, 0])
        self.add(context, dots, row, mark, tally, population, question)
        self.at("nothing happens to it")
        filled_row = equal_row(RX, hill(SURVIVORS, 2))
        fills = VGroup(*(column for column in filled_row if column.get_fill_opacity() > 0))
        self.play(swap(mark, value, 0.72), FadeOut(question), FadeIn(fills))
        self.at("the counts drop")
        self.play(FadeOut(tally), population.animate.shift(UP * 1.01), run_time=0.71)
        self.at("every species keeps")
        dots_to_bars(self, dots, chart, 2.18)
        self.play(FadeIn(takeaway("Counts fell. Shares stayed the same.")), run_time=0.55)
        self.at("the effective number stays")
        self.play(FadeIn(result_readout(), shift=UP * 0.13), run_time=1.15)
        self.play(FadeIn(label("Computed", LX, -2.34, 28, NAVY_INK)), run_time=0.58)
        self.finish()


def teaching_arrow(text, y, target, color=INK):
    name = boxed_label(text, color, size=30, pad=0.20, fill_opacity=0.08)
    name.move_to([-4.04, y, 0])
    arrow = Arrow(name.get_right() + RIGHT * 0.23, target, buff=0, color=color,
                  stroke_width=5, max_tip_length_to_length_ratio=0.12)
    return name, arrow


def beaker():
    points = [(-0.36, 0.47), (-0.36, -0.32), (-0.22, -0.49), (0.26, -0.49),
              (0.40, -0.32), (0.40, 0.32), (0.53, 0.47)]
    body = VMobject(stroke_color=NAVY_INK, stroke_width=4).set_points_as_corners(
        [[x, y, 0] for x, y in points])
    liquid = Polygon([-0.30, -0.06, 0], [0.34, -0.06, 0], [0.34, -0.29, 0],
                     [0.23, -0.43, 0], [-0.19, -0.43, 0], [-0.30, -0.29, 0],
                     stroke_width=0, fill_color=TEAL, fill_opacity=1)
    return VGroup(liquid, body)


def boulder():
    return Polygon([-0.67, -0.36, 0], [-0.53, 0.17, 0], [-0.07, 0.48, 0],
                   [0.41, 0.39, 0], [0.66, 0.04, 0], [0.53, -0.36, 0],
                   stroke_color=INK, stroke_width=3, fill_color=STORM, fill_opacity=0.85)


class S13Rule(SpokenScene):
    def construct(self):
        cream_ground(self)
        context = storm_context()
        left_explanation = VGroup(population_line().shift(UP * 1.01), result_readout(),
                                  label("Computed", LX, -2.34, 28, NAVY_INK))
        chart = chart_b(SWAPPED, counts=SURVIVORS)
        summary = takeaway("Counts fell. Shares stayed the same.")
        row = equal_row(RX, hill(SURVIVORS, 2))
        value = row_value(RX, value_at_order(SURVIVORS, 2))
        self.add(context, left_explanation, chart, summary, row, value)
        self.at("so a disturbance")
        self.play(FadeOut(left_explanation), FadeOut(summary), run_time=0.73)
        self.play(FadeOut(context[3]), run_time=0.77)
        self.at("only two ways")
        head = label("What can change?", LX, 2.46, 34)
        self.play(FadeIn(head), run_time=0.72)
        self.at("it can change which")
        who, arrow_who = teaching_arrow("Who is present", 1.28, [2.00, 1.55, 0])
        self.play(GrowArrow(arrow_who), FadeOut(chart), run_time=0.85)
        self.play(FadeIn(who), run_time=0.52)
        self.at("how evenly the individuals")
        even, arrow_even = teaching_arrow("How evenly they\nare shared", -0.11, [2.00, 1.25, 0],
                                          NAVY_INK)
        self.play(GrowArrow(arrow_even), run_time=0.89)
        self.play(FadeIn(even), run_time=0.57)
        self.at("the survivors regrow")
        uniform, arrow_uniform = teaching_arrow("Killing the same\nshare of all", -1.72,
                                                [1.15, 0.30, 0], EDGE)
        stop = Cross(stroke_color=RUST, stroke_width=6).scale(0.23).move_to(arrow_uniform.get_end())
        self.play(GrowArrow(arrow_uniform), FadeIn(uniform), run_time=0.77)
        self.play(Create(stop), run_time=0.55)
        self.at("whether that raises")
        be, rock = beaker().move_to([2.99, -0.61, 0]), boulder().move_to([5.04, -0.61, 0])
        self.play(DrawBorderThenFill(be), run_time=1.12)
        self.play(DrawBorderThenFill(rock), run_time=1.23)
        self.at("a question for experiments")
        self.play(FadeIn(label("Raise or lower?\nTest it.", RX, -1.99, 32)), run_time=0.94)
        self.finish()


class S14End(EndCard):
    LINE = "Diversity is how many equally common species a community is worth."
