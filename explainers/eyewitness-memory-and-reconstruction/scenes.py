"""Why Memories Fail and Shift.

TEAL: stored fragments and firsthand details. GOLD: workbench, attention and
access cues. BLUE: retention and evidence. PURPLE: older traces and expectations.
RED: misleading later details. GREY: skipped details and the camera metaphor.
"""

import os

import numpy as np
from bp_parts import *


PURPLE = "#A888E0"
BENCH = "#3B3328"
SHELF = "#18383D"
DARK = "#15222B"
RECALL = (3.35, 0.43, 0)
BOX = (-0.70, 0.05, 0)
KEY = (-4.32, 0.40, 0)
QUESTION = "Faded or still stored?"


def point(x, y):
    return np.array([x, y, 0.0])


def slab(w, h, at, color, fill, radius=0.16, stroke=2.5):
    return RoundedRectangle(width=w, height=h, corner_radius=radius, stroke_color=color,
                            stroke_width=stroke, fill_color=fill, fill_opacity=1).move_to(at)


def heading(text, color=TEXT):
    return fit_text(text, max_w=10.1, size=40, min_size=32, color=color).move_to([-0.28, 3.12, 0])


def schematic():
    return scope_tag(size=28, color=TEXT)


def workbench():
    """Front elevation of the same bench, with a clear label band above it."""
    legs = VGroup(*[
        slab(0.42, 1.20, point(x, -2.12), GOLD, "#493D28", radius=0.09)
        for x in (-5.27, 5.27)
    ])
    board = slab(12.08, 4.46, point(0, 0.01), "#806735", BENCH, radius=0.23)
    deck = slab(11.66, 0.23, point(0, -2.07), GOLD, "#62502D", radius=0.10)
    return VGroup(legs, board, deck)


def storage_shelf():
    panel = slab(7.46, 3.38, point(1.48, 0.35), "#47777B", SHELF)
    lip = slab(7.28, .15, point(1.48, -1.20), TEAL, "#28555C", radius=0.06)
    return VGroup(panel, lip)


def recall_frame(at=RECALL, w=3.60, h=2.65, color=GOLD):
    return slab(w, h, at, color, DARK)


def fragment(at, color=TEAL, mark="detail", w=1.66, h=1.43):
    tile = slab(w, h, at, color, interpolate_color(ManimColor(DARK), ManimColor(color), 0.26))
    x, y, _ = tile.get_center()
    if mark == "detail":
        glyph = VGroup(*[Line(point(x - 0.42, y + dy), point(x + rx, y + dy),
                               color=color, stroke_width=5).set_cap_style(CapStyleType.ROUND)
                         for dy, rx in ((0.20, 0.42), (-0.02, 0.30), (-0.24, 0.05))])
    elif mark == "ring":
        glyph = Circle(radius=.28, color=color, stroke_width=5).move_to(at)
    else:
        glyph = Polygon(UP * .32, RIGHT * .32, DOWN * .32, LEFT * .32,
                        color=color, stroke_width=5).move_to(at)
    return VGroup(tile, glyph)


def person(x, y, facing, color):
    head = Circle(radius=0.32, color=color, fill_color=color, fill_opacity=1).move_to([x, y + 1.35, 0])
    eye = Dot(point(x + facing * 0.15, y + 1.39), radius=.045, color=BG)
    body = Polygon(point(x - .38, y + .91), point(x + .26, y + .94),
                   point(x + .43, y - .04), point(x - .37, y - .04),
                   stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=.32)
    feet = VGroup(*[Line(point(x + dx, y + .02), point(x + dx * 1.4, y - .94), color=color,
                         stroke_width=8).set_cap_style(CapStyleType.ROUND) for dx in (-.17, .18)])
    return VGroup(feet, body, head, eye)


def spill():
    """Objects from the one hallway event, reused in the later recall frame."""
    bag = slab(1.12, .68, point(-.69, -.50), TEAL, "#215760").rotate(-.31)
    zip_line = Line(point(-1.03, -.40), point(-.39, -.59), color=TEAL, stroke_width=4)
    ring = Ellipse(width=.62, height=.38, color=TEAL, stroke_width=5).move_to([.79, -.83, 0])
    book = slab(.67, .48, point(.35, -.26), TEAL, "#32616C", radius=.07).rotate(.34)
    return VGroup(bag, zip_line, ring, book)


def hallway():
    room = slab(12.05, 5.30, point(0, -.20), "#53717F", "#283640", radius=.23)
    floor = Polygon(point(-5.91, -2.74), point(5.91, -2.74), point(2.52, -.09), point(-2.52, -.09),
                    stroke_color="#556B77", fill_color="#3D505C", fill_opacity=1)
    doors = VGroup(*[slab(1.22, 2.36, point(x, .60), "#6B8691", "#354B58") for x in (-4.85, 4.85)])
    rear = slab(2.77, 1.91, point(0, .84), "#657D89", "#23343F")
    overhead = Line(point(-1.24, 2.01), point(1.24, 2.01), color=TEXT, stroke_width=5)
    witnesses = VGroup(person(-3.55, -.65, 1, "#BFD1DC"), person(3.55, -.65, -1, "#BFD1DC"))
    items = spill().scale(1.62).move_to([0, -1.62, 0])
    return VGroup(room, rear, doors, floor, overhead), witnesses, items


def camera_icon(at, scale=1):
    body = slab(2.44, 1.58, point(-.28, 0), GREY, "#38424E")
    lens = Polygon(point(.96, .33), point(1.74, .79), point(1.74, -.79), point(.96, -.33),
                   color=GREY, stroke_width=5, fill_color="#38424E", fill_opacity=1)
    details = VGroup(Circle(radius=.32, color=GREY, stroke_width=5).move_to([-.44, 0, 0]),
                     Line(point(-1.04, .51), point(-.68, .51), stroke_width=5, color=GREY))
    camera = VGroup(body, lens, details)
    slash = Line(camera.get_corner(DL) + .13 * DL, camera.get_corner(UR) + .13 * UR,
                 color=TEXT, stroke_width=7).set_cap_style(CapStyleType.ROUND)
    return VGroup(camera, slash).scale(scale).move_to(at)


def title_bench():
    bench = workbench()
    tiles = VGroup(fragment(point(-3.8, -0.56), mark="diamond"),
                   fragment(point(-1.9, -0.86), mark="ring"),
                   fragment(point(0, -0.65)))
    return bench, tiles


class S00Hook(SpokenScene):
    def construct(self):
        room, witnesses, items = hallway()
        self.at("two classmates")
        self.add(room, witnesses, items[0], items[1])
        self.play(FadeIn(VGroup(items[2], items[3]), shift=DOWN * .70), run_time=1.9)
        self.at("why will they")
        question = heading("Why do memories differ?")
        self.play(FadeIn(question), run_time=.55)
        self.at("one week later")
        left = fragment(point(-1.86, 1.18), mark="ring", w=2.31, h=1.69)
        right = fragment(point(1.86, 1.18), mark="diamond", w=2.31, h=1.69)
        for recollection in (left, right):
            recollection[0].set_fill("#11262D", opacity=1)
            recollection[1].scale(1.52).set_fill(TEAL, opacity=.65)
        two_details = VGroup(left, right)
        self.play(FadeIn(left, shift=UP * .32), run_time=1.03)
        self.at("both swear to different")
        self.play(FadeIn(right, shift=UP * .32), run_time=1.43)
        self.at("in a united states survey")
        icon = camera_icon(point(0, .03), 1.55)
        bench, tiles = title_bench()
        self.play(ReplacementTransform(room, bench), FadeOut(witnesses), FadeOut(items),
                  FadeOut(two_details), FadeOut(question), FadeIn(icon[0]), run_time=1.65)
        adults = T("63% of adults", size=44, weight=BOLD).move_to([-3.36, 1.63, 0])
        self.at("63 % of adults")
        self.play(FadeIn(adults), run_time=.55)
        self.at("like a video camera")
        self.play(Indicate(icon[0], color=GREY, scale_factor=1.045), run_time=1.4)
        self.at("zero of 16")
        experts = T("0 of 16 experts", size=40, weight=BOLD).move_to([3.79, 1.74, 0])
        self.play(Create(icon[1]), FadeIn(experts), run_time=.45)
        self.at("agreed", lead=-.42)
        self.play(ReplacementTransform(icon, tiles), FadeOut(adults), FadeOut(experts),
                  FadeIn(schematic()), run_time=.75)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Why Memories Fail and Shift"
    LESSON = "Forgetting, Reconstruction and Eyewitness Memory"

    def construct(self):
        bench, tiles = title_bench()
        self.add(bench, tiles, schematic())
        title = fit_text(self.TITLE, max_w=10.8, size=55, min_size=44, font=TITLE_FONT).move_to([0, 1.27, 0])
        rule = Line(point(-1.35, .64), point(1.35, .64), color=GOLD, stroke_width=4)
        self.play(FadeIn(title), GrowFromCenter(rule), run_time=7 / 15)
        self.wait(17 / 15)
        self.play(FadeOut(title), FadeOut(rule), run_time=6 / 15)


def attention_gate():
    upright = Arc(radius=.95, start_angle=-PI / 2, angle=PI, arc_center=point(-3.75, .35),
                  color=GOLD, stroke_width=15)
    return VGroup(upright, upright.copy().shift(LEFT * .29).set_stroke(GOLD, 5, opacity=.58))


class S02Encoding(SpokenScene):
    def construct(self):
        bench, fragments = title_bench()
        shelf = storage_shelf()
        gate = attention_gate()
        kept = fragment(point(-4.82, .68), GOLD, mark="diamond", w=1.23, h=1.10)
        skipped = fragment(point(-5.05, -1.10), GOLD, mark="ring", w=1.14, h=1.00)
        accepted = fragment(point(1.20, .40), TEAL, mark="diamond")
        tag = schematic()
        self.add(bench, fragments, tag)
        self.at("before asking")
        self.play(FadeOut(fragments), FadeIn(shelf), Create(gate), run_time=2.1)
        self.at("ways they fail")
        self.play(FadeIn(kept, shift=RIGHT * .30), FadeIn(skipped, shift=UP * .26), run_time=1.3)
        self.at("when attention skips")
        gate_label = T("attention gate", size=32, color=GOLD).move_to([-4.15, 1.95, 0])
        self.play(FadeIn(gate_label), kept.animate.move_to([-4.53, .68, 0]), run_time=1.65)
        self.at("those details never")
        rejected = fragment(point(-5.25, -1.10), GREY, mark="ring", w=1.14, h=1.00)
        self.play(ReplacementTransform(kept, accepted), ReplacementTransform(skipped, rejected), run_time=1.4)
        self.at("long -term storage")
        storage = T("long-term storage", size=32, color=TEAL).move_to([1.48, 1.63, 0])
        self.play(FadeIn(storage), run_time=.75)
        self.at("that is encoding failure")
        failure = heading("Encoding failure", GOLD)
        self.play(FadeIn(failure), Indicate(rejected, color=GREY, scale_factor=1.08), run_time=1.45)
        self.at("without a stored detail")
        self.play(FadeOut(rejected, shift=LEFT * .66), run_time=1.25)
        self.at("nothing exists to lose")
        self.play(FadeOut(gate), FadeOut(gate_label), FadeOut(failure), run_time=1.1)
        self.finish()


# Ebbinghaus (1885). The seven observed savings percentages are joined in
# log-delay space by straight segments. There is no fitted decay model.
DELAY_MIN = np.array([20, 60, 540, 1440, 2880, 8640, 44640])
SAVINGS = np.array([58.2, 44.2, 35.8, 33.7, 27.8, 25.4, 21.1])
LOG_DELAY = np.log10(DELAY_MIN)


def savings_at(log_delay):
    return np.interp(log_delay, LOG_DELAY, SAVINGS)


def retention_plot():
    ticks = list(zip(LOG_DELAY, ("20 min", "1 hr", "9 hr", "1 day", "2 days", "6 days", "31 days")))
    plot = Plot(box=(-5.46, 5.88, -2.24, 2.26), xr=(LOG_DELAY[0] - .22, LOG_DELAY[-1] + .13),
                yr=(0, 65), xticks=ticks, yticks=(0, 20, 40, 60), ylabel="savings %",
                color=TEXT, size=28, label_size=32)
    # The point labels sit just below the ticks. Stagger the closest two.
    for label in plot.tick_labels:
        if label.original_text == "2 days":
            label.shift(DOWN * .38)
    # The Plot component omits tight labels. Add the missing 2-day label in its staggered row.
    if not any(label.original_text == "2 days" for label in plot.tick_labels):
        plot.tick_labels.add(T("2 days", 28).next_to(plot.pt(LOG_DELAY[4], 0), DOWN, buff=.68))
    plot.ylabel.set_y(2.95)
    xlabel = T("delay (log scale)", size=30).move_to([-1.10, -3.23, 0])
    source = T("computed: Ebbinghaus 1885", size=29, color=BLUE).move_to([2.59, 2.91, 0])
    backdrop = slab(12.82, 6.11, point(0, -.42), "#3E5666", "#243541", radius=.2, stroke=0)
    guides = VGroup(*[plot.hline(y, color="#647D8A").set_opacity(.43) for y in (20, 40, 60)])
    return plot, xlabel, source, backdrop, guides


def data_ink(plot, last_index):
    coords = [plot.pt(x, y) for x, y in zip(LOG_DELAY[:last_index + 1], SAVINGS[:last_index + 1])]
    area = Polygon(plot.pt(LOG_DELAY[0], 0), *coords, plot.pt(LOG_DELAY[last_index], 0),
                   fill_color=BLUE, fill_opacity=.24, stroke_width=0)
    curve = plot.curve(savings_at, LOG_DELAY[0], LOG_DELAY[last_index], color=BLUE, width=6)
    points = VGroup(*[Dot(p, radius=.085, color=BLUE, stroke_color=BG, stroke_width=2.2) for p in coords])
    return VGroup(area, curve, points)


class S03ForgettingCurve(SpokenScene):
    def construct(self):
        bench, shelf = workbench(), storage_shelf()
        sample = fragment(point(1.20, .40), TEAL, mark="diamond")
        storage = T("long-term storage", size=32, color=TEAL).move_to([1.48, 1.63, 0])
        tag = schematic()
        self.add(bench, shelf, sample, storage, tag)
        plot, delay, source, backdrop, guides = retention_plot()
        self.at("second even well")
        self.play(FadeOut(VGroup(storage, tag)), run_time=.38)
        self.play(ReplacementTransform(bench, backdrop), FadeOut(shelf), FadeOut(sample),
                  Create(plot.axes), run_time=1.54)
        self.at("grows harder to recall")
        self.play(FadeIn(guides), run_time=1.30)
        first = Dot(plot.pt(LOG_DELAY[0], SAVINGS[0]), radius=.085, color=BLUE)
        self.at("ebbinghaus measured")
        self.play(FadeIn(source), FadeIn(plot.ylabel), FadeIn(plot.ticks), FadeIn(plot.tick_labels),
                  FadeIn(delay), FadeIn(first, scale=.6), run_time=.88)
        self.at("how much less effort")
        inset = slab(5.42, 2.43, point(2.65, .51), BLUE, "#192D39")
        first_effort = 4.56
        remaining_effort = first_effort * (1 - SAVINGS[0] / 100)
        first_bar = slab(first_effort, .38, point(.25 + first_effort / 2, .80), BLUE, "#43899F")
        relearn_bar = slab(remaining_effort, .38, point(.25 + remaining_effort / 2, -.37), BLUE, "#58A6B9")
        first_label = T("First learning", size=29).move_to([1.37, 1.32, 0]).align_to(point(.25, 0), LEFT)
        relearn_label = T("Relearning", size=29).move_to([1.37, .10, 0]).align_to(point(.25, 0), LEFT)
        self.play(FadeIn(inset), run_time=.55)
        self.play(GrowFromEdge(first_bar, LEFT), FadeIn(first_label), run_time=.91)
        self.at("re -learning takes")
        self.play(GrowFromEdge(relearn_bar, LEFT), FadeIn(relearn_label), run_time=.72)
        self.at("than learning the first time")
        self.play(Indicate(first_bar, color=BLUE, scale_factor=1.025), run_time=.75)
        self.at("first time")
        self.play(FadeOut(VGroup(inset, first_bar, relearn_bar, first_label, relearn_label)), run_time=.58)
        self.at("savings fell fast")
        early = data_ink(plot, 1)
        self.play(FadeOut(first), FadeIn(early[0]), Create(early[1]), FadeIn(early[2]), run_time=1.38)
        self.at("then more slowly")
        complete = data_ink(plot, 6)
        rest = plot.curve(savings_at, LOG_DELAY[1], LOG_DELAY[-1], color=BLUE, width=6)
        self.play(Create(rest), FadeIn(VGroup(*list(complete[2])[2:])),
                  ReplacementTransform(early[0], complete[0]), run_time=1.82)
        self.at("that drop does not prove")
        decay = T("Decay?", size=41, color=BLUE).move_to([2.67, 1.39, 0])
        self.play(FadeIn(decay), run_time=.75)
        self.at("where traces fade alone")
        self.play(Indicate(decay, color=BLUE, scale_factor=1.065), run_time=1.25)
        self.finish()


def trace_pair():
    return (fragment(point(-.45, .46), PURPLE, mark="ring", w=2.10, h=1.75),
            fragment(point(3.40, .46), TEAL, mark="diamond", w=2.10, h=1.75))


class S04Interference(SpokenScene):
    def construct(self):
        p, delay, source, backdrop, guides = retention_plot()
        data = data_ink(p, 6)
        decay = T("Decay?", size=41, color=BLUE).move_to([2.67, 1.39, 0])
        self.add(backdrop, guides, p, data, decay, source, delay)
        bench, shelf = workbench(), storage_shelf()
        old, new = trace_pair()
        tag = schematic()
        self.at("time alone")
        self.play(FadeOut(VGroup(guides, p, decay, source, delay)), run_time=.43)
        self.play(ReplacementTransform(backdrop, bench), ReplacementTransform(data, shelf), run_time=1.09)
        self.at("similar memories compete")
        self.play(FadeIn(old, shift=RIGHT * .22), FadeIn(new, shift=LEFT * .22), FadeIn(tag), run_time=1.18)
        old_label = T("old memory", size=30, color=PURPLE).move_to([-.45, -.85, 0])
        new_label = T("new memory", size=30, color=TEAL).move_to([3.4, -.85, 0])
        title = heading("Proactive interference", PURPLE)
        self.at("proactive interference")
        self.play(FadeIn(title), FadeIn(old_label), FadeIn(new_label), run_time=1.0)
        self.at("pushes forward")
        forward = CurvedArrow(point(.73, .80), point(2.22, .80), angle=-.78, color=PURPLE, stroke_width=8)
        self.play(Create(forward), run_time=1.25)
        self.at("older memories disrupt")
        self.play(new.animate.shift(RIGHT * .44), new_label.animate.shift(RIGHT * .44), run_time=1.55)
        date = caption("Old date in January", color=PURPLE, size=34)
        self.at("writing last year's date")
        self.play(FadeIn(date), Indicate(old, color=PURPLE, scale_factor=1.05), run_time=1.55)
        reverse_title = heading("Retroactive interference", TEAL)
        self.at("retroactive interference")
        self.play(swap(title, reverse_title, run_time=1.1), FadeOut(forward), FadeOut(date),
                  new.animate.shift(LEFT * .44), new_label.animate.shift(LEFT * .44), run_time=1.4)
        self.at("reaches backward")
        back = CurvedArrow(point(2.20, .80), point(.73, .80), angle=.78, color=TEAL, stroke_width=8)
        self.play(Create(back), run_time=1.08)
        self.at("newer learning disrupts")
        self.play(old.animate.shift(LEFT * .44), old_label.animate.shift(LEFT * .44), run_time=1.55)
        phone = caption("New phone number", color=TEAL, size=34)
        self.at("learning a new phone number")
        self.play(FadeIn(phone), Indicate(new, color=TEAL, scale_factor=1.05), run_time=2.0)
        self.finish()


def locked_box():
    case = slab(2.42, 1.55, BOX, GREY, "#303D48")
    lid = slab(2.30, .23, point(BOX[0], .66), GREY, "#4F5E69", radius=.08)
    lock = VGroup(Circle(radius=.15, color=GOLD, stroke_width=3),
                  Dot(radius=.046, color=GOLD), Line(DOWN * .033, DOWN * .10, color=GOLD, stroke_width=3))
    lock.move_to([BOX[0], .14, 0])
    return VGroup(case, lid, lock)


def cue_key(at=KEY, scale=1):
    ring = Circle(radius=.36, color=GOLD, stroke_width=12, fill_color="#8B6C33", fill_opacity=.55)
    shaft = Line(point(.36, 0), point(1.15, 0), color=GOLD, stroke_width=12)
    teeth = VGroup(*[Line(point(x, 0), point(x, -.23), color=GOLD, stroke_width=8) for x in (.70, 1.06)])
    return VGroup(ring, shaft, teeth).scale(scale).move_to(at)


def predict_card():
    card = question_card(QUESTION, y=3.20, size=42, color=GOLD)
    card.markers = VGroup(*[slab(2.56, .46, point(x, 2.63), GOLD, "#B78A45", radius=.12)
                            for x in (-2.0, 1.0)])
    return card.add(card.markers)


def retrieval_world():
    key = cue_key(scale=1.34)
    frame = recall_frame()
    box = locked_box()
    cue = place_label(boxed_label("first letter", GOLD, size=32, fill_opacity=.43), key,
                      dirs=(DOWN,), buff=.28)
    cue.label.set_color(TEXT)
    return workbench(), storage_shelf(), frame, box, key, cue


class S05PredictCue(SpokenScene):
    def construct(self):
        bench, shelf, frame, box, key, cue = retrieval_world()
        old, new = trace_pair()
        old.shift(LEFT * .44)
        old_label = T("old memory", size=30, color=PURPLE).move_to([-.89, -.85, 0])
        new_label = T("new memory", size=30, color=TEAL).move_to([3.4, -.85, 0])
        back = CurvedArrow(point(2.20, .80), point(.73, .80), angle=.78, color=TEAL, stroke_width=8)
        title = heading("Retroactive interference", TEAL)
        phone = caption("New phone number", color=TEAL, size=34)
        tag = schematic()
        self.add(bench, shelf, old, new, old_label, new_label, back, title, phone, tag)
        self.at("now test a fourth case")
        self.play(FadeOut(VGroup(old, new, old_label, new_label, back, title, phone, tag)), run_time=.65)
        self.play(FadeIn(box), FadeIn(frame), run_time=1.2)
        self.at("an actor's name")
        self.play(Indicate(box[0], color=GREY, scale_factor=1.04), run_time=1.65)
        self.at("a friend says")
        self.play(FadeIn(key, shift=RIGHT * 1.12), run_time=1.05)
        self.at("first letter")
        self.play(FadeIn(cue), run_time=.68)
        self.at("name pops right back")
        self.play(Indicate(key, color=GOLD, scale_factor=1.06), run_time=1.45)
        card = predict_card()
        self.at("did that memory fade")
        self.play(FadeIn(card.question), run_time=.74)
        self.at("fade away or")
        self.play(GrowFromCenter(card.markers[0]), run_time=.67)
        self.at("stored", lead=-.68)
        self.play(GrowFromCenter(card.markers[1]), run_time=.72, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*retrieval_world(), predict_card())
        self.wait(float(os.environ["KX_DURATION"]))


class S07RevealRetrieval(SpokenScene):
    def construct(self):
        bench, shelf, frame, box, key, cue = retrieval_world()
        card = predict_card()
        self.add(bench, shelf, frame, box, key, cue, card)
        answer = heading("Still stored", GOLD)
        self.at("it stayed stored")
        self.remove(card)
        self.add(answer)
        self.play(box[0].animate.set_stroke(GOLD, width=5).set_fill("#554636", opacity=1), run_time=.79)
        self.at("the first letter gave")
        stored = fragment(point(BOX[0], .16), TEAL, w=1.41, h=1.16)
        self.play(FadeOut(cue), key.animate.move_to([-2.34, .11, 0]), run_time=.91)
        self.at("a clue to reach it")
        self.play(box[1].animate.shift(UP * .61), FadeIn(stored, shift=UP * .27), run_time=.50)
        name = T("actor name", size=30, color=TEAL).move_to([3.35, -.52, 0])
        self.play(stored.animate(run_time=.90).move_to(RECALL), FadeIn(name, run_time=.55))
        self.at("is out of reach")
        self.play(FadeOut(name), stored.animate.move_to([BOX[0], .16, 0]), run_time=1.03)
        self.at("is missing")
        self.play(FadeOut(stored, shift=DOWN * .30), box[1].animate.shift(DOWN * .61),
                  box[0].animate.set_stroke(GREY, width=2.5).set_fill("#303D48", opacity=1),
                  FadeOut(key, shift=LEFT * .55), run_time=.78)
        self.at("retrieval failure")
        self.play(swap(answer, heading("Retrieval failure", GOLD), run_time=.79))
        self.finish()


def tray(at, color=TEAL, w=2.58):
    fill = "#713B3A" if color == RED else "#20565C"
    rim = slab(w, w * .57, at, color, fill, radius=.15, stroke=5)
    inner = slab(w * .84, w * .41, at, color, fill, radius=.10, stroke=2.5)
    return VGroup(rim, inner)


def lunch_parts(at):
    c = np.array(at)
    plate = Circle(radius=.45, color=TEAL, stroke_width=6, fill_color="#348A8D", fill_opacity=1)
    plate.move_to(c + point(-.57, .12))
    cup = Circle(radius=.32, color=PURPLE, stroke_width=5, fill_color="#72579F", fill_opacity=1)
    cup.move_to(c + point(.67, .29))
    utensil = Line(c + point(.43, -.20), c + point(.77, -.48), color=GOLD, stroke_width=8)
    utensil.set_cap_style(CapStyleType.ROUND)
    return VGroup(tray(at, w=3.05), plate, cup, utensil)


def assembly_tiles():
    stored = VGroup(fragment(point(-4.79, .70), mark="ring", w=1.23, h=1.25),
                    fragment(point(-3.38, .70), mark="diamond", w=1.23, h=1.25),
                    fragment(point(-1.97, .70), w=1.23, h=1.25))
    expectation = fragment(point(-3.65, -.81), PURPLE, mark="ring", w=1.23, h=1.00)
    cue = fragment(point(-1.48, -.81), GOLD, mark="diamond", w=1.23, h=1.00)
    return stored, expectation, cue


def reconstruction_heading():
    return heading("Reconstructive memory", TEAL)


def assembled_lunch():
    parts = lunch_parts(RECALL)
    parts[1].shift(RIGHT * .27 + DOWN * .16)
    parts[2].shift(DOWN * .50)
    parts[3].shift(LEFT * 1.23 + DOWN * .02)
    return parts


class S08Reconstruction(SpokenScene):
    def construct(self):
        bench, shelf, frame, box, _key, _cue = retrieval_world()
        old_heading = heading("Retrieval failure", GOLD)
        self.add(bench, shelf, frame, box, old_heading)
        self.at("here is the guiding idea")
        self.play(FadeOut(shelf), FadeOut(box), FadeOut(old_heading), run_time=1.10)
        self.at("memory is not")
        camera = camera_icon(point(-3.34, .49))
        self.play(FadeIn(camera[0]), run_time=.44)
        self.play(Create(camera[1]), run_time=.58)
        self.at("remembering rebuilds events")
        self.play(FadeOut(camera), run_time=.57)
        tiles, expectation, later = assembly_tiles()
        self.at("stored fragments")
        self.play(LaggedStart(*[FadeIn(tile, shift=RIGHT * .14) for tile in tiles], lag_ratio=.26), run_time=.86)
        self.at("expectations")
        left_label = T("expectations", size=29, color=PURPLE).move_to([-3.65, -1.57, 0])
        self.play(FadeIn(expectation, shift=UP * .25), run_time=.53)
        self.play(FadeIn(left_label), run_time=.37)
        self.at("later cues")
        cue_label = T("later cues", size=29, color=GOLD).move_to([-1.48, -1.57, 0])
        self.play(FadeIn(later, shift=UP * .25), run_time=.56)
        self.play(FadeIn(cue_label), run_time=.38)
        self.at("piecing together friday's lunch")
        friday = T("Friday lunch", size=34, color=TEAL).move_to([-3.38, 1.69, 0])
        self.play(FadeIn(friday), run_time=.59)
        parts = lunch_parts(RECALL)
        self.play(ReplacementTransform(tiles[0], parts[0]), run_time=1.41)
        self.at("reconstructive memory assembles")
        self.play(ReplacementTransform(tiles[1], parts[1]), FadeOut(tiles[2], shift=RIGHT * .28),
                  FadeOut(friday), run_time=.96)
        self.play(ReplacementTransform(expectation, parts[2]), FadeOut(left_label), run_time=.77)
        self.play(ReplacementTransform(later, parts[3]), FadeOut(cue_label), run_time=.85)
        self.at("because recall rebuilds")
        self.play(FadeIn(reconstruction_heading()), frame.animate.set_stroke(GOLD, width=4)
                  .set_fill("#30291F", opacity=1), run_time=1.15)
        self.at("details can shift")
        self.play(parts[3].animate.shift(LEFT * 1.23 + DOWN * .02), run_time=.64)
        self.play(parts[1].animate.shift(RIGHT * .27 + DOWN * .16),
                  parts[2].animate.shift(DOWN * .50), run_time=1.29)
        self.finish()


def bubble(at, w=2.47, h=1.11):
    body = slab(w, h, at, RED, "#713D42")
    x, y, _ = body.get_center()
    tail = Polygon(point(x - .59, y - h / 2 + .03), point(x - .36, y - h / 2 - .28),
                   point(x - .27, y - h / 2 + .03), color=RED, stroke_width=2.5,
                   fill_color="#713D42", fill_opacity=1)
    return VGroup(tail, body)


def misinformation_heading():
    return heading("Misinformation effect", RED)


def observed_tray():
    return tray(point(-3.44, -.36), w=2.77)


def example_labels():
    return (T("Actual tray", size=30, color=TEAL).move_to([-3.44, -1.46, 0]),
            T("Possible recall", size=30, color=GOLD).move_to([3.35, -1.41, 0]))


class S09Misinformation(SpokenScene):
    def construct(self):
        frame = recall_frame()
        lunch = assembled_lunch()
        earlier_heading = reconstruction_heading()
        self.add(workbench(), frame.set_stroke(GOLD, width=4).set_fill("#30291F", opacity=1), lunch, earlier_heading)
        self.at("that open workbench")
        input_shape = bubble(point(-3.55, .69), w=2.85, h=1.39)
        self.play(FadeIn(input_shape, shift=RIGHT * .70), run_time=1.45)
        title = misinformation_heading()
        self.at("in the misinformation effect")
        self.play(swap(earlier_heading, title, run_time=1.06))
        self.at("misleading details heard afterward")
        false_piece = fragment(point(-3.55, .64), RED, w=1.87, h=1.26)
        false_piece[0].set_fill("#834748", opacity=1)
        self.play(ReplacementTransform(input_shape, false_piece), run_time=.85)
        self.at("alter later recall")
        self.play(false_piece.animate.move_to([.45, .43, 0]), run_time=1.18)
        plate = lunch[1]
        self.play(plate.animate.set_stroke(RED).set_fill("#9D504D"), run_time=.47)
        self.at("suppose you see")
        actual = observed_tray().rotate(-.17)
        actual.shift(UP * .99)
        self.play(FadeOut(VGroup(false_piece, lunch)), frame.animate.set_fill(DARK, opacity=1),
                  FadeIn(actual), run_time=.67)
        self.at("cafeteria tray fall")
        self.play(actual.animate.rotate(.17).move_to([-3.44, -.36, 0]), run_time=1.16)
        actual_label, possible_label = example_labels()
        self.at("a classmate wrongly calls")
        speech = bubble(point(-.38, .92))
        self.play(FadeIn(actual_label), FadeIn(speech, shift=LEFT * 1.62), run_time=.82)
        self.at("calls it red")
        speech_label = T("red tray", size=33, color=TEXT).move_to([-.38, .92, 0])
        self.play(FadeIn(speech_label), run_time=.46)
        self.at("later you may remember")
        recalled = tray(RECALL)
        self.play(FadeIn(recalled), FadeIn(possible_label), run_time=.62)
        self.at("remember a red tray")
        self.play(Transform(recalled, tray(RECALL, RED)), run_time=1.20)
        self.finish()


def eye_icon(at, scale=1):
    a, b = point(-.70, 0), point(.70, 0)
    eye = VGroup(ArcBetweenPoints(a, b, angle=-1.23, color=TEAL, stroke_width=5),
                 ArcBetweenPoints(a, b, angle=1.23, color=TEAL, stroke_width=5),
                 Circle(radius=.20, color=TEAL, stroke_width=4))
    return eye.scale(scale).move_to(at)


FIRSTHAND_SIGNAL = (-2.36, -.80, 0)


def source_view():
    frame = recall_frame(at=point(0, 1.08), w=4.60, h=2.15)
    detail = spill().scale(1.14).move_to(frame)
    sight = slab(4.43, 1.58, point(-3.23, -1.08), "#437F83", "#23393F")
    remark = slab(4.43, 1.58, point(3.23, -1.08), "#9A5755", "#3D2B33")
    eye = eye_icon(point(-4.33, -.79), .91)
    speech = bubble(point(2.08, -.71), w=1.12, h=.58)
    for dx in (-.24, 0, .24):
        speech.add(Dot(point(2.08 + dx, -.71), radius=.043, color=RED))
    visual = T("saw directly", 31).move_to([-3.23, -1.57, 0])
    heard = T("friend said", 31).move_to([3.23, -1.57, 0])
    signal = fragment(point(4.04, FIRSTHAND_SIGNAL[1]), RED, mark="diamond", w=1.76, h=.78)
    signal[0].set_fill("#E8958D", opacity=1)
    signal[1].scale(.88).set_stroke("#6D3D45", width=5)
    return frame, detail, sight, remark, eye, speech, visual, heard, signal


def source_heading():
    return heading("Source misattribution", RED)


class S10SourceMisattribution(SpokenScene):
    def construct(self):
        frame = recall_frame().set_stroke(GOLD, width=4)
        recalled, actual = tray(RECALL, RED), observed_tray()
        speech = bubble(point(-.38, .92))
        speech_label = T("red tray", size=33, color=TEXT).move_to([-.38, .92, 0])
        labels = example_labels()
        title = misinformation_heading()
        bench = workbench()
        self.add(bench, frame, recalled, actual, speech, speech_label, *labels, title)
        target, detail, sight, remark, eye, talk, visual, heard, signal = source_view()
        self.at("how does a spoken remark")
        self.play(FadeOut(VGroup(recalled, actual, speech, speech_label, *labels, title)), run_time=.42)
        self.play(Transform(frame, target), run_time=.93)
        self.at("something you think you saw")
        self.play(FadeIn(detail), FadeIn(sight), FadeIn(remark), run_time=.98)
        self.at("one proposed explanation")
        self.play(FadeIn(eye), FadeIn(talk), run_time=.66)
        self.play(FadeIn(visual), FadeIn(heard), run_time=.54)
        self.at("source misattribution")
        self.play(FadeIn(source_heading()), sight.animate.set_fill("#32686A", opacity=1),
                  remark.animate.set_fill("#6D3D45", opacity=1), run_time=1.11)
        self.at("confuse where a detail")
        self.play(FadeIn(signal, shift=RIGHT * 1.32),
                  remark.animate.set_fill("#884A51", opacity=1),
                  sight.animate.set_fill("#23393F", opacity=1), run_time=1.38)
        self.at("a friend's remark")
        self.play(signal.animate.move_to([.54, FIRSTHAND_SIGNAL[1], 0]),
                  remark.animate.set_fill("#6D3D45", opacity=1), run_time=1.5)
        self.at("hallway spill for")
        self.play(signal.animate.move_to(FIRSTHAND_SIGNAL), run_time=1.25)
        self.at("first -hand sight")
        self.play(sight.animate.set_stroke(TEAL, width=5).set_fill("#32686A", opacity=1),
                  FadeIn(schematic()), run_time=1.0)
        self.finish()


def clock_icon(at):
    return VGroup(Circle(radius=.34, color=BLUE, stroke_width=5),
                  Line(ORIGIN, UP * .21, color=BLUE, stroke_width=4),
                  Line(ORIGIN, RIGHT * .19, color=BLUE, stroke_width=4)).move_to(at)


def courthouse(at):
    roof = Polygon(point(-1.29, .54), point(0, 1.12), point(1.29, .54), color=BLUE,
                   fill_color="#315363", fill_opacity=1, stroke_width=4)
    columns = VGroup(*[Line(point(x, .34), point(x, -.58), color=BLUE, stroke_width=11)
                       for x in (-.88, -.31, .31, .88)])
    foot = Line(point(-1.27, -.76), point(1.27, -.76), color=BLUE, stroke_width=5)
    return VGroup(roof, columns, foot).move_to(at)


class S11Handoff(SpokenScene):
    def construct(self):
        frame, detail, sight, remark, eye, talk, visual, heard, signal = source_view()
        sight.set_stroke(TEAL, width=5).set_fill("#32686A", opacity=1)
        remark.set_fill("#6D3D45", opacity=1)
        signal.move_to(FIRSTHAND_SIGNAL)
        title, tag = source_heading(), schematic()
        self.add(workbench(), frame, detail, sight, remark, eye, talk, visual, heard, signal, title, tag)
        self.at("psychologists still study")
        self.play(FadeOut(VGroup(sight, remark, eye, talk, visual, heard, signal, title, tag)), run_time=1.14)
        self.at("whether misleading details")
        altered = boxed_label("Altered trace?", PURPLE, size=33).move_to([-2.65, -.84, 0])
        competing = boxed_label("Competing traces?", PURPLE, size=33).move_to([2.65, -.84, 0])
        debate_frame = recall_frame(at=frame.get_center(), w=4.40, h=2.10)
        self.play(Transform(frame, debate_frame), detail.animate.scale(.94), run_time=.83)
        self.at("change the original memory")
        self.play(FadeIn(altered, shift=UP * .15), run_time=1.13)
        self.at("or compete with it")
        self.play(FadeIn(competing, shift=UP * .15), run_time=1.13)
        self.at("details can go unnoticed")
        self.play(FadeOut(VGroup(altered, competing)), run_time=.48)
        gate = VGroup(Arc(radius=.33, start_angle=-PI / 2, angle=PI, color=GOLD, stroke_width=7),
                      Dot(point(-.28, 0), color=GREY, radius=.12)).move_to([-4.42, -.94, 0])
        clock = clock_icon(point(-1.48, -.94))
        traces = VGroup(Circle(radius=.24, color=PURPLE, stroke_width=5).shift(LEFT * .18),
                        Circle(radius=.24, color=TEAL, stroke_width=5).shift(RIGHT * .18)).move_to([1.48, -.94, 0])
        key = cue_key(point(4.42, -.94), scale=.53)
        self.play(FadeIn(gate), run_time=.5)
        self.at("fade compete or")
        self.play(FadeIn(clock), run_time=.45)
        self.at("compete or need")
        self.play(FadeIn(traces), run_time=.43)
        self.at("need a cue")
        self.play(FadeIn(key), run_time=.62)
        self.at("and when you remember")
        self.play(FadeOut(VGroup(gate, clock, traces, key)),
                  frame.animate.move_to([-2.60, .32, 0]), detail.animate.move_to([-2.60, .32, 0]), run_time=1.12)
        pieces = [detail[0], detail[1], detail[2], detail[3]]
        self.at("rebuild the event from pieces")
        self.play(VGroup(*pieces[:2]).animate.shift(LEFT * .22), pieces[2].animate.shift(DOWN * .26),
                  pieces[3].animate.shift(RIGHT * .22), run_time=.65)
        self.play(VGroup(*pieces[:2]).animate.shift(RIGHT * .22), pieces[2].animate.shift(UP * .26),
                  pieces[3].animate.shift(LEFT * .22), run_time=.74)
        self.at("what happens when fragile recall")
        evidence = recall_frame(at=point(3.79, .30), w=3.54, h=3.08, color=BLUE)
        court = courthouse(point(3.79, .84)).scale(.88)
        court_label = T("Courtroom evidence", size=29, color=BLUE).move_to([3.79, -1.52, 0])
        self.play(FadeIn(evidence), FadeIn(court), run_time=.84)
        self.at("recall enters court")
        tile = fragment(point(-2.60, -.38), TEAL, w=1.10, h=.70)
        self.play(FadeIn(court_label), FadeIn(tile), run_time=.25)
        self.play(tile.animate.move_to([3.79, -.74, 0]), run_time=1.42)
        self.finish()


class S12End(EndCard):
    LINE = "Recall rebuilds the past from pieces."
